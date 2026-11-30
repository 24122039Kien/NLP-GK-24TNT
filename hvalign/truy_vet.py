"""Truy vết 03_text_sach → 04_dong_hang và bảng hiệu đính cho bài nộp.

Nguyên tắc (theo nhận xét của giảng viên 30/11): dóng hàng và hiệu đính chỉ GHÉP / CHIA text sạch, không được
thêm, bớt hay đổi chữ. Mọi sửa chữ phải làm ở Bước 5 (R14/R15, có truy vết) để nằm sẵn trong 03_text_sach.

doi_chieu() kiểm điều đó bằng chữ, không dựa vào mã câu:
  * mỗi vế Hán (Việt) của TSV phải là một đoạn LIÊN TỤC của han.txt (viet.txt), theo đúng thứ tự, bỏ qua
    khoảng trắng và xuống dòng;
  * phần text sạch nằm giữa hai vế liên tiếp (khoảng hở) là phần không vào TSV – phải giải thích được bằng
    câu máy không ghép được hoặc cặp người bỏ (quyết định `sai` có lý do).
"""
from __future__ import annotations

import re
from pathlib import Path

from . import review

_WS = re.compile(r"\s+")
LANGS = ("han", "viet")

# nhãn loại hiệu đính (sheet HIEU_DINH, TRUY_VET, THONG_KE, bao_cao.md)
LOAI = {
    "ranh_gioi": "Chia lại ranh giới (dời chữ giữa các cặp kề nhau, không đổi chữ)",
    "bo_thua": "Bỏ cặp thừa sau khi chia lại ranh giới (nội dung đã dời sang cặp kề)",
    "bo": "Bỏ cặp (nội dung không đưa vào TSV)",
    "gop": "Gộp với cặp ngay sau",
    "dung": "Xác nhận đúng, có ghi chú",
}
LOAI_NGAN = {"ranh_gioi": "chia lại ranh giới", "bo_thua": "bỏ cặp thừa", "bo": "bỏ cặp", "gop": "gộp cặp",
             "dung": "xác nhận đúng"}
TEN_LUAT = {"R14_sua_nguon": "R14 sửa chữ", "R15_noi_dong": "R15 nối dòng"}
LY_DO_MAC_DINH = {
    "ranh_gioi": "Máy đặt ranh giới cặp lệch so với nghĩa; người đọc đối chiếu Hán–Việt và dời ranh giới.",
    "bo_thua": "Nội dung đã dời vào cặp kề khi chia lại ranh giới.",
    "gop": "Hai cặp liền nhau thực ra là một câu dịch.",
}


def nows(s: str) -> str:
    return _WS.sub("", s)


def _index(text: str) -> tuple[str, list[int]]:
    keep = [(i, c) for i, c in enumerate(text) if not c.isspace()]
    return "".join(c for _, c in keep), [i for i, _ in keep]


def _span(text: str, pos: list[int], a: int, b: int) -> str:
    return _WS.sub(" ", text[pos[a]:pos[b - 1] + 1]).strip()


def doi_chieu(pairs: list[dict], sach: Path) -> dict:
    """{lang: {"thieu": [số cặp có vế không lấy được từ text sạch], "ho": [(trước cặp số, chữ)], "so_ve": n}}."""
    out = {}
    for lang in LANGS:
        f = sach / f"{lang}.txt"
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        flat, pos = _index(text)
        cur, thieu, ho = 0, [], []
        for i, p in enumerate(pairs, start=1):
            t = nows(p[lang])
            j = flat.find(t, cur) if t else -1
            if j < 0:
                thieu.append(i)
                continue
            if j > cur:
                ho.append((i, _span(text, pos, cur, j)))
            cur = j + len(t)
        if cur < len(flat):
            ho.append((len(pairs) + 1, _span(text, pos, cur, len(flat))))
        out[lang] = {"thieu": thieu, "ho": ho, "so_ve": len(pairs)}
    return out


def khong_ghep(project, work: str) -> list[dict]:
    from .report import read_tsv
    return read_tsv(project.scratch(work) / "khong_ghep.tsv")


