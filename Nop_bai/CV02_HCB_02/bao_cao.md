# Báo cáo tự sinh – HCB_02

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động**

## 1. Số cặp

Tổng: **49** cặp.

| Thành viên | Số cặp |
|---|---|
| Tai | 49 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 1 | Tai | 49 |

Kiểu ghép: `1-1` 49

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Tai); quyển có trong nguồn và đã dóng: 1.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 1 dòng
- `03_text_sach/viet.txt`: 17 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**
- Luật làm sạch đã áp dụng: R03_bo_ref ×1, R12_loai_tru ×56, R13_cham_cau_thu_cong ×1
- Loại trừ (không có bản dịch / không phải chính văn): 56 khối – Bảng nguyên văn chữ Hán + phiên âm, không phải bản dịch (9); Phụ ghi trích Minh thực lục – bản Hán không có (47)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 10 (`lech_moc` 10); người đã xem 0
- Sửa nguồn ở Bước 5: 0 chỗ; hiệu đính: 0 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_02/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 0 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **49/49** vế Hán và **49/49** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Không có: `03_text_sach` chỉ qua các luật làm sạch tự động.

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

Không có quyết định hiệu đính: TSV là kết quả dóng tự động.

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 1 | han | `平安南詔.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E5%B9%B3%E5%AE%89%E5%8D%97%E8%A9%94 | 1808602 |
| 1 | viet | `Biên_dịch_Bình_An_Nam_chiếu.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:B%C3%ACnh_An_Nam_chi%E1%BA%BFu | 195870 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_02.yaml`, `config/phan_cong.tsv`.
