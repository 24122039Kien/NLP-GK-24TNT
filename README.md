# NLP-GK-24TNT – Dóng hàng Hán–Việt (CV02)

Đồ án giữa kỳ môn Nhập môn NLP, nhóm 4 người (Kiên, Huy, Tài, Đăng).

- `Nop_bai/` – **bản nộp**: `report.pdf` (báo cáo ngắn, 6 mục theo thông báo nộp bài GK) và 14 thư mục `CV02_HCB_xx/` nằm chung một chỗ, nộp nguyên thư mục này. Mỗi thư mục có `01_nguon`, `03_text_sach`, `04_dong_hang` và `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số, không phải ảnh/PDF scan (nhận xét của giảng viên 18/11); text thô trung gian nằm ở `work/<MA>/02_ocr_tho`, không nộp
- `hvalign/` – chương trình dóng hàng chung (Bước 4 → 7). Từ 0.4.0: mọi sửa chữ làm ở Bước 5 (R14/R15, có truy vết), kiểm định bảo đảm mỗi vế TSV lấy nguyên từ `03_text_sach`; `.xlsx` có sheet `SUA_NGUON`, `HIEU_DINH`, `KHONG_DONG`
- `config/` – phân công và cấu hình từng tác phẩm
- `hieu_dinh/` – quyết định hiệu đính và kết quả chấm mẫu do app ghi (cần commit)
- `Docs/` – Guideline, kế hoạch, hướng dẫn, phân việc, báo cáo; `Docs/bao_cao_tong_quat/tao_report.py` dựng `Nop_bai/report.pdf`, `dong_goi.py` đóng gói tệp zip nộp bài

## Bắt đầu

```
pip install -r requirements.txt
python -m pytest -q
python -m hvalign app        # giao diện web: Làm tự động → Nhìn qua → Tải về (.zip); Windows: nhấp đúp Mo_hvalign.bat
```

Dòng lệnh vẫn dùng được: `python -m hvalign run`, `python -m hvalign status`.

Đọc tiếp: [Docs/huong_dan_hvalign.md](Docs/huong_dan_hvalign.md) (cách dùng) và
[Docs/phan_viec_hvalign.md](Docs/phan_viec_hvalign.md) (việc của từng người).
