# Báo cáo tự sinh – HCB_13

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động**

## 1. Số cặp

Tổng: **338** cặp.

| Thành viên | Số cặp |
|---|---|
| Kien | 338 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 488 | Kien | 338 |

Kiểu ghép: `1-1` 318, `1-2` 18, `3-3` 1, `2-1` 1

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Kien); quyển có trong nguồn và đã dóng: 488.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 25 dòng
- `03_text_sach/viet.txt`: 105 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**; cảnh báo: 2 cặp có chữ Hán ở vế Việt
- Luật làm sạch đã áp dụng: R03_bo_ref ×44, R06_bo_chu_han_trong_viet ×222, R07_bo_nam_duong_lich ×71, R10_chuan_hoa_khoang_trang_dau_cau ×32, R12_loai_tru ×7, R14_sua_nguon ×1
- Loại trừ (không có bản dịch / không phải chính văn): 7 khối – Bản Việt không dịch mục 大理 (7)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 36 (`lech_moc` 36); người đã xem 0
- Sửa nguồn ở Bước 5: 1 chỗ; hiệu đính: 2 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 8 (tệp trung gian `work/HCB_13/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 1 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **338/338** vế Hán và **338/338** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Mỗi dòng là một chỗ người sửa lỗi của bản số hóa (R14 sửa chữ) hoặc nối nhãn bị tách thành dòng riêng vào câu (R15 nối dòng), kèm chữ trước → sau và lý do. Mục sửa khai báo trong `config/works/HCB_13.yaml` của repo (`sua_nguon`, `noi_dong`), phải khớp đúng số lần khai báo; tệp trong `01_nguon` giữ nguyên bản tải về.

| # | Luật | Quyển | Bản | Trước | Sau | Lý do |
|---|---|---|---|---|---|---|
| 1 | R14 sửa chữ | 488 | Việt | vương phụ (cha) 安南國王父 là Nhật Cảnh | vương phụ (cha) là Nhật Cảnh | Bản Việt để sót chú thích chữ Hán 安南國王父 sau 'An Nam quốc vương phụ (cha)' → bỏ chữ Hán |

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Gộp với cặp ngay sau: **2**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #22 | 488 | Kien | gộp cặp | Lời chiếu bắt đầu ngay trong câu Hán 降制曰「率土來王…」 nhưng bản Việt tách 'hạ chiếu rằng:' thành dòng riêng, nên gộp. Phần dịch lược: 眷拱極之外臣，舉顯親之茂典 (đoái thương bề tôi ngoài cõi, cử hành điển lễ vinh hiển người thân) chỉ còn ý 'ban phong tước trọng'. |
| #22 | 488 | Kien | gộp cặp | Hai vế đối ngẫu, bản Việt dịch đảo thứ tự ('cả họ phụng sự quốc gia' = 舉宗奉國 nằm ở cặp sau) → gộp để không ghép chéo |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 488 | han | `宋史_卷488.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E5%AE%8B%E5%8F%B2/%E5%8D%B7488 | 2033276 |
| 488 | viet | `Biên_dịch_Tống_sử_Quyển_488.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:T%E1%BB%91ng_s%E1%BB%AD/Quy%E1%BB%83n_488 | 197127 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_13.yaml`, `config/phan_cong.tsv`.
