# Báo cáo tự sinh – HCB_08

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động; người đã xem 1/48 cặp máy gắn cờ**

## 1. Số cặp

Tổng: **481** cặp.

| Thành viên | Số cặp |
|---|---|
| Huy | 481 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 24 | Huy | 481 |

Kiểu ghép: `1-1` 431, `1-2` 35, `2-1` 6, `1-3` 6, `2-3` 2, `4-2` 1

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Huy); quyển có trong nguồn và đã dóng: 24.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 66 dòng
- `03_text_sach/viet.txt`: 99 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**
- Luật làm sạch đã áp dụng: R03_bo_ref ×9, R06_bo_chu_han_trong_viet ×67, R07_bo_nam_duong_lich ×23, R10_chuan_hoa_khoang_trang_dau_cau ×2, R12_loai_tru ×3
- Loại trừ (không có bản dịch / không phải chính văn): 3 khối – Lời giải thích của dịch giả cho bài Tán, bản Hán không có (3)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 48 (`lech_moc` 47, `lech_do_dai` 1); người đã xem 1
- Sửa nguồn ở Bước 5: 0 chỗ; hiệu đính: 3 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 3 (tệp trung gian `work/HCB_08/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 3 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **481/481** vế Hán và **481/481** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Không có: `03_text_sach` chỉ qua các luật làm sạch tự động.

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Gộp với cặp ngay sau: **3**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #69 | 24 | Huy | gộp cặp | Gộp: câu mở thư «Xuân Khanh bình an chứ?» (春卿無恙) bị tách lên câu dẫn. |
| #244 | 24 | Huy | gộp cặp | Gộp: bản dịch rút gọn 4 câu Hán (季良名保… 詔免保官) thành 2 câu, ranh giới không trùng; bản Việt không dịch 京兆人, 時爲越騎司馬 và 詔免保官. |
| #472 | 24 | Huy | gộp cặp | Gộp: câu Việt «Sau khi Đậu Hiến bị giết, Lăng cũng bị liên lụy mà chịu tội» là bản dịch của 憲誅，坐抵罪 ở cặp trên. |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 24 | han | `HauHanThu_q24_han.txt` | wikitext | https://zh.wikisource.org/wiki/後漢書/卷24 |  |
| 24 | viet | `HauHanThu_q24_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Biên_dịch:Hậu_Hán_thư/Quyển_24 | 204355 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_08.yaml`, `config/phan_cong.tsv`.
