"""Bước 5 – làm sạch text thô bằng bộ luật R01–R15; mọi luật đều ghi log số lần áp dụng.

Đầu vào : work/<MA>/02_ocr_tho/{han,viet}/<quyển>.tsv  (text thô Bước 4, không nộp)
Chấm câu thủ công (R13, khóa cham_cau_thu_cong): bản Hán không có dấu câu thì thay bằng bản đã chấm trong
          resources/cham_cau/, CHỈ khi bỏ hết dấu câu thì hai bản giống hệt nhau từng chữ.
Sửa nguồn có truy vết (người khai báo trong config/works/<MA>.yaml, mỗi lần áp dụng ghi lại trước → sau + lý do):
  R14 sua_nguon : sửa đúng một chuỗi chữ của bản số hóa (chữ PUA, chữ bị tách bộ, rác của bộ chuyển phồn/giản,
                  dấu thừa, lời dịch chú nhỏ còn sót…). Phải khớp ĐÚNG số lần khai báo (so_lan, mặc định 1).
  R15 noi_dong  : dòng đề mục / dòng tiêu đề mà R08 sẽ bỏ nhưng thực ra là một phần của câu (太史公曰,
                  "Nam Việt Vương") → nối vào đầu đoạn nội dung kế tiếp cùng quyển, cùng bản.
  Nhờ vậy mọi thay đổi chữ đều nằm trong 03_text_sach: bước dóng hàng và hiệu đính chỉ ghép/chia text sạch,
  không thêm, bớt hay đổi chữ nào (kiểm bằng hvalign/truy_vet.py).
Đầu ra  : <MA>/03_text_sach/han.txt, viet.txt   (mỗi dòng một đoạn, không mã)
          work/<MA>/clean.jsonl                   (cùng nội dung, có mã truy vết)
          work/<MA>/clean_log.tsv, loai_tru.tsv, canh_bao.tsv, sua_nguon.tsv (truy vết R14/R15)
"""
from __future__ import annotations

import re
from collections import Counter

from .config import ROOT, norm_vol
from .extract import read_raw
from .textutil import (CJK_CLASS, CJK_RE, HAN_PUNCT, LATIN_RE, MARKER_RE, VI_LETTER, strip_markers,
                       vol_sort_key, write_jsonl, write_tsv)

HAN_SENT_PUNCT = re.compile("[。，、；：？！]")
_CJK_RUN = f"[《〈「『]*[{CJK_CLASS}](?:[{CJK_CLASS}、・·《》〈〉「」『』 ]*[{CJK_CLASS}》〉」』])?"
_PAREN = re.compile(r"\s*[(（]([^()（）]*)[)）]")
_BARE_CJK = re.compile(_CJK_RUN)
_YEAR_GLOSS = re.compile(
    r"\s*\((?:năm\s+)?(?:khoảng\s+)?\d{1,4}(?:\s*[-–]\s*\d{1,4})?"
    r"(?:\s*(?:TCN|SCN|CN|tr\.?\s?CN))?(?:\s*dương lịch)?\)", re.I)
_KHAO_DI = re.compile(r"\s*\(\s*Khảo dị\s*[:：][^()]*\)")
_TRAILING_CITE = re.compile(r"\s*\(([^()]{1,80})\)\s*$")
_HAN_END_TITLE = re.compile(r"^《[^》]+》卷第?[〇一二三四五六七八九十百千]+(?:[上中下])?$")
_HAN_ASCII_PUNCT = str.maketrans({",": "，", ";": "；", ":": "：", "?": "？", "!": "！",
                                  "(": "（", ")": "）", "︰": "："})
_CHAR_CODE = re.compile(r"\[[0-9A-F]{4,5}\]|<[^\x00-\x7f<>]{1,6}>")
SUA_NGUON_HEADER = ["muc", "luat", "quyen", "ngon_ngu", "ma_khoi", "truoc", "sau", "ly_do"]
_CONTEXT = 12


