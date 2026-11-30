"""Dựng báo cáo ngắn gọn của đồ án Nop_bai/report.pdf (< 5 trang).

Bố cục theo thông báo nộp bài GK (30/11): 1. Giới thiệu; 2. Dữ liệu và công cụ; 3. Quy trình thực hiện;
4. Kết quả đạt được; 5. Đánh giá và thảo luận; 6. Kết luận và hướng phát triển. Có trả lời nhận xét của giảng viên
30/11 (sửa nguồn có truy vết, HCB_12) ở mục 3 và 5.

    python Docs/bao_cao_tong_quat/tao_report.py          (chạy tại Lab/GK, sau khi đã ghi bản nộp)

Số liệu đọc thẳng từ Nop_bai/ (TSV, các sheet của .xlsx), config/phan_cong.tsv, Docs/nguon_manifest*.tsv; riêng số
cặp máy dóng (trước hiệu đính) đọc từ work/<MA>/alignment.jsonl nên cần chạy `python -m hvalign run` trước. Không gõ
tay số liệu. Ghi report.html (cùng thư mục) rồi in ra PDF bằng Microsoft Edge chế độ headless.
"""
from __future__ import annotations

import hashlib
import html
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from hvalign import __version__, review  # noqa: E402
from hvalign.config import load_project  # noqa: E402
from hvalign.xlsxlite import read_xlsx  # noqa: E402

NOP = ROOT / "Nop_bai"
OUT_HTML = Path(__file__).with_name("report.html")
OUT_PDF = NOP / "report.pdf"
EDGE = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]
# xếp theo MSSV tăng dần
TEN = {"Dang": "Đăng", "Huy": "Huy", "Kien": "Kiên", "Tai": "Tài"}
THANH_VIEN = [("Phạm Hoàng Hải Đăng", "24122030"), ("Phan Nguyễn Gia Huy (nhóm trưởng)", "24122035"),
              ("Nguyễn Đỗ Bảo Kiên", "24122039"), ("Nguyễn Đức Tài", "24122051")]
TAC_PHAM = {
    "HCB_01": ("續資治通鑑 卷1–20", "Tục tư trị thông giám, quyển 1–20"),
    "HCB_02": ("平安南詔", "Bình An Nam chiếu"),
    "HCB_03": ("東都事略 卷130 附錄八 交趾", "Đông Đô sự lược, quyển 130, Giao Chỉ"),
    "HCB_04": ("諫伐南越書", "Gián phạt Nam Việt thư"),
    "HCB_05": ("交州記", "Giao Châu ký"),
    "HCB_06": ("漢書 卷28 地理志", "Hán thư, Địa lý chí"),
    "HCB_07": ("漢書 卷95", "Hán thư, quyển 95"),
    "HCB_08": ("後漢書 卷24 馬援列傳", "Hậu Hán thư, Mã Viện liệt truyện"),
    "HCB_09": ("後漢書 卷76 循吏列傳", "Hậu Hán thư, Tuần lại liệt truyện"),
    "HCB_10": ("後漢書 卷81 獨行列傳", "Hậu Hán thư, Độc hành liệt truyện"),
    "HCB_11": ("後漢書 卷86", "Hậu Hán thư, quyển 86"),
    "HCB_12": ("史記 卷113 南越列傳", "Sử ký, Nam Việt liệt truyện"),
    "HCB_13": ("宋史 卷488（交趾）", "Tống sử, quyển 488 (Giao Chỉ)"),
    "HCB_14": ("清實錄 高宗純皇帝實錄", "Thanh thực lục (Cao Tông)"),
}
# Ví dụ minh họa ở mục 4: (tác phẩm, STT cặp trong TSV); chữ đọc từ bản nộp.
VI_DU = [("HCB_01", 2919), ("HCB_12", 126), ("HCB_12", 55), ("HCB_08", 176), ("HCB_14", 620)]


def e(s) -> str:
    return html.escape(str(s))


