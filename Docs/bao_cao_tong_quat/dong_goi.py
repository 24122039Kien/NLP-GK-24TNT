"""Đóng gói bài nộp GK thành CV02_<MSSV nhóm trưởng>_<MSSV các thành viên>.zip (thông báo nộp bài 30/11).

    python Docs/bao_cao_tong_quat/dong_goi.py          (chạy tại Lab/GK, sau tao_report.py)

Tên tệp: Mãđềtài_MSV1_MSV2_MSV3_MSV4.zip, MSV1 là nhóm trưởng, các mã sau theo thứ tự trong danh sách đăng ký.
Trong zip có một thư mục cùng tên, chứa đúng nội dung của Nop_bai/ (report.pdf + 14 thư mục CV02_HCB_xx).
Tệp zip ghi ở Lab/GK (không commit). Sau khi ghi, đọc lại từng tệp trong zip và so SHA-256 với Nop_bai/.
"""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOP = ROOT / "Nop_bai"
MA_DE_TAI = "CV02"
# theo bảng đăng ký nhóm (Form_Responses_2): nhóm trưởng Huy, rồi Tài, Kiên, Đăng
MSSV = ["24122035", "24122051", "24122039", "24122030"]


def main() -> None:
    name = "_".join([MA_DE_TAI, *MSSV])
    out = ROOT / f"{name}.zip"
    files = sorted(p for p in NOP.rglob("*") if p.is_file())
    assert (NOP / "report.pdf") in files, "thiếu Nop_bai/report.pdf – chạy tao_report.py trước"
    assert len(list(NOP.glob("CV02_HCB_*"))) == 14, "Nop_bai/ phải có đủ 14 thư mục CV02_HCB_xx"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in files:
            z.write(p, f"{name}/{p.relative_to(NOP).as_posix()}")
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(files)
        for p in files:
            a = z.read(f"{name}/{p.relative_to(NOP).as_posix()}")
            assert hashlib.sha256(a).digest() == hashlib.sha256(p.read_bytes()).digest(), p
        dai = max(len(n) for n in z.namelist())
    print(f"{out.name}: {out.stat().st_size / 1e6:.1f} MB, {len(files)} tệp, khớp từng byte với Nop_bai/; "
          f"đường dẫn dài nhất trong zip {dai} ký tự")


if __name__ == "__main__":
    main()