def _rule_applies(rule: dict, lang: str, vol: str) -> bool:
    return rule.get("lang") == lang and norm_vol(str(rule.get("quyen", ""))) == vol


def show_pua(s: str) -> str:
    """Hiện ký tự vùng riêng (PUA) thành mã [U+XXXX] để người đọc thấy được trong bảng truy vết."""
    return "".join(f"[U+{ord(c):04X}]" if 0xE000 <= ord(c) <= 0xF8FF else c for c in s)


def expected_fixes(wcfg: dict) -> list[tuple[str, int, int]]:
    """(luật, số thứ tự mục, số lần phải khớp) của mọi mục R14/R15 trong cấu hình – để kiểm định đối chiếu."""
    out = [("R14", i, int(r.get("so_lan", 1))) for i, r in enumerate(wcfg.get("sua_nguon") or [], start=1)]
    out += [("R15", i, int(r.get("so_lan", 1))) for i, r in enumerate(wcfg.get("noi_dong") or [], start=1)]
    return out


def load_char_fix() -> dict[str, str]:
    path = ROOT / "resources" / "char_fix.tsv"
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or "\t" not in line:
                continue
            k, v = line.split("\t")[:2]
            if k != "ma":
                out[k] = v
    return out


_PUNCT_STRIP = re.compile(rf"[{re.escape(HAN_PUNCT)},.;:?!()\s　]")


def han_bare(text: str) -> str:
    """Chữ Hán trơn: bỏ mọi dấu câu và khoảng trắng – dùng để so bản chấm câu thủ công với bản gốc."""
    return _PUNCT_STRIP.sub("", text)


def load_punctuated(paths) -> dict[str, str]:
    """Đọc các tệp chấm câu thủ công (mỗi dòng không bắt đầu bằng '#' là một khối Hán đã chấm câu).
    Trả về {chữ trơn: bản đã chấm}."""
    out: dict[str, str] = {}
    for rel in ([paths] if isinstance(paths, str) else (paths or [])):
        path = ROOT / rel
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                out[han_bare(line)] = line
    return out


