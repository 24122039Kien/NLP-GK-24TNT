# Báo cáo tự sinh – HCB_06

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động**

## 1. Số cặp

Tổng: **454** cặp.

| Thành viên | Số cặp |
|---|---|
| Huy | 454 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 28 | Huy | 454 |

Kiểu ghép: `1-1` 449, `1-2` 4, `2-1` 1

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Huy); quyển có trong nguồn và đã dóng: 28.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 164 dòng
- `03_text_sach/viet.txt`: 164 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**; cảnh báo: 5 cặp trùng lặp hoàn toàn; 5 câu Hán xuất hiện ở hơn một cặp (có thể là câu lặp thật, ví dụ 帝曰)
- Luật làm sạch đã áp dụng: R03_bo_ref ×1, R06_bo_chu_han_trong_viet ×2151, R07_bo_nam_duong_lich ×5, R12_loai_tru ×67
- Loại trừ (không có bản dịch / không phải chính văn): 67 khối – Dòng lặp dở dang trong nguồn zh.wikisource (dòng 244, lặp đầu dòng 廣陽國 ở trên), không có bản dịch (1); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Tần, chưa dịch nội dung (10); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Ngụy, chưa dịch nội dung (5); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Chu, chưa dịch nội dung (5); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Hàn, chưa dịch nội dung (6); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Triệu, chưa dịch nội dung (8); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Yên, chưa dịch nội dung (7); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Tề, chưa dịch nội dung (7); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Lỗ, chưa dịch nội dung (5); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Tống, chưa dịch nội dung (6); Bản Việt (vi.wikisource) chỉ có tiêu đề Đất Vệ, chưa dịch nội dung (4); Bản Việt không có phần khảo bản (2); Bản Việt không có phần giáo khám (1)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 19 (`lech_moc` 19); người đã xem 0
- Sửa nguồn ở Bước 5: 0 chỗ; hiệu đính: 0 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_06/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 100 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **454/454** vế Hán và **454/454** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Không có: `03_text_sach` chỉ qua các luật làm sạch tự động.

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

Không có quyết định hiệu đính: TSV là kết quả dóng tự động.

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 28 | han | `HanThu_q028_han.txt` | wikitext | https://zh.wikisource.org/wiki/漢書/卷028 | 2605705 |
| 28 | viet | `HanThu_q028_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Biên_dịch:Hán_thư/Quyển_028 | 204272 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_06.yaml`, `config/phan_cong.tsv`.
