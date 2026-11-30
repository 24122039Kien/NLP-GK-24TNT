# Báo cáo tự sinh – HCB_05

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động; người đã xem 1/6 cặp máy gắn cờ**

## 1. Số cặp

Tổng: **68** cặp.

| Thành viên | Số cặp |
|---|---|
| Kien | 68 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 1 | Kien | 68 |

Kiểu ghép: `1-1` 47, `1-2` 11, `1-3` 7, `2-5` 1, `2-2` 1, `3-3` 1

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Kien); quyển có trong nguồn và đã dóng: 1.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 72 dòng
- `03_text_sach/viet.txt`: 74 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**
- Luật làm sạch đã áp dụng: R05_bo_dan_nguon ×148, R06_bo_chu_han_trong_viet ×64, R10_chuan_hoa_khoang_trang_dau_cau ×40, R12_loai_tru ×33
- Loại trừ (không có bản dịch / không phải chính văn): 33 khối – Ghi chú khảo chứng 按 / trích dẫn của người biên tập (17); Bản dịch ghi chú khảo chứng 按 (dòng : hoặc khoản *) (16)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 6 (`lech_moc` 3, `lech_do_dai` 2, `n-m` 1); người đã xem 1
- Sửa nguồn ở Bước 5: 0 chỗ; hiệu đính: 2 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_05/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 2 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **68/68** vế Hán và **68/68** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Không có: `03_text_sach` chỉ qua các luật làm sạch tự động.

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Gộp với cặp ngay sau: **2**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #8 | 1 | Kien | gộp cặp | Phần dịch câu 俗好鼓琴牧豎於野澤… ('Phong tục thích đánh trống, đánh đàn…') nằm trong vế Việt của cặp này; vế Việt của cặp sau chỉ là chú thích của dịch giả «(Ca Khúc nói về: sức mạnh của trâu, dụng cụ cày nhẹ nặng)» → gộp hai cặp |
| #58 | 1 | Kien | gộp cặp | Câu 枕赤色堪作船作牀 ở cuối đoạn Hán này được bản Việt dịch ở đầu đoạn sau ('Gối đá đỏ có màu đỏ…'); nguồn Hán không có dấu câu nên không tách được → gộp hai cặp |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 1 | han | `交州記_(嶺南遺書本).wikitext` | wikitext | https://zh.wikisource.org/wiki/%E4%BA%A4%E5%B7%9E%E8%A8%98_%28%E5%B6%BA%E5%8D%97%E9%81%BA%E6%9B%B8%E6%9C%AC%29 | 2455400 |
| 1 | viet | `Biên_dịch_Giao_Châu_ký.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Giao_Ch%C3%A2u_k%C3%BD | 195196 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_05.yaml`, `config/phan_cong.tsv`.