class Cleaner:
    def __init__(self, wcfg: dict, char_fix: dict[str, str]):
        self.rules = wcfg.get("lam_sach", {})
        self.drop_patterns = wcfg.get("bo_mau") or []
        self.char_fix = char_fix
        self.punctuated = load_punctuated(wcfg.get("cham_cau_thu_cong"))
        self.punct_used: set[str] = set()
        self.cnt: Counter = Counter()
        self.warnings: list[tuple[str, str, str]] = []
        self.fixes = wcfg.get("sua_nguon") or []     # R14
        self.joins = wcfg.get("noi_dong") or []      # R15
        self.trace: list[list] = []                  # dòng của sua_nguon.tsv
        self.vol = ""

    def source_fix(self, text: str, lang: str, bid: str) -> str:
        """R14: sửa đúng chuỗi `tim` thành `thay` trong khối thuộc quyển/bản đã khai báo, ghi truy vết từng lần."""
        for i, r in enumerate(self.fixes, start=1):
            if not _rule_applies(r, lang, self.vol):
                continue
            tim, thay = str(r["tim"]), str(r.get("thay", ""))
            start = 0
            while (j := text.find(tim, start)) >= 0:
                a, b = max(0, j - _CONTEXT), j + len(tim) + _CONTEXT
                if lang == "viet":  # bản Việt: ngữ cảnh cắt ở ranh giới từ, không cắt giữa âm tiết
                    a = text.rfind(" ", 0, a) + 1 if a else 0
                    b = len(text) if text.find(" ", b) < 0 else text.find(" ", b)
                before = text[a:b]
                text = text[:j] + thay + text[j + len(tim):]
                after = text[a:b - len(tim) + len(thay)]
                self.trace.append([i, "R14_sua_nguon", self.vol, lang, bid, show_pua(before), show_pua(after),
                                   r.get("ly_do", "")])
                self.cnt["R14_sua_nguon"] += 1
                start = j + len(thay)
        return text

    def join_rule(self, text: str, lang: str) -> tuple[int, dict] | None:
        """R15: dòng này có phải dòng cần nối vào đoạn sau không (so với chữ đã bỏ mã chú thích)."""
        for i, r in enumerate(self.joins, start=1):
            if _rule_applies(r, lang, self.vol) and re.search(r["regex"], text):
                return i, r
        return None

    def on(self, rule: str) -> bool:
        return bool(self.rules.get(rule, False))

    # ---- chú thích dạng ⟪loại:nội dung⟫ (R03, R04, R05, R09, template chưa biết)
    def markers(self, text: str, bid: str) -> str:
        def sub(m):
            tag, body = m.group(1), m.group(2)
            rule = {"ref": "R03_bo_ref", "*": "R04_bo_chu_nho", "注": "R05_bo_dan_nguon"}.get(tag)
            if rule:
                if self.on(rule):
                    self.cnt[rule] += 1
                    return ""
                return body
            if tag == "char":
                key = body
                if self.on("R09_sua_ma_chu") and key in self.char_fix:
                    self.cnt["R09_sua_ma_chu"] += 1
                    return self.char_fix[key]
                self.warnings.append((bid, "R09 mã chữ chưa tra được", body))
                return f"[?{body}]"
            self.warnings.append((bid, "template chưa biết, đã giữ chữ", f"{tag}: {body[:60]}"))
            return body
        prev = None
        while prev != text:
            prev = text
            text = MARKER_RE.sub(sub, text)
        return text

    def sub_count(self, rule: str, pat, repl, text: str) -> str:
        new, n = (pat.subn(repl, text) if hasattr(pat, "subn") else re.subn(pat, repl, text))
        self.cnt[rule] += n
        return new

    # ---- R06: chữ Hán xen trong bản Việt
    def strip_han_in_viet(self, text: str, bid: str) -> str:
        def paren(m):
            inner = m.group(1)
            if not CJK_RE.search(inner):
                return m.group(0)
            rest = _BARE_CJK.sub("", inner)
            self.cnt["R06_bo_chu_han_trong_viet"] += 1
            rest = re.sub(r"^[\s,;:、，]+|[\s,;:、，]+$", "", rest)
            if not re.search(f"[{VI_LETTER}0-9]", rest):
                return ""
            return m.group(0).replace(inner, rest)
        text = _PAREN.sub(paren, text)

        def bare(m):
            run = m.group(0)
            n = len(CJK_RE.findall(run))
            words = [w.strip("“”\"‘’'«»(") for w in text[:m.start()].rstrip().split(" ")[-n:]]
            ok = len(words) == n and all(re.fullmatch(f"[{VI_LETTER}]+", w) for w in words)
            if ok:
                self.cnt["R06_bo_chu_han_trong_viet"] += 1
                return ""
            self.warnings.append((bid, "R06 chữ Hán không đứng sau âm tương ứng – giữ lại, cần xem", run))
            return run
        return _BARE_CJK.sub(bare, text)

    # ---- áp mọi luật cho một khối
    def clean_block(self, b: dict, lang: str, vol_punctuated: bool, keep: bool = False) -> str | None:
        """keep=True: dòng được R15 giữ lại để nối vào đoạn sau – không áp R08 (bỏ dòng tiêu đề)."""
        text, bid, kind = b["text"], b["id"], b["kind"]
        is_heading = kind.startswith("h")
        if is_heading:
            return strip_markers(text).strip()
        w0, t0 = len(self.warnings), len(self.trace)
        if self.on("R08_bo_dong_tieu_de") and not keep:
            if kind == "title" or self._looks_like_title(strip_markers(text), lang, vol_punctuated):
                self.cnt["R08_bo_dong_tieu_de"] += 1
                return None
        text = self.markers(text, bid)
        if lang == "viet":
            if self.on("R04_bo_chu_nho"):
                text = self.sub_count("R04_bo_chu_nho", _KHAO_DI, "", text)
            if self.on("R05_viet_dan_nguon_cuoi_khoan"):
                m = _TRAILING_CITE.search(text)
                if m and (re.search(r"\d", m.group(1)) or "《" in m.group(1)):
                    text = text[:m.start()]
                    self.cnt["R05_bo_dan_nguon"] += 1
            if self.on("R06_bo_chu_han_trong_viet"):
                text = self.strip_han_in_viet(text, bid)
            if self.on("R07_bo_nam_duong_lich"):
                text = self.sub_count("R07_bo_nam_duong_lich", _YEAR_GLOSS, "", text)
        else:
            if self.on("R08_bo_dong_tieu_de"):
                text = self.sub_count("R08_bo_dong_tieu_de", re.compile("^§"), "", text)
        for p in self.drop_patterns:
            if p.get("lang", lang) in (lang, "ca_hai"):
                text = self.sub_count("R11_bo_mau", re.compile(p["regex"]), "", text)
        if self.on("R09_sua_ma_chu"):
            for k, v in self.char_fix.items():
                if k in text:
                    self.cnt["R09_sua_ma_chu"] += text.count(k)
                    text = text.replace(k, v)
        if self.on("R10_chuan_hoa_khoang_trang_dau_cau"):
            text = self._normalize(text, lang)
        if not text:
            self.cnt["rong_sau_lam_sach"] += 1
            return None
        if lang == "han" and self.punctuated:
            bare = han_bare(text)
            if bare in self.punctuated:
                self.punct_used.add(bare)
                self.cnt["R13_cham_cau_thu_cong"] += 1
                text = self.punctuated[bare]
        if self.fixes:
            text = self.source_fix(text, lang, bid)
            if not text:
                self.cnt["rong_sau_lam_sach"] += 1
                return None
            if len(self.trace) > t0:  # R14 đã sửa khối này: bỏ cảnh báo về chữ không còn trong khối
                def still(wr):
                    det = wr[2].split(": ", 1)[1] if wr[1].startswith("template") and ": " in wr[2] else wr[2]
                    return not det or det in text
                self.warnings[w0:] = [x for x in self.warnings[w0:] if still(x)]
        if self.on("R09_sua_ma_chu"):  # báo sau R14: mã đã được người khôi phục thì không còn là cảnh báo
            for code in _CHAR_CODE.findall(text):
                self.warnings.append((bid, "R09 mã chữ chưa tra được", code))
        if lang == "viet" and CJK_RE.search(text):
            self.warnings.append((bid, "bản Việt còn chữ Hán", "".join(CJK_RE.findall(text))[:40]))
        if lang == "han" and LATIN_RE.search(text):
            self.warnings.append((bid, "bản Hán còn chữ Latin", text[:60]))
        return text

    def _looks_like_title(self, text: str, lang: str, vol_punctuated: bool) -> bool:
        if lang == "han":
            if _HAN_END_TITLE.match(text):
                return True
            return vol_punctuated and not HAN_SENT_PUNCT.search(text) and len(text) <= 40
        words = text.split()
        if not vol_punctuated or re.search(r"[.,;:!?…]", text) or not words or len(words) > 25:
            return False
        caps = sum(1 for w in words if w[:1].isupper())
        return caps / len(words) >= 0.7

    def _normalize(self, text: str, lang: str) -> str:
        before = text
        if lang == "han":
            text = text.translate(_HAN_ASCII_PUNCT)
            text = re.sub(r"[\s　]+", "", text)
        else:
            text = re.sub(r"\s+", " ", text)
            text = re.sub(r"\s+([,.;:!?…)\]”’])", r"\1", text)
            text = re.sub(r"([(\[“‘])\s+", r"\1", text)
            text = re.sub(r"\(\s*\)", "", text)
            text = re.sub(r"\s{2,}", " ", text)
            text = re.sub(r"^[\s,;:.]+", "", text)
        text = text.strip()
        if text != before:
            self.cnt["R10_chuan_hoa_khoang_trang_dau_cau"] += 1
        return text


