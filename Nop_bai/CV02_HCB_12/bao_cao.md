# Báo cáo tự sinh – HCB_12

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động**

## 1. Số cặp

Tổng: **149** cặp.

| Thành viên | Số cặp |
|---|---|
| Tai | 149 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 113 | Tai | 149 |

Kiểu ghép: `1-1` 136, `1-2` 13

- Phạm vi được giao (`config/phan_cong.tsv`): 1 quyển; đã dóng **1/1** (đủ).
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 14 dòng
- `03_text_sach/viet.txt`: 59 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**
- Luật làm sạch đã áp dụng: R06_bo_chu_han_trong_viet ×84, R07_bo_nam_duong_lich ×3, R08_bo_dong_tieu_de ×1, R12_loai_tru ×67, R15_noi_dong ×3
- Loại trừ (không có bản dịch / không phải chính văn): 67 khối – Lời chú Tam gia chú – bản Hán không có (67)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 3 (`lech_moc` 3); người đã xem 0
- Sửa nguồn ở Bước 5: 3 chỗ; hiệu đính: 0 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_12/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 0 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **149/149** vế Hán và **149/149** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Mỗi dòng là một chỗ người sửa lỗi của bản số hóa (R14 sửa chữ) hoặc nối nhãn bị tách thành dòng riêng vào câu (R15 nối dòng), kèm chữ trước → sau và lý do. Mục sửa khai báo trong `config/works/HCB_12.yaml` của repo (`sua_nguon`, `noi_dong`), phải khớp đúng số lần khai báo; tệp trong `01_nguon` giữ nguyên bản tải về.

| # | Luật | Quyển | Bản | Trước | Sau | Lý do |
|---|---|---|---|---|---|---|
| 1 | R15 nối dòng | 113 | Hán | 太史公曰 ‖ 尉佗之王，本由任囂。遭漢 | 太史公曰：尉佗之王，本由任囂。遭漢 | Bản Hán để 太史公曰 thành đề mục; bản Việt viết liền 'Thái Sử Công nói:' trong câu → nối vào đoạn sau |
| 2 | R15 nối dòng | 113 | Hán | 索隱述贊 ‖ 中原鹿走，群雄莫制。漢事 | 索隱述贊：中原鹿走，群雄莫制。漢事 | Bản Hán để 索隱述贊 thành đề mục; bản Việt viết liền 'Sách Ẩn thuật tán:' trong câu → nối vào đoạn sau |
| 3 | R15 nối dòng | 113 | Việt | Nam Việt Vương ‖ Úy Đà là ngư | Nam Việt Vương Úy Đà là ngư | Bản Việt tách 'Nam Việt Vương' (南越王) thành dòng riêng; bản Hán viết liền 南越王尉佗者 → nối vào câu đầu |

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

Không có quyết định hiệu đính: TSV là kết quả dóng tự động.

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 113 | han | `史記_卷113.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98/%E5%8D%B7113 | 8735632 |
| 113 | viet | `Biên_dịch_Sử_ký_tam_gia_chú_Quyển_113.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:S%E1%BB%AD_k%C3%BD_tam_gia_ch%C3%BA/Quy%E1%BB%83n_113 | 204266 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_12.yaml`, `config/phan_cong.tsv`.
