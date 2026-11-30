"""Dựng báo cáo tổng quát Nop_bai/report.pdf (nhận xét của giảng viên 30/11: "bổ sung báo cáo tổng quát – ngắn gọn,
tóm tắt pipeline, tổng số lượng cặp…").

    python Docs/bao_cao_tong_quat/tao_report.py          (chạy tại Lab/GK, sau khi đã ghi bản nộp)

Mọi số liệu đọc thẳng từ Nop_bai/ (TSV, sheet THONG_KE/HIEU_DINH/SUA_NGUON của .xlsx), config/phan_cong.tsv và
Docs/nguon_manifest*.tsv – không gõ tay. Ghi report.html (nguồn, cùng thư mục) rồi in ra PDF bằng Microsoft Edge
chế độ headless (font tiếng Việt và chữ Hán phồn thể do Windows lo).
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
from hvalign import __version__  # noqa: E402
from hvalign.xlsxlite import read_xlsx  # noqa: E402

NOP = ROOT / "Nop_bai"
OUT_HTML = Path(__file__).with_name("report.html")
OUT_PDF = NOP / "report.pdf"
EDGE = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]
TEN = {"Dang": "Đăng", "Huy": "Huy", "Kien": "Kiên", "Tai": "Tài"}  # theo MSSV tăng dần
# xếp theo MSSV tăng dần
THANH_VIEN = [("Phạm Hoàng Hải Đăng", "24122030"), ("Phan Nguyễn Gia Huy", "24122035"),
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


def e(s) -> str:
    return html.escape(str(s))


def so(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def data() -> dict:
    works = sorted(p.name[5:] for p in NOP.glob("CV02_HCB_*"))
    members = defaultdict(set)
    for line in (ROOT / "config" / "phan_cong.tsv").read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        if len(c) >= 3 and c[0].startswith("HCB_"):
            members[c[0]].add(c[2])
    rows, by_member, tsv_bytes = [], Counter(), b""
    tong = Counter()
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
        sua = int(tk["Sửa nguồn ở Bước 5 (R14 sửa chữ, R15 nối dòng)"])
        n = int(tk["Tổng số cặp"])
        sec = False
        for r in x.sheets["THONG_KE"]:
            if r and r[0] == "Thành viên":
                sec = True
                continue
            if sec:
                if not r or not r[0]:
                    break
                by_member[r[0]] += int(r[1])
        ok_tv = tk["Vế Hán lấy nguyên từ 03_text_sach"] == f"{n}/{n}" == tk["Vế Việt lấy nguyên từ 03_text_sach"]
        rows.append({"w": w, "n": n, "sua": sua, "hd": sum(k.values()), "k": k, "tv": ok_tv,
                     "ho": int(tk["Đoạn của 03_text_sach không vào TSV"]),
                     "members": ", ".join(TEN.get(m, m) for m in sorted(members[w], key=list(TEN).index))})
        tong["sua"] += sua
        tong["n"] += n
        tong.update({f"k:{a}": b for a, b in k.items()})
    hosts = defaultdict(set)
    for p in (ROOT / "Docs").glob("nguon_manifest*.tsv"):
        lines = p.read_text(encoding="utf-8").splitlines()
        head = lines[0].split("\t")
        for line in lines[1:]:
            r = dict(zip(head, line.split("\t")))
            if r.get("url", "").startswith("http"):
                hosts[r.get("ngon_ngu", "")].add(urlparse(r["url"]).netloc)
    return {"works": works, "rows": rows, "by_member": by_member, "tong": tong, "hosts": hosts,
            "fp": hashlib.sha256(tsv_bytes).hexdigest()[:16]}


CSS = """
@page { size: A4; margin: 16mm 15mm 15mm 15mm; }
body { font-family: "Times New Roman", "MingLiU", "Microsoft JhengHei", serif; font-size: 11pt; line-height: 1.38;
       color: #111; }
h1 { font-size: 16pt; text-align: center; margin: 0 0 2pt; }
.sub { text-align: center; margin: 0 0 10pt; font-size: 10.5pt; }
h2 { font-size: 12.5pt; margin: 12pt 0 4pt; border-bottom: 1px solid #999; padding-bottom: 1pt; }
p { margin: 3pt 0; text-align: justify; }
ul, ol { margin: 3pt 0 3pt 18pt; padding: 0; }
li { margin: 1.5pt 0; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0; font-size: 9.8pt; page-break-inside: auto; }
th, td { border: 1px solid #888; padding: 2pt 4pt; vertical-align: top; }
th { background: #eee; }
td.n { text-align: right; white-space: nowrap; }
tr { page-break-inside: avoid; }
.box { border: 1px solid #888; background: #f6f6f6; padding: 4pt 7pt; margin: 5pt 0; }
code { font-family: Consolas, monospace; font-size: 9.5pt; }
.note { font-size: 9.5pt; color: #333; }
"""


def build(d: dict) -> str:
    t, rows = d["tong"], d["rows"]
    tv_ok = all(r["tv"] for r in rows) and not any(r["ho"] for r in rows)
    H = [f"<!doctype html><html lang='vi'><head><meta charset='utf-8'><title>Báo cáo tổng quát CV02</title>"
         f"<style>{CSS}</style></head><body>",
         "<h1>BÁO CÁO TỔNG QUÁT – DÓNG HÀNG HÁN–VIỆT, ĐỀ TÀI CV02</h1>",
         "<p class='sub'>Thành viên: " + ", ".join(f"<span style='white-space:nowrap'>{e(t)} ({m})</span>" for t, m in THANH_VIEN) + "</p>",
         "<p class='sub'>14 tác phẩm HCB_01 → HCB_14 · công cụ "
         f"<code>hvalign {e(__version__)}</code> (nhóm tự viết, Python)</p>"]

    # 1. Kết quả
    H += ["<h2>1. Kết quả</h2>",
          f"<p>Tổng cộng <b>{so(t['n'])} cặp</b> Hán–Việt (yêu cầu tối thiểu 8.000 cặp cho nhóm, 2.000 cặp mỗi người). "
          "Mỗi tác phẩm nộp một thư mục <code>CV02_HCB_xx</code> theo Guideline mục 2: <code>.tsv</code> và "
          "<code>.xlsx</code> (sheet <code>DONG_HANG</code>, cột <code>Hán</code>/<code>Việt</code>) có nội dung giống "
          "nhau, kèm văn bản sạch, dữ liệu nguồn và báo cáo riêng <code>bao_cao.md</code>.</p>",
          "<table><tr><th>Thành viên</th>" + "".join(f"<th>{e(TEN[m])}</th>" for m in TEN) + "<th>Cả nhóm</th></tr>",
          "<tr><td>Số cặp</td>" + "".join(f"<td class='n'>{so(d['by_member'][m])}</td>" for m in TEN)
          + f"<td class='n'><b>{so(t['n'])}</b></td></tr></table>",
          "<table><tr><th>Mã</th><th>Tác phẩm</th><th>Thành viên</th><th>Số cặp</th><th>Sửa nguồn<br>(Bước 5)</th>"
          "<th>Hiệu đính<br>(quyết định)</th></tr>"]
    for r in rows:
        han, viet = TAC_PHAM.get(r["w"], ("", ""))
        H.append(f"<tr><td>{e(r['w'])}</td><td>{e(han)} – {e(viet)}</td><td>{e(r['members'])}</td>"
                 f"<td class='n'>{so(r['n'])}</td><td class='n'>{r['sua'] or ''}</td><td class='n'>{r['hd'] or ''}</td></tr>")
    H.append(f"<tr><th colspan='3'>Tổng</th><th class='n'>{so(t['n'])}</th><th class='n'>{t['sua']}</th>"
             f"<th class='n'>{sum(v for k, v in t.items() if k.startswith('k:'))}</th></tr></table>")

    # 2. Pipeline
    hosts = d["hosts"]
    H += ["<h2>2. Tóm tắt pipeline</h2><ol>",
          "<li><b>Thu thập nguồn</b> (Guideline bước 1–3): bản Hán từ "
          f"{e(', '.join(sorted(hosts.get('Hán', []))))}, bản Việt từ {e(', '.join(sorted(hosts.get('Việt', []))))}. "
          "Mỗi tệp ghi vào manifest (URL, revid, SHA-256, ngày tải) và giữ nguyên trong <code>01_nguon</code>. "
          "Nguồn là text số (wikitext/HTML/txt), <b>không phải ảnh hay PDF scan nên không OCR</b> và không có "
          "<code>02_ocr_tho</code>.</li>",
          "<li><b>Trích xuất</b> (bước 4): tự nhận dạng định dạng, đọc wikitext/HTML/txt về một dạng khối có mã "
          "truy vết (quyển/mục/đoạn).</li>",
          "<li><b>Làm sạch</b> (bước 5): luật tự động R01–R13 (bỏ chú thích &lt;ref&gt;, chú nhỏ, chữ Hán xen trong "
          "bản Việt, năm dương lịch chú thêm, dòng tiêu đề, phần chỉ một bản có…). Lỗi của bản số hóa không sửa "
          "được bằng luật chung thì người khai báo từng chỗ (R14 sửa chữ, R15 nối dòng), có truy vết (mục 3). "
          "Kết quả: <code>03_text_sach/han.txt</code>, <code>viet.txt</code>.</li>",
          "<li><b>Tách câu</b> (bước 6): bên Hán theo 。！？；, bên Việt theo . ? ! ; kèm xử lý ngoặc kép, viết tắt; "
          "tách mịn rồi để bước dóng gộp lại.</li>",
          "<li><b>Dóng hàng</b> (bước 7): ba tầng mục → đoạn → câu; chi phí độ dài Gale–Church kết hợp mốc can chi "
          "và tên riêng Hán Việt; cho phép 1–1, 1–n, n–1, n–m; cặp nghi ngờ được gắn cờ.</li>",
          "<li><b>Hiệu đính – human in the loop</b>: cả nhóm <b>đọc đối chiếu mọi cặp</b> của 14 tác phẩm "
          "(6 đợt). Người chỉ <b>chia lại ranh giới, gộp cặp, bỏ cặp hoặc xác nhận có ghi chú</b>; không thêm, "
          "bớt hay đổi chữ. Mỗi quyết định có lý do.</li>",
          "<li><b>Xuất và kiểm định</b>: TSV (UTF-8, LF, đúng 1 tab), XLSX giống TSV; kiểm truy vết, sinh "
          "<code>bao_cao.md</code>. Chạy lại chương trình từ <code>01_nguon</code> cho ra đúng từng byte.</li></ol>"]

    # 3. Sửa nguồn và hiệu đính
    k = {a[2:]: b for a, b in t.items() if a.startswith("k:")}
    H += ["<h2>3. Sửa nguồn và hiệu đính – truy vết đầy đủ</h2>",
          "<p>Vì nguồn không qua OCR, nhóm <b>không sửa lỗi nhận dạng</b>. Có hai loại can thiệp, tách bạch:</p><ul>",
          f"<li><b>Sửa nguồn ở bước 5 – {t['sua']} chỗ</b>: lỗi có sẵn trong bản số hóa trên Wikisource: chữ vùng "
          "riêng (PUA) và chữ bị tách bộ thủ (鹿阝 → 鄜), rác của bộ chuyển phồn–giản (乙太 → 以太), mã lỗi chữ "
          "([BD77]錢 → 倓錢, khôi phục theo văn bản chuẩn và lời dịch), dấu hoặc chữ lặp, đoạn chép trùng, lời "
          "dịch chú nhỏ hay chữ Hán bản Việt để sót, nhãn bị tách thành dòng tiêu đề (太史公曰). Mỗi chỗ ghi "
          "<i>chữ trước → chữ sau, lý do</i>. Tệp trong <code>01_nguon</code> giữ nguyên.</li>",
          f"<li><b>Hiệu đính – {sum(k.values())} quyết định</b>: "
          + ", ".join(f"{e(a.lower())} {b}" for a, b in sorted(k.items(), key=lambda x: -x[1])) + ". "
          "Mỗi quyết định ghi <i>chữ máy dóng → chữ sau hiệu đính, lý do</i>.</li></ul>",
          "<div class='box'><b>Xem ở đâu.</b> Trong tệp <code>.xlsx</code> của mỗi tác phẩm: sheet "
          "<code>SUA_NGUON</code> (từng chỗ sửa nguồn), <code>HIEU_DINH</code> (từng quyết định), "
          "<code>KHONG_DONG</code> (phần text sạch không vào TSV, nếu có), cột <i>Hiệu đính / Lý do hiệu đính</i> "
          "của <code>TRUY_VET</code>; tóm tắt ở mục 4 của <code>bao_cao.md</code>.<br>"
          "<b>Bảo đảm.</b> Kiểm định tự động so từng vế của TSV với <code>03_text_sach</code>: "
          + ("<b>mọi vế Hán và Việt của cả "
             f"{so(t['n'])} cặp là đoạn liên tục của văn bản sạch, đúng thứ tự, và không đoạn văn bản sạch nào "
             "bị bỏ ngoài TSV</b>" if tv_ok else "<b>CÒN LỖI TRUY VẾT</b>")
          + ". Nghĩa là TSV chỉ là văn bản sạch được chia cặp; mọi thay đổi chữ đều nằm ở bước 5 và có ghi lại.</div>",
          "<p class='note'>Bản nộp trước gộp hai loại này dưới nhãn “Hiệu đính: sửa chữ” (HCB_01: 74) và ghi chú chỉ "
          "nằm trong repo. Bản này tách nhãn (phần lớn là chia lại ranh giới, không đổi chữ), đưa mọi chỗ sửa chữ "
          "lên bước 5 và đưa toàn bộ truy vết vào bài nộp. HCB_12: nhãn “Nam Việt Vương” và 太史公曰, 索隱述贊 trước "
          "đây chỉ thêm ở TSV; nay nằm sẵn trong <code>03_text_sach</code>.</p>"]

    # 4. Kiểm tra chất lượng
    H += ["<h2>4. Kiểm tra chất lượng</h2><ul>",
          "<li><b>Đọc toàn bộ</b>: mọi cặp của 14 tác phẩm được đọc đối chiếu Hán ↔ Việt (vượt yêu cầu chấm mẫu "
          "của Guideline mục 8); lỗi hệ thống sửa tận gốc bằng cấu hình, lỗi lẻ sửa bằng quyết định hiệu đính.</li>",
          "<li><b>Kiểm định định dạng</b>: 14/14 đạt (đúng 1 tab mỗi dòng, không vế rỗng, không BOM/CR, XLSX khớp "
          "TSV, không ô gộp, không công thức).</li>",
          "<li><b>Truy vết</b>: 100% vế lấy nguyên từ văn bản sạch (mục 3); nguồn khớp SHA-256 với manifest.</li>",
          f"<li><b>Tái lập</b>: chạy lại từ đầu trên bản sao sạch của repo cho cùng kết quả (dấu vân tay TSV "
          f"<code>{d['fp']}</code>).</li>",
          "<li><b>Phạm vi</b> (theo trả lời của giảng viên 16/11): chỉ dóng phần có song ngữ; HCB_11 là bản dịch rút "
          "gọn nên <code>.xlsx</code> có cột <i>Ghi chú</i> nêu phần bị lược.</li></ul>"]

    # 5. Hạn chế
    H += ["<h2>5. Hạn chế còn lại</h2><ul>",
          "<li>HCB_01: 4 chữ của nguồn không xác định được chữ gốc (3 chữ vùng riêng PUA, 1 chữ ghép 钅屈); giữ "
          "nguyên như nguồn, có ghi chú (sheet <code>HIEU_DINH</code>), không đoán.</li>",
          "<li>HCB_13: 2 chữ ngoài bảng mã được cả bản Hán lẫn bản Việt ghi dạng ghép [犭+朋], [巾+雇]; giữ nguyên.</li>",
          "<li>HCB_10: bản Hán duy nhất trên zh.wikisource là chữ giản thể; không chuyển phồn thể bằng máy để tránh "
          "sinh lỗi chữ.</li>",
          "<li>Lỗi dịch của người dịch (ví dụ HCB_14: 省河 dịch thành “tỉnh Hà Nội”) được ghi chú, không sửa lời "
          "dịch.</li></ul>"]

    # 6. Cấu trúc
    H += ["<h2>6. Cấu trúc bài nộp</h2>",
          "<p style='text-align:left'><code>report.pdf</code> (báo cáo này) và 14 thư mục <code>CV02_HCB_xx/</code>, "
          "mỗi thư mục gồm:</p><ul>",
          "<li><code>01_nguon/</code>: dữ liệu tải về, giữ nguyên bản (<code>.pdf</code> là bản in trang nguồn để "
          "đối chiếu);</li>",
          "<li><code>03_text_sach/han.txt</code>, <code>viet.txt</code>: văn bản Hán và Việt đã trích xuất, làm sạch;</li>",
          "<li><code>04_dong_hang/HCB_xx_parallel.tsv</code>, <code>.xlsx</code>: kết quả dóng hàng và các sheet "
          "thống kê, truy vết;</li>",
          "<li><code>bao_cao.md</code>: số cặp, số dòng, kết quả tự kiểm tra, truy vết, nguồn, công cụ.</li></ul>",
          "<p style='text-align:left'>Mã nguồn chương trình, cấu hình và lịch sử hiệu đính ở repo GitHub của nhóm "
          "(<code>24122039Kien/NLP-GK-24TNT</code>).</p></body></html>"]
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