def _excluded(rules: list[dict], lang: str, vol: str, row: dict, heading: str) -> str | None:
    for r in rules:
        if r.get("lang", "ca_hai") not in (lang, "ca_hai"):
            continue
        if "quyen" in r and norm_vol(str(r["quyen"])) != vol:
            continue
        if "muc" in r and r["muc"] not in heading:
            continue
        if "loai" in r and row["kind"] != r["loai"]:
            continue
        if "regex" in r and not re.search(r["regex"], strip_markers(row["text"])):
            continue
        if "id" in r and not any(row["id"].startswith(p) for p in ([r["id"]] if isinstance(r["id"], str) else r["id"])):
            continue
        if not any(k in r for k in ("muc", "loai", "regex", "id", "quyen")):
            continue
        return r.get("ly_do", "loại trừ theo cấu hình")
    return None


def run(project, work: str, log=print) -> dict:
    wcfg = project.work_cfg(work)
    wdir = project.work_dir(work)
    scratch = project.scratch(work)
    cleaner = Cleaner(wcfg, load_char_fix())
    excl_rules = wcfg.get("loai_tru") or []
    risk_rules = wcfg.get("co_rui_ro") or []
    rows_out, excluded, log_rows = [], [], []
    text_lines = {"han": [], "viet": []}
    raw_dir = project.raw_dir(work)
    vol_files = sorted({p.stem for p in raw_dir.glob("*/*.tsv")}, key=lambda s: vol_sort_key(s[1:].lstrip("0") or "0"))
    for vl in vol_files:
        for lang in ("han", "viet"):
            path = raw_dir / lang / f"{vl}.tsv"
            if not path.exists():
                continue
            head = path.read_text(encoding="utf-8").split("\n", 1)[0]
            m = re.search(r"quyển (\S+)", head)
            vol = norm_vol(m.group(1)) if m else vl[1:]
            # thành viên do Bước 4 ghi vào đầu tệp (từ phan_cong.tsv hoặc 'member:' trong cấu hình sources)
            mm = re.search(r"thành viên: (\S+)", head)
            member = mm.group(1) if mm else project.member_of(work, vol)
            raw = read_raw(path)
            content = [r for r in raw if not r["kind"].startswith("h")]
            punct = (sum(1 for r in content if ("。" if lang == "han" else ".") in r["text"])
                     > 0.5 * max(1, len(content)))
            before = Counter(cleaner.cnt)
            cleaner.vol = vol
            heading, tail_excl = "", None
            pending = None  # R15: (chữ của dòng cần nối, mã dòng, số mục, mục cấu hình)
            for r in raw:
                if r["kind"].startswith("h"):
                    heading = strip_markers(r["text"])
                why = tail_excl or _excluded(excl_rules, lang, vol, r, heading)
                if why:
                    excluded.append((r["id"], lang, why, strip_markers(r["text"], keep_content=True)))
                    cleaner.cnt["R12_loai_tru"] += 1
                    if any(x.get("den_het_quyen") and _excluded([x], lang, vol, r, heading) for x in excl_rules):
                        tail_excl = why
                    continue
                join = cleaner.join_rule(strip_markers(r["text"]), lang) if cleaner.joins else None
                text = cleaner.clean_block(r, lang, punct, keep=bool(join))
                if join and text:
                    if pending:
                        cleaner.warnings.append((r["id"], "R15 hai dòng cần nối đứng liền nhau – chỉ nối dòng sau",
                                                 pending[0]))
                    pending = (text, r["id"], *join)
                    if r["kind"].startswith("h"):  # đề mục vẫn giữ để chia mục khi dóng; chữ thì nối vào đoạn sau
                        rows_out.append({"id": r["id"], "vol": vol, "lang": lang, "member": member,
                                         "kind": r["kind"], "sec": r["id"].split("/")[3], "text": text, "flags": []})
                    continue
                if text is None:
                    continue
                if pending and not r["kind"].startswith("h"):
                    head, hid, i, rule = pending
                    sep = rule.get("noi_bang", "" if lang == "han" else " ")
                    joined = head + sep + text
                    cleaner.trace.append([i, "R15_noi_dong", vol, lang, f"{hid} + {r['id']}",
                                          show_pua(f"{head} ‖ {text[:_CONTEXT]}"),
                                          show_pua(joined[:len(head) + len(sep) + _CONTEXT]), rule.get("ly_do", "")])
                    cleaner.cnt["R15_noi_dong"] += 1
                    text, pending = joined, None
                flags = [x.get("co", "rui_ro") for x in risk_rules
                         if x.get("lang", lang) == lang and re.search(x["regex"], text)]
                sec = r["id"].split("/")[3]
                rows_out.append({"id": r["id"], "vol": vol, "lang": lang, "member": member,
                                 "kind": r["kind"], "sec": sec, "text": text, "flags": flags})
                if not r["kind"].startswith("h") or wcfg.get("van_ban_sach_gom_de_muc"):
                    text_lines[lang].append(text)
            if pending:
                cleaner.warnings.append((pending[1], "R15 không có đoạn nội dung nào sau dòng cần nối – KHÔNG nối",
                                         pending[0]))
            diff = cleaner.cnt - before
            log_rows += [(vol, lang, k, v) for k, v in sorted(diff.items())]

    for bare, line in cleaner.punctuated.items():
        if bare not in cleaner.punct_used:  # chữ không khớp từng chữ với khối nào → không dùng, báo lỗi
            cleaner.warnings.append(("", "R13 bản chấm câu không khớp chữ với khối Hán nào – KHÔNG dùng", line[:60]))
            log(f"  ⚠ B5 {work}: một dòng chấm câu thủ công không khớp chữ với bản Hán, đã bỏ qua: {line[:40]}…")

    sach = wdir / "03_text_sach"
    sach.mkdir(parents=True, exist_ok=True)
    for lang in ("han", "viet"):
        with open(sach / f"{lang}.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write("".join(t + "\n" for t in text_lines[lang]))
    write_jsonl(scratch / "clean.jsonl", rows_out)
    write_tsv(scratch / "clean_log.tsv", ["quyen", "ngon_ngu", "luat", "so_lan"], log_rows)
    write_tsv(scratch / "loai_tru.tsv", ["id", "ngon_ngu", "ly_do", "noi_dung"], excluded)
    write_tsv(scratch / "canh_bao.tsv", ["id", "loai", "chi_tiet"], cleaner.warnings)
    write_tsv(scratch / "sua_nguon.tsv", SUA_NGUON_HEADER, cleaner.trace)
    got = Counter((row[1][:3], row[0]) for row in cleaner.trace)
    for luat, i, n in expected_fixes(wcfg):
        if got[(luat, i)] != n:
            log(f"  ⚠ B5 {work}: {luat} mục {i} khớp {got[(luat, i)]} lần, cấu hình ghi {n} lần"
                f" – xem config/works/{work}.yaml")
    log(f"  B5 {work}: han.txt {len(text_lines['han'])} dòng, viet.txt {len(text_lines['viet'])} dòng; "
        f"loại trừ {len(excluded)} khối; {len(cleaner.warnings)} cảnh báo; "
        + ", ".join(f"{k.split('_')[0]}×{v}" for k, v in sorted(cleaner.cnt.items())))
    return {"han": len(text_lines["han"]), "viet": len(text_lines["viet"]), "warnings": len(cleaner.warnings)}