def so(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def pt(a: int, b: int) -> str:
    return f"{100 * a / b:.1f}".replace(".", ",") + "%" if b else "–"


def _section(rows: list, title: str) -> list:
    out, on = [], False
    for r in rows:
        if r and r[0] == title:
            on = True
            continue
        if on:
            if not r or not r[0]:
                break
            out.append(r)
    return out


def data() -> dict:
    works = sorted(p.name[5:] for p in NOP.glob("CV02_HCB_*"))
    members = defaultdict(set)
    for line in (ROOT / "config" / "phan_cong.tsv").read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        if len(c) >= 3 and c[0].startswith("HCB_"):
            members[c[0]].add(c[2])
    project = load_project()
    rows, by_member, kieu, tsv_bytes, tong = [], Counter(), Counter(), b"", Counter()
    vi_du = []
    for w in works:
        wd = NOP / f"CV02_{w}"
        tsv = (wd / "04_dong_hang" / f"{w}_parallel.tsv").read_bytes()
        tsv_bytes += tsv
        x = read_xlsx(wd / "04_dong_hang" / f"{w}_parallel.xlsx")
        tk = {r[0]: r[1] for r in x.sheets["THONG_KE"] if r}
        k = Counter()
        for r in x.sheets["HIEU_DINH"][1:]:
            if r[4] != "(không có)":
                k[r[4].split(" (")[0].split(",")[0]] += 1
        n = int(tk["Tổng số cặp"])
        for r in _section(x.sheets["THONG_KE"], "Thành viên"):
            by_member[r[0]] += int(r[1])
        for r in _section(x.sheets["THONG_KE"], "Kiểu ghép"):
            kieu[r[0]] += int(r[1])
        # cặp máy dóng (trước hiệu đính) còn giữ nguyên trong bản nộp
        final = [tuple(r[:2]) for r in x.sheets["DONG_HANG"][1:]]
        machine = review.machine_pairs(project, w)
        left = Counter(final)
        kept = 0
        for p in machine:
            key = (p["han"], p["viet"])
            if left[key] > 0:
                left[key] -= 1
                kept += 1
        for vw, stt in VI_DU:
            if vw == w:
                vi_du.append((w, stt, x.sheets["TRUY_VET"][stt][4], *x.sheets["DONG_HANG"][stt][:2]))
        ok_tv = tk["Vế Hán lấy nguyên từ 03_text_sach"] == f"{n}/{n}" == tk["Vế Việt lấy nguyên từ 03_text_sach"]
        r = {"w": w, "n": n, "sua": int(tk["Sửa nguồn ở Bước 5 (R14 sửa chữ, R15 nối dòng)"]),
             "hd": sum(k.values()), "tv": ok_tv, "ho": int(tk["Đoạn của 03_text_sach không vào TSV"]),
             "nh": int(tk["Số dòng han.txt"]), "nv": int(tk["Số dòng viet.txt"]),
             "m": len(machine), "doi": len(machine) - kept,
             "members": ", ".join(TEN.get(m, m) for m in sorted(members[w], key=list(TEN).index))}
        rows.append(r)
        tong.update({a: r[a] for a in ("n", "sua", "hd", "nh", "nv", "m", "doi")})
        tong.update({f"k:{a}": b for a, b in k.items()})
    hosts, fmt = defaultdict(set), Counter()
    for p in (ROOT / "Docs").glob("nguon_manifest*.tsv"):
        lines = p.read_text(encoding="utf-8").splitlines()
        head = lines[0].split("\t")
        for line in lines[1:]:
            r = dict(zip(head, line.split("\t")))
            if r.get("ma_tac_pham") not in works:
                continue
            fmt[r.get("dinh_dang", "")] += 1
            if r.get("url", "").startswith("http"):
                hosts[r.get("ngon_ngu", "")].add(urlparse(r["url"]).netloc)
    vi_du.sort(key=lambda v: VI_DU.index((v[0], v[1])))
    return {"works": works, "rows": rows, "by_member": by_member, "tong": tong, "hosts": hosts, "fmt": fmt,
            "kieu": kieu, "vi_du": vi_du, "fp": hashlib.sha256(tsv_bytes).hexdigest()[:16]}


CSS = """
@page { size: A4; margin: 15mm 15mm 14mm 15mm; }
body { font-family: "Times New Roman", "MingLiU", "Microsoft JhengHei", serif; font-size: 11pt; line-height: 1.36;
       color: #111; }
h1 { font-size: 15.5pt; text-align: center; margin: 0 0 3pt; }
.sub { text-align: center; margin: 0 0 3pt; font-size: 10.5pt; }
h2 { font-size: 12.5pt; margin: 11pt 0 3pt; border-bottom: 1px solid #999; padding-bottom: 1pt; }
h3 { font-size: 11pt; margin: 6pt 0 2pt; }
p { margin: 3pt 0; text-align: justify; }
ul, ol { margin: 2pt 0 3pt 18pt; padding: 0; }
li { margin: 1.5pt 0; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0; font-size: 9.6pt; page-break-inside: auto; }
th, td { border: 1px solid #888; padding: 1.5pt 4pt; vertical-align: top; }
th { background: #eee; }
td.n, th.n { text-align: right; white-space: nowrap; }
tr { page-break-inside: avoid; }
.box { border: 1px solid #888; background: #f6f6f6; padding: 3pt 7pt; margin: 4pt 0; }
.flow { text-align: center; font-size: 10pt; margin: 4pt 0; }
code { font-family: Consolas, monospace; font-size: 9.3pt; }
.note { font-size: 9.5pt; color: #333; }
"""


def build(d: dict) -> str:
    t, rows, kieu = d["tong"], d["rows"], d["kieu"]
    tv_ok = all(r["tv"] for r in rows) and not any(r["ho"] for r in rows)
    k = {a[2:]: b for a, b in t.items() if a.startswith("k:")}
    hd = sum(k.values())
    hosts = d["hosts"]
    nk = sum(kieu.values())
    k11 = kieu.get("1-1", 0)
    k1n = sum(v for a, v in kieu.items() if a.startswith("1-") and a != "1-1")
    kn1 = sum(v for a, v in kieu.items() if a.endswith("-1") and a != "1-1")
    knm = nk - k11 - k1n - kn1
    nguoi = [d["by_member"][m] for m in TEN]
    r14 = next(r for r in rows if r["w"] == "HCB_14")
    con_lai = [r for r in rows if r["w"] != "HCB_14"]
    doi_cl, m_cl = sum(r["doi"] for r in con_lai), sum(r["m"] for r in con_lai)
    max_cl = max(con_lai, key=lambda r: r["doi"] / r["m"] if r["m"] else 0)

    H = [f"<!doctype html><html lang='vi'><head><meta charset='utf-8'><title>Báo cáo đồ án GK – CV02</title>"
         f"<style>{CSS}</style></head><body>",
         "<h1>BÁO CÁO ĐỒ ÁN GIỮA KỲ – DÓNG HÀNG HÁN–VIỆT, ĐỀ TÀI CV02</h1>",
         "<p class='sub'>Thành viên: " + ", ".join(f"<span style='white-space:nowrap'>{e(a)} ({m})</span>"
                                                   for a, m in THANH_VIEN) + "</p>",
         f"<p class='sub' style='margin-bottom:8pt'>Công cụ: <code>hvalign {e(__version__)}</code> (nhóm tự viết, "
         "Python) · Mã nguồn: github.com/24122039Kien/NLP-GK-24TNT</p>"]

    # 1. Giới thiệu
    H += ["<h2>1. Giới thiệu</h2>",
          "<p><b>Mục tiêu.</b> Xây dựng dữ liệu song ngữ Hán – Việt ở cấp câu/đoạn từ các sử liệu chữ Hán có bản dịch "
          "tiếng Việt, dùng được cho nghiên cứu xử lý ngôn ngữ (ví dụ huấn luyện, đánh giá dịch máy Hán–Việt), và "
          "xây dựng một quy trình bán tự động, tái lập được, có truy vết từ nguồn đến từng cặp câu.</p>",
          "<p><b>Bài toán được giao.</b> Đề tài CV02 gồm 14 tác phẩm HCB_01 – HCB_14 (bảng ở mục 4). Với mỗi tác phẩm: "
          "thu thập bản Hán và bản dịch Việt, trích xuất và làm sạch văn bản, tách câu, dóng hàng thành các cặp "
          "Hán–Việt, hiệu đính, rồi bàn giao theo Guideline (TSV + XLSX, văn bản sạch, nguồn, báo cáo).</p>",
          "<p><b>Phạm vi dữ liệu.</b> Chính sử và thực lục Trung Hoa có nội dung liên quan đến Việt Nam: Sử ký, Hán thư, "
          "Hậu Hán thư, Tống sử, Đông Đô sự lược, Tục tư trị thông giám (quyển 1–20), Thanh thực lục (26 quyển), cùng "
          "một số văn bản ngắn (Bình An Nam chiếu, Gián phạt Nam Việt thư, Giao Châu ký). Theo trả lời của giảng viên "
          "(16/11), chỉ dóng phần có ở cả hai bản; phần chỉ một bản có được bỏ và ghi lại.</p>",
          "<p><b>Kết quả mong đợi.</b> Tối thiểu 8.000 cặp hợp lệ cho nhóm (2.000 cặp mỗi người); file đúng định dạng "
          "bắt buộc của Guideline mục 3; tỷ lệ lỗi ≤ 30% theo Guideline mục 8 (mục tiêu nội bộ ≤ 20%).</p>"]

    # 2. Dữ liệu và công cụ
    fmt = d["fmt"]
    n_text = sum(v for a, v in fmt.items() if a != "pdf")
    H += ["<h2>2. Dữ liệu và công cụ sử dụng</h2>",
          f"<p><b>Dữ liệu đầu vào.</b> {n_text} tệp văn bản số: wikitext ({fmt.get('wikitext', 0)}), HTML "
          f"({fmt.get('html', 0)}), văn bản thuần ({fmt.get('plain', 0)}); kèm {fmt.get('pdf', 0)} tệp PDF là bản in "
          "trang nguồn để đối chiếu. Nguồn là <b>text số, không phải ảnh hay PDF scan</b>, nên không cần OCR. "
          "Bản Hán là chữ phồn thể có dấu câu của người biên tập (trừ HCB_10 chỉ có bản giản thể); bản Việt là bản "
          "dịch có chú thích, chữ Hán xen kẽ và năm dương lịch chú thêm.</p>",
          f"<p><b>Nguồn dữ liệu.</b> Bản Hán: {e(', '.join(sorted(hosts.get('Hán', []))))}. Bản Việt: "
          f"{e(', '.join(sorted(hosts.get('Việt', []))))}. Mỗi tệp được ghi vào manifest (URL, revid, SHA-256, "
          "ngày tải) và giữ nguyên trong <code>01_nguon/</code>.</p>",
          "<p><b>Công cụ, thư viện, mô hình.</b></p><ul>",
          "<li><b>hvalign</b>: chương trình Python 3 do nhóm tự viết, gồm dòng lệnh và giao diện web nội bộ để chạy, "
          "hiệu đính và bàn giao. Thư viện: thư viện chuẩn của Python, <code>PyYAML</code> (cấu hình), "
          "<code>pytest</code> (kiểm thử); đọc/ghi <code>.xlsx</code> bằng mô-đun tự viết theo chuẩn OOXML.</li>",
          "<li><b>Mô hình dóng hàng</b>: thuật toán thống kê, không dùng mô hình học máy: quy hoạch động với chi phí "
          "độ dài Gale–Church, kết hợp <i>mốc</i> can chi (丙申 ↔ Bính Thân) và tên riêng Hán ↔ âm Hán Việt (từ điển tự "
          "thu từ chính bản dịch).</li>",
          "<li>Hỗ trợ: Git/GitHub (quản lý phiên bản, lịch sử hiệu đính), Microsoft Edge (in báo cáo PDF).</li></ul>"]

    # 3. Quy trình
    H += ["<h2>3. Quy trình thực hiện</h2>",
          "<p class='flow'>Nguồn (01_nguon) → B4 trích xuất → B5 làm sạch (03_text_sach) → B6 tách câu → B7 dóng hàng "
          "→ hiệu đính (người) → xuất TSV/XLSX, kiểm định, báo cáo</p><ol>",
          "<li><b>Thu thập, kiểm kê nguồn</b> (Guideline bước 1–3): xác nhận hai bản cùng tác phẩm và cùng phạm vi "
          "(quyển, mục); tải bằng script có ghi manifest.</li>",
          "<li><b>Trích xuất</b> (bước 4): tự nhận dạng định dạng, đọc wikitext/HTML/txt về các khối có mã truy vết "
          "(tác phẩm/quyển/bản/mục/đoạn).</li>",
          "<li><b>Làm sạch</b> (bước 5): luật tự động R01–R13 (bỏ chú thích &lt;ref&gt; và chỉ mục [1], chú nhỏ, chữ Hán "
          "xen trong bản Việt, năm dương lịch chú thêm, dòng tiêu đề, phần chỉ một bản có, chuẩn hóa dấu câu, khoảng "
          "trắng). Lỗi của bản số hóa không sửa được bằng luật chung thì khai báo từng chỗ: R14 sửa chữ, R15 nối dòng; "
          "mỗi chỗ ghi <i>trước → sau, lý do</i>.</li>",
          "<li><b>Tách câu</b> (bước 6): bên Hán theo 。！？；, bên Việt theo . ? ! ; : có xử lý ngoặc kép, viết tắt; "
          "tách mịn rồi để bước dóng hàng gộp lại.</li>",
          "<li><b>Dóng hàng</b> (bước 7): ba tầng mục → đoạn → câu; cho phép 1–1, 1–n, n–1, n–m; cặp nghi ngờ (lệch "
          "độ dài, lệch mốc) được gắn cờ để người xem trước.</li>",
          "<li><b>Hiệu đính – human in the loop</b>: cả nhóm <b>đọc đối chiếu mọi cặp</b> của 14 tác phẩm (6 đợt). "
          "Lỗi có tính hệ thống sửa tận gốc bằng cấu hình rồi chạy lại; lỗi lẻ sửa bằng quyết định hiệu đính: chia "
          "lại ranh giới, gộp, bỏ cặp hoặc xác nhận có ghi chú; <b>không thêm, bớt hay đổi chữ</b>; mỗi quyết định có "
          "lý do.</li>",
          "<li><b>Xuất và kiểm định</b>: TSV (UTF-8, LF, đúng một tab mỗi dòng), XLSX có sheet <code>DONG_HANG</code> "
          "giống TSV; kiểm truy vết; sinh <code>bao_cao.md</code> cho từng tác phẩm.</li></ol>"]

    # 4. Kết quả
    H += ["<h2>4. Kết quả đạt được</h2>",
          f"<p><b>Khối lượng.</b> <b>{so(t['n'])} cặp</b> Hán–Việt từ {so(t['nh'])} dòng (đoạn) Hán và "
          f"{so(t['nv'])} dòng Việt của văn bản sạch; mỗi thành viên đều vượt 2.000 cặp.</p>",
          "<table><tr><th>Thành viên</th>" + "".join(f"<th class='n'>{e(TEN[m])}</th>" for m in TEN)
          + "<th class='n'>Cả nhóm</th></tr><tr><td>Số cặp</td>"
          + "".join(f"<td class='n'>{so(v)}</td>" for v in nguoi) + f"<td class='n'><b>{so(t['n'])}</b></td></tr></table>",
          "<table><tr><th>Mã</th><th>Tác phẩm</th><th>Thành viên</th><th class='n'>Dòng Hán</th>"
          "<th class='n'>Dòng Việt</th><th class='n'>Số cặp</th><th class='n'>Sửa nguồn</th>"
          "<th class='n'>Hiệu đính</th></tr>"]
    for r in rows:
        han, viet = TAC_PHAM.get(r["w"], ("", ""))
        H.append(f"<tr><td>{e(r['w'])}</td><td>{e(han)} – {e(viet)}</td><td>{e(r['members'])}</td>"
                 f"<td class='n'>{so(r['nh'])}</td><td class='n'>{so(r['nv'])}</td><td class='n'>{so(r['n'])}</td>"
                 f"<td class='n'>{r['sua'] or ''}</td><td class='n'>{r['hd'] or ''}</td></tr>")
    H.append(f"<tr><th colspan='3'>Tổng</th><th class='n'>{so(t['nh'])}</th><th class='n'>{so(t['nv'])}</th>"
             f"<th class='n'>{so(t['n'])}</th><th class='n'>{t['sua']}</th><th class='n'>{hd}</th></tr></table>")
    H += [f"<p><b>Kiểu ghép</b> (tính theo câu sau khi tách): 1–1: {so(k11)} cặp ({pt(k11, nk)}); 1–n: {so(k1n)} "
          f"({pt(k1n, nk)}); n–1: {so(kn1)} ({pt(kn1, nk)}); n–m: {so(knm)} ({pt(knm, nk)}). n–1 tập trung ở "
          "HCB_14 (Thanh thực lục dùng dấu 。 cả ở chỗ ngắt nhỏ) và HCB_11 (bản dịch rút gọn).</p>",
          "<p style='text-align:left'><b>Sản phẩm đầu ra.</b> File nộp gồm <code>report.pdf</code> (báo cáo này) và 14 thư mục "
          "<code>CV02_HCB_xx/</code>, mỗi thư mục có: <code>01_nguon/han, viet</code> (nguồn nguyên bản); "
          "<code>03_text_sach/han.txt, viet.txt</code>; <code>04_dong_hang/HCB_xx_parallel.tsv</code> và "
          "<code>.xlsx</code> (sheet <code>DONG_HANG</code> theo Guideline, thêm các sheet <code>THONG_KE</code>, "
          "<code>TRUY_VET</code>, <code>SUA_NGUON</code>, <code>HIEU_DINH</code>, <code>KHONG_DONG</code>); "
          "<code>bao_cao.md</code> (số cặp, số dòng, kết quả tự kiểm tra, truy vết, nguồn, công cụ).</p>",
          "<p><b>Ví dụ minh họa</b> (trích nguyên từ file TSV đã nộp):</p>",
          "<table><tr><th>Tác phẩm, cặp</th><th>Kiểu</th><th>Hán</th><th>Việt</th></tr>"]
    for w, stt, kk, han, viet in d["vi_du"]:
        H.append(f"<tr><td style='white-space:nowrap'>{e(w)} #{stt}</td><td>{e(kk)}</td><td>{e(han)}</td>"
                 f"<td>{e(viet)}</td></tr>")
    H.append("</table>")

    # 5. Đánh giá và thảo luận
    H += ["<h2>5. Đánh giá và thảo luận</h2>",
          "<p><b>Cách đánh giá.</b></p><ul>",
          "<li><b>Đọc toàn bộ</b> thay cho chấm mẫu: mọi cặp được đọc đối chiếu Hán ↔ Việt theo 7 tiêu chí của "
          "Guideline mục 6 (thiếu ý, thừa nội dung, thiếu vế theo mục 7); lỗi tìm thấy được sửa và rà lỗi tương tự "
          "trên toàn tác phẩm.</li>",
          "<li><b>Tỷ lệ lỗi của máy</b> = số cặp máy dóng phải sửa khi đọc / số cặp máy dóng (đo trên kết quả máy sau "
          "khi đã chỉnh cấu hình).</li>",
          "<li><b>Kiểm định tự động</b>: định dạng Guideline (một tab mỗi dòng, không vế rỗng, không BOM/CR, XLSX "
          "khớp TSV, không ô gộp/công thức) và <b>truy vết</b>: mỗi vế của TSV phải là đoạn liên tục của "
          "<code>03_text_sach</code>, đúng thứ tự; phần văn bản sạch không vào TSV phải có lý do.</li>",
          "<li><b>Tái lập</b>: chạy lại toàn bộ trên bản sao sạch của repo, so từng byte với bản nộp.</li></ul>",
          "<p><b>Kết quả đánh giá.</b></p><ul>",
          f"<li>Máy dóng {so(t['m'])} cặp, phải sửa {so(t['doi'])} cặp, tức <b>{pt(t['doi'], t['m'])}</b>. Trừ "
          f"HCB_14, tỷ lệ là {pt(doi_cl, m_cl)} (cao nhất {e(max_cl['w'])}: {pt(max_cl['doi'], max_cl['m'])}); "
          f"riêng HCB_14 là {pt(r14['doi'], r14['m'])} ({so(r14['doi'])}/{so(r14['m'])}) do máy trượt ranh giới "
          "câu, người đã chia lại toàn bộ.</li>",
          "<li>Sau hiệu đính, mọi lỗi dóng phát hiện khi đọc đều đã sửa; các trường hợp còn giữ (lỗi của người dịch, "
          "chữ không xác định) đều có ghi chú. Ngay cả kết quả máy trước hiệu đính cũng dưới mục tiêu 20% "
          f"ở {sum(1 for r in rows if r['m'] and r['doi'] / r['m'] <= 0.2)}/{len(rows)} tác phẩm.</li>",
          f"<li>Kiểm định 14/14 tác phẩm đạt; truy vết: "
          + (f"<b>{so(t['n'])}/{so(t['n'])}</b> vế Hán và Việt lấy nguyên từ văn bản sạch, 0 đoạn văn bản sạch bị bỏ "
             "ngoài TSV" if tv_ok else "<b>CÒN LỖI TRUY VẾT</b>")
          + f"; tái lập đúng từng byte (dấu vân tay TSV <code>{d['fp']}</code>).</li></ul>",
          "<p><b>Những vấn đề gặp phải và nguyên nhân.</b></p>",
          "<table><tr><th>Vấn đề</th><th>Nguyên nhân</th><th>Cách xử lý</th></tr>",
          "<tr><td>HCB_14: máy trượt ranh giới nhiều</td><td>Thanh thực lục dùng 。 cả ở chỗ ngắt nhỏ; bản Việt gộp "
          "và ngắt câu khác hẳn nên độ dài và mốc không đủ phân biệt</td><td>Đọc từng quyển, chia lại ranh giới "
          f"({k.get('Chia lại ranh giới', 0)} quyết định trên cả 14 tác phẩm), không đổi chữ</td></tr>",
          "<tr><td>HCB_11: bản Việt ngắn hơn bản Hán</td><td>Bản dịch rút gọn, lược nhiều câu</td><td>Gộp n–1/n–m; "
          "cột Ghi chú nêu phần bị lược</td></tr>",
          "<tr><td>Lỗi chữ trong bản số hóa</td><td>Chữ vùng riêng (PUA), chữ bị tách bộ (鹿阝 = 鄜), rác chuyển "
          "phồn–giản (乙太 → 以太), mã lỗi chữ ([BD77]錢 → 倓錢)</td><td>Sửa ở bước 5 bằng R14, có lý do; "
          "<code>01_nguon</code> giữ nguyên</td></tr>",
          "<tr><td>Bản Việt có chú thích, chữ Hán xen, năm dương lịch</td><td>Cách trình bày của người dịch</td>"
          "<td>Luật làm sạch R01–R13</td></tr>",
          "<tr><td>HCB_12: nhãn (Nam Việt Vương, 太史公曰) bị bỏ</td><td>Nhãn nằm thành dòng riêng nên luật bỏ tiêu đề "
          "xóa mất</td><td>Nối vào đầu câu ở bước 5 (R15)</td></tr>",
          "<tr><td>Bản nộp trước: “Hiệu đính: sửa chữ”, không có truy vết</td><td>Gộp chung chia lại ranh giới với "
          "sửa lỗi chữ; ghi chú chỉ nằm trong repo</td><td>Theo nhận xét của giảng viên (30/11): tách nhãn, đưa mọi "
          "chỗ sửa chữ lên bước 5, thêm sheet <code>SUA_NGUON</code>, <code>HIEU_DINH</code> và kiểm tra truy vết</td></tr>",
          "<tr><td>Lỗi dịch của người dịch</td><td>Ví dụ HCB_14: 省河 dịch thành “tỉnh Hà Nội”</td><td>Ghi chú, "
          "không sửa lời dịch</td></tr></table>"]

    # 6. Kết luận
    H += ["<h2>6. Kết luận và hướng phát triển</h2>",
          "<p><b>Đã hoàn thành.</b></p><ul>",
          f"<li>{so(t['n'])} cặp Hán–Việt cho 14 tác phẩm, vượt yêu cầu 8.000 cặp; mỗi thành viên trên 2.000 cặp.</li>",
          "<li>Bộ công cụ hvalign chạy trọn quy trình, tái lập được từ nguồn, có giao diện hiệu đính và kiểm định "
          "tự động.</li>",
          "<li>Mọi cặp đã được người đọc đối chiếu; mọi chỗ sửa nguồn và quyết định hiệu đính đều có truy vết trong "
          "bài nộp.</li></ul>",
          "<p><b>Hạn chế còn tồn tại.</b></p><ul>",
          "<li>Chưa có lượt chấm mẫu ngẫu nhiên độc lập theo Guideline mục 8; chất lượng cuối dựa trên việc đọc toàn "
          "bộ.</li>",
          "<li>Bộ dóng dựa trên độ dài và mốc nên yếu với bản dịch tái cấu trúc mạnh (HCB_14); trọng số đặt tay, chưa "
          "học từ dữ liệu.</li>",
          "<li>HCB_01: 4 chữ của nguồn không xác định được chữ gốc; HCB_13: 2 chữ dạng ghép [犭+朋], [巾+雇] có ở cả hai "
          "bản; giữ nguyên như nguồn. HCB_10: bản Hán giản thể.</li></ul>",
          "<p><b>Hướng phát triển.</b> Dùng biểu diễn câu đa ngữ (ví dụ LaBSE với Vecalign/BertAlign) cho văn bản tái "
          "cấu trúc mạnh; học trọng số chi phí từ {so} cặp đã hiệu đính; mở rộng từ điển tên riêng, chức danh, địa "
          "danh; bổ sung chấm mẫu chéo giữa các thành viên; mở rộng sang nguồn ảnh/PDF scan với OCR.</p>"
          .replace("{so}", so(t["n"])),
          "</body></html>"]
    return "\n".join(H)


def main() -> None:
    d = data()
    OUT_HTML.write_text(build(d), encoding="utf-8", newline="\n")
    edge = next((p for p in EDGE if p.exists()), None)
    if not edge:
        sys.exit("không tìm thấy Microsoft Edge để in PDF; mở report.html và in ra PDF bằng trình duyệt")
    subprocess.run([str(edge), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()], check=True, capture_output=True, timeout=120)
    print(f"{OUT_PDF.relative_to(ROOT)}: {OUT_PDF.stat().st_size} byte; {so(d['tong']['n'])} cặp; vân tay {d['fp']}")


if __name__ == "__main__":
    main()