def giai_thich_ho(project, work: str, dc: dict, machine: list[dict], decisions: dict) -> list[list]:
    """Mỗi khoảng hở → [bản, trước cặp số, nội dung, lý do]. Lý do rỗng = KHÔNG giải thích được (lỗi)."""
    kg = {lang: [(nows(r["noi_dung"]), r.get("ly_do", "")) for r in khong_ghep(project, work)
                 if r.get("ngon_ngu") == lang] for lang in LANGS}
    dropped = {lang: [] for lang in LANGS}
    for m in machine:
        d = decisions.get(review.key_of(m))
        if d and d["quyet_dinh"] == "sai":
            for lang in LANGS:
                dropped[lang].append((nows(m[lang]), "người bỏ cặp: " + (d.get("ghi_chu") or "(không ghi lý do)")))
    rows = []
    for lang in LANGS:
        for before, chunk in dc[lang]["ho"]:
            rest, why = nows(chunk), []
            for t, reason in [(t, "câu máy không ghép được" + (f" ({r})" if r else "")) for t, r in kg[lang]] \
                    + dropped[lang]:
                if t and t in rest:
                    rest = rest.replace(t, "", 1)
                    if reason not in why:
                        why.append(reason)
            rows.append(["Hán" if lang == "han" else "Việt", before, chunk, "; ".join(why) if not rest else ""])
    return rows


def hieu_dinh(machine: list[dict], final: list[dict], decisions: dict, dc: dict) -> list[dict]:
    """Mọi quyết định đang áp, theo thứ tự cặp máy, kèm loại, chữ trước/sau và lý do."""
    pos = {review.key_of(m): i for i, m in enumerate(machine)}
    fidx = {p["khoa"]: i for i, p in enumerate(final, start=1)}
    gaps = {lang: nows("".join(c for _, c in dc[lang]["ho"])) for lang in LANGS}
    last_final, out = 0, []
    for m in machine:
        k = review.key_of(m)
        if k in fidx:
            last_final = fidx[k]
        d = decisions.get(k)
        if not d:
            continue
        q = d["quyet_dinh"]
        after = final[fidx[k] - 1] if k in fidx else None
        before_han, before_viet = m["han"], m["viet"]
        if q == "gop":
            nxt = machine[pos[d["gop_voi"]]] if d["gop_voi"] in pos else {"han": "?", "viet": "?"}
            before_han, before_viet = f'{m["han"]} ‖ {nxt["han"]}', f'{m["viet"]} ‖ {nxt["viet"]}'
            loai = "gop"
        elif q == "sai":
            gone = all(nows(m[lang]) and nows(m[lang]) in gaps[lang] for lang in LANGS)
            loai = "bo" if gone else "bo_thua"
        elif q == "sua":
            loai = "ranh_gioi"
        else:
            loai = "dung"
        out.append({"stt": fidx.get(k, ""), "sau_cap": last_final, "vol": m["vol"], "member": m["member"],
                    "nguoi": d.get("nguoi", ""), "loai": loai, "han_truoc": before_han, "viet_truoc": before_viet,
                    "han_sau": after["han"] if after and loai != "bo_thua" else "",
                    "viet_sau": after["viet"] if after and loai != "bo_thua" else "",
                    "ly_do": d.get("ghi_chu") or LY_DO_MAC_DINH.get(loai, ""), "khoa": k})
    return out


def kiem_tra(dc: dict, ho_rows: list[list]) -> list[str]:
    """Lỗi truy vết (rỗng = đạt)."""
    errs = []
    for lang in LANGS:
        if dc[lang]["thieu"]:
            n = dc[lang]["thieu"]
            errs.append(f"{len(n)} vế {'Hán' if lang == 'han' else 'Việt'} không lấy được từ 03_text_sach "
                        f"(chữ bị thêm/đổi sau Bước 5), đầu tiên: cặp {n[0]}")
    bad = [r for r in ho_rows if not r[3]]
    if bad:
        errs.append(f"{len(bad)} đoạn của 03_text_sach không có trong TSV mà không rõ lý do, đầu tiên: "
                    f"{bad[0][0]} trước cặp {bad[0][1]}: {bad[0][2][:40]}")
    return errs
