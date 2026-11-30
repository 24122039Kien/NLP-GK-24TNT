# Báo cáo tự sinh – HCB_14

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động; người đã xem 79/101 cặp máy gắn cờ**

## 1. Số cặp

Tổng: **912** cặp.

| Thành viên | Số cặp |
|---|---|
| Dang | 284 |
| Huy | 225 |
| Kien | 124 |
| Tai | 279 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 1327 | Huy | 26 |
| 1328 | Dang | 86 |
| 1331 | Dang | 14 |
| 1333 | Kien | 62 |
| 1335 | Tai | 23 |
| 1337 | Tai | 21 |
| 1339 | Kien | 23 |
| 1346 | Dang | 85 |
| 1357 | Kien | 30 |
| 1358 | Tai | 63 |
| 1359 | Dang | 3 |
| 1360 | Tai | 22 |
| 1361 | Huy | 66 |
| 1362 | Tai | 42 |
| 1363 | Huy | 70 |
| 1381 | Huy | 38 |
| 1384 | Dang | 12 |
| 1410 | Tai | 11 |
| 1419 | Huy | 6 |
| 1420 | Dang | 17 |
| 1421 | Tai | 86 |
| 1428 | Dang | 46 |
| 1429 | Huy | 19 |
| 1438 | Kien | 9 |
| 1445 | Tai | 11 |
| 1463 | Dang | 21 |

Kiểu ghép: `1-1` 339, `3-1` 152, `2-1` 127, `4-1` 72, `5-1` 58, `6-1` 56, `2-2` 35, `7-1` 23, `1-2` 15, `8-1` 13, `10-1` 12, `9-1` 9, `1-3` 1

- Phạm vi được giao (`config/phan_cong.tsv`): 26 quyển; đã dóng **26/26** (đủ).
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 81 dòng
- `03_text_sach/viet.txt`: 296 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**; cảnh báo: 12 cặp trùng lặp hoàn toàn; 17 câu Hán xuất hiện ở hơn một cặp (có thể là câu lặp thật, ví dụ 帝曰)
- Luật làm sạch đã áp dụng: R03_bo_ref ×9, R06_bo_chu_han_trong_viet ×417, R07_bo_nam_duong_lich ×14, R10_chuan_hoa_khoang_trang_dau_cau ×70, R12_loai_tru ×63, R14_sua_nguon ×2
- Loại trừ (không có bản dịch / không phải chính văn): 63 khối – Thơ ngự chế Q1358: nguyên văn chữ Hán, phiên âm, nhãn và Dịch thơ (đã giữ Dịch nghĩa) (27); Thơ ngự chế Q1421: nguyên văn chữ Hán, phiên âm và nhãn (giữ Dịch thơ) (18); Thơ ngự chế Q1428: nguyên văn chữ Hán, phiên âm và nhãn (giữ Dịch thơ) (18)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 3
- Cặp máy gắn cờ: 101 (`lech_moc` 58, `n-m` 35, `lech_do_dai` 11); người đã xem 79
- Sửa nguồn ở Bước 5: 2 chỗ; hiệu đính: 565 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_14/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 5 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **912/912** vế Hán và **912/912** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Mỗi dòng là một chỗ người sửa lỗi của bản số hóa (R14 sửa chữ) hoặc nối nhãn bị tách thành dòng riêng vào câu (R15 nối dòng), kèm chữ trước → sau và lý do. Mục sửa khai báo trong `config/works/HCB_14.yaml` của repo (`sua_nguon`, `noi_dong`), phải khớp đúng số lần khai báo; tệp trong `01_nguon` giữ nguyên bản tải về.

| # | Luật | Quyển | Bản | Trước | Sau | Lý do |
|---|---|---|---|---|---|---|
| 1 | R14 sửa chữ | 1358 | Việt | Lân, Mẫn Ngạc 元閔鶚 bao che thuộc | Lân, Mẫn Ngạc bao che thuộc | Bản Việt để sót chú thích chữ Hán 元閔鶚 (tên 閔鶚元, sai thứ tự) sau 'Mẫn Ngạc' → bỏ chữ Hán |
| 2 | R14 sửa chữ | 1359 | Việt | (Nguyễn Quang Bình) 阮光平 cùng bồi thần, | (Nguyễn Quang Bình) cùng bồi thần, | Bản Việt để sót chữ Hán 阮光平 sau '(Nguyễn Quang Bình)' → bỏ chữ Hán |

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Chia lại ranh giới (dời chữ giữa các cặp kề nhau, không đổi chữ): **542**
- Bỏ cặp thừa sau khi chia lại ranh giới (nội dung đã dời sang cặp kề): **22**
- Xác nhận đúng, có ghi chú: **1**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #1–#11 | 1327 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #15–#20 | 1327 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #23–#26 | 1327 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #27–#28 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #30–#34 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #40–#41 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #46–#48 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #56–#70 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #72–#81 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #84–#86 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #94–#95 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ); câu Việt 'Việc này xem ra có thể kết thúc.' không có trong đoạn Hán này (người dịch lặp từ đoạn trước) → gộp vào cặp trước. |
| sau #95 | 1328 | Dang | bỏ cặp thừa | nội dung đã dời vào cặp trước (chia lại ranh giới) |
| #100–#103 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #108–#112 | 1328 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #113–#118 | 1331 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #120–#123 | 1331 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #127–#128 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #133–#143 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #146–#149 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #151–#160 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #162–#165 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #169–#170 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #172–#186 | 1333 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #204–#205 | 1335 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #231–#232 | 1337 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #233 | 1339 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ); đưa vào cặp câu 'Lại dụ rằng:' mà máy để không ghép. |
| #240–#241 | 1339 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #243–#244 | 1339 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #248–#249 | 1339 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #251–#252 | 1339 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #256–#309 | 1346 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ); chiếu ân xá 22 điều: ghép số thứ tự '1.', '2.'… vào nội dung điều tương ứng. |
| sau #309 | 1346 | Dang | bỏ cặp thừa | nội dung đã dời vào cặp trước (chia lại ranh giới) |
| #312–#313 | 1346 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #316–#319 | 1346 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #321–#329 | 1346 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #332–#338 | 1346 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #341 | 1357 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ); đưa vào cặp câu 'Lại dụ rằng:' mà máy để không ghép. |
| #348–#351 | 1357 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #358–#359 | 1357 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #364–#368 | 1357 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #371–#372 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #378–#379 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #387–#388 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #393–#397 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #401–#402 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #406–#408 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #409 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). Chữ Hán 元閔鶚 bản Việt để sót đã bỏ ở Bước 5 (sheet SUA_NGUON). |
| #410 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #414–#415 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #430–#432 | 1358 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #448–#449 | 1360 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ); đưa vào cặp câu 「○庚申。」 mà máy để không ghép. |
| #456–#458 | 1360 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #471–#475 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #480–#481 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #489–#496 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #498–#507 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #511–#517 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #521–#522 | 1361 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #525–#541 | 1362 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #543–#545 | 1362 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #548–#553 | 1362 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #559–#566 | 1362 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #567–#568 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #570–#571 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #573–#574 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #576–#582 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #586–#592 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #595–#602 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #607–#610 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #618–#622 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #624–#629 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #631–#636 | 1363 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #639–#645 | 1381 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #647–#660 | 1381 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #664–#670 | 1381 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #672–#673 | 1381 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #675–#682 | 1384 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #684–#686 | 1384 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #688–#690 | 1410 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #691 | 1410 | Tai | xác nhận đúng | Bản dịch hiểu 省河 (sông của tỉnh, tức Châu Giang ở Quảng Châu) thành 'tỉnh Hà Nội' – lỗi của người dịch, giữ nguyên lời dịch |
| #694–#696 | 1410 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #698–#699 | 1419 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #704–#705 | 1420 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #707–#717 | 1420 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #728–#730 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #734–#735 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #737–#738 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #740–#741 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #754–#755 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #760–#761 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #765–#766 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #769–#781 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #789–#796 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #798–#799 | 1421 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #807–#808 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #810–#823 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #833–#834 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #836–#838 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #844–#847 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #849–#851 | 1428 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #860–#861 | 1429 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #868–#869 | 1429 | Huy | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #872–#875 | 1438 | Kien | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #881 | 1445 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). Ghi chú: 緦服族叔黎維治 = Lê Duy Trị, chú họ (hàng tang tiểu công) của Lê Duy Kỳ; bản dịch hiểu là 'Lê Duy Kỳ đang chịu tang thúc phụ' – lỗi của người dịch, giữ nguyên lời dịch. |
| #882–#891 | 1445 | Tai | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #892–#895 | 1463 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #897–#909 | 1463 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |
| #911–#912 | 1463 | Dang | chia lại ranh giới | Sillok dùng dấu 。 cả ở chỗ ngắt nhỏ, bản Việt ngắt câu khác nên máy trượt 1 vế; người đọc đối chiếu và dời ranh giới để mỗi vế Hán khớp đúng câu Việt (không đổi chữ). |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 1327 | han | `清實錄_高宗純皇帝實錄_卷1327_qsilok_007_1327_0010_0010_0120_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1327_0010_0010_0120_0020 |  |
| 1327 | viet | `ThanhThucLuc_q1327_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1327 | 204133 |
| 1328 | han | `清實錄_高宗純皇帝實錄_卷1328_qsilok_007_1328_0010_0010_0030_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1328_0010_0010_0030_0030 |  |
| 1328 | han | `清實錄_高宗純皇帝實錄_卷1328_qsilok_007_1328_0010_0010_0030_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1328_0010_0010_0030_0040 |  |
| 1328 | han | `清實錄_高宗純皇帝實錄_卷1328_qsilok_007_1328_0010_0010_0030_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1328_0010_0010_0030_0050 |  |
| 1328 | han | `清實錄_高宗純皇帝實錄_卷1328_qsilok_007_1328_0010_0010_0030_0060.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1328_0010_0010_0030_0060 |  |
| 1328 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1328.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1328 | 196352 |
| 1331 | han | `清實錄_高宗純皇帝實錄_卷1331_qsilok_007_1331_0010_0010_0010_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1331_0010_0010_0010_0010 |  |
| 1331 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1331.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1331 | 196222 |
| 1333 | han | `清實錄_高宗純皇帝實錄_卷1333_qsilok_007_1333_0010_0010_0060_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1333_0010_0010_0060_0030 |  |
| 1333 | han | `清實錄_高宗純皇帝實錄_卷1333_qsilok_007_1333_0010_0010_0060_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1333_0010_0010_0060_0040 |  |
| 1333 | han | `清實錄_高宗純皇帝實錄_卷1333_qsilok_007_1333_0010_0010_0060_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1333_0010_0010_0060_0050 |  |
| 1333 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1333.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1333 | 196240 |
| 1335 | han | `清實錄_高宗純皇帝實錄_卷1335_qsilok_007_1335_0010_0010_0090_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1335_0010_0010_0090_0020 |  |
| 1335 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1335.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1335 | 196241 |
| 1337 | han | `清實錄_高宗純皇帝實錄_卷1337_qsilok_007_1337_0010_0010_0050_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1337_0010_0010_0050_0030 |  |
| 1337 | han | `清實錄_高宗純皇帝實錄_卷1337_qsilok_007_1337_0010_0010_0110_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1337_0010_0010_0110_0030 |  |
| 1337 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1337.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1337 | 196242 |
| 1339 | han | `清實錄_高宗純皇帝實錄_卷1339_qsilok_007_1339_0010_0010_0080_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1339_0010_0010_0080_0040 |  |
| 1339 | han | `清實錄_高宗純皇帝實錄_卷1339_qsilok_007_1339_0010_0010_0080_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1339_0010_0010_0080_0050 |  |
| 1339 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1339.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1339 | 196246 |
| 1346 | han | `清實錄_高宗純皇帝實錄_卷1346_qsilok_007_1346_0010_0010_0010_0080.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1346_0010_0010_0010_0080 |  |
| 1346 | han | `清實錄_高宗純皇帝實錄_卷1346_qsilok_007_1346_0010_0010_0030_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1346_0010_0010_0030_0040 |  |
| 1346 | han | `清實錄_高宗純皇帝實錄_卷1346_qsilok_007_1346_0010_0010_0050_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1346_0010_0010_0050_0030 |  |
| 1346 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1346.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1346 | 196266 |
| 1357 | han | `清實錄_高宗純皇帝實錄_卷1357_qsilok_007_1357_0010_0010_0090_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1357_0010_0010_0090_0020 |  |
| 1357 | han | `清實錄_高宗純皇帝實錄_卷1357_qsilok_007_1357_0010_0010_0110_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1357_0010_0010_0110_0030 |  |
| 1357 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1357.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1357 | 196257 |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0020_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0020_0010 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0050_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0050_0020 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0060_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0060_0020 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0100_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0100_0040 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0110_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0110_0010 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0110_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0110_0020 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0110_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0110_0030 |  |
| 1358 | han | `清實錄_高宗純皇帝實錄_卷1358_qsilok_007_1358_0010_0010_0140_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1358_0010_0010_0140_0010 |  |
| 1358 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1358.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1358 | 196291 |
| 1359 | han | `清實錄_高宗純皇帝實錄_卷1359_qsilok_007_1359_0010_0010_0010_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1359_0010_0010_0010_0010 |  |
| 1359 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1359.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1359 | 196260 |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0010_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0010_0010 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0110_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0110_0030 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0120_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0120_0010 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0120_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0120_0020 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0120_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0120_0030 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0120_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0120_0050 |  |
| 1360 | han | `清實錄_高宗純皇帝實錄_卷1360_qsilok_007_1360_0010_0010_0130_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1360_0010_0010_0130_0040 |  |
| 1360 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1360.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1360 | 196262 |
| 1361 | han | `清實錄_高宗純皇帝實錄_卷1361_qsilok_007_1361_0010_0010_0040_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1361_0010_0010_0040_0020 |  |
| 1361 | han | `清實錄_高宗純皇帝實錄_卷1361_qsilok_007_1361_0010_0010_0050_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1361_0010_0010_0050_0010 |  |
| 1361 | han | `清實錄_高宗純皇帝實錄_卷1361_qsilok_007_1361_0010_0010_0070_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1361_0010_0010_0070_0040 |  |
| 1361 | han | `清實錄_高宗純皇帝實錄_卷1361_qsilok_007_1361_0010_0010_0100_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1361_0010_0010_0100_0020 |  |
| 1361 | han | `清實錄_高宗純皇帝實錄_卷1361_qsilok_007_1361_0010_0010_0120_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1361_0010_0010_0120_0010 |  |
| 1361 | viet | `ThanhThucLuc_q1361_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1361 | 196264 |
| 1362 | han | `清實錄_高宗純皇帝實錄_卷1362_qsilok_007_1362_0010_0010_0050_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1362_0010_0010_0050_0020 |  |
| 1362 | han | `清實錄_高宗純皇帝實錄_卷1362_qsilok_007_1362_0010_0010_0120_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1362_0010_0010_0120_0030 |  |
| 1362 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1362.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1362 | 196268 |
| 1363 | han | `清實錄_高宗純皇帝實錄_卷1363_qsilok_007_1363_0010_0010_0020_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1363_0010_0010_0020_0050 |  |
| 1363 | han | `清實錄_高宗純皇帝實錄_卷1363_qsilok_007_1363_0010_0010_0070_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1363_0010_0010_0070_0040 |  |
| 1363 | han | `清實錄_高宗純皇帝實錄_卷1363_qsilok_007_1363_0010_0010_0100_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1363_0010_0010_0100_0020 |  |
| 1363 | han | `清實錄_高宗純皇帝實錄_卷1363_qsilok_007_1363_0010_0010_0100_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1363_0010_0010_0100_0030 |  |
| 1363 | viet | `ThanhThucLuc_q1363_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1363 | 196270 |
| 1381 | han | `清實錄_高宗純皇帝實錄_卷1381_qsilok_007_1381_0010_0010_0060_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1381_0010_0010_0060_0020 |  |
| 1381 | han | `清實錄_高宗純皇帝實錄_卷1381_qsilok_007_1381_0010_0010_0060_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1381_0010_0010_0060_0030 |  |
| 1381 | han | `清實錄_高宗純皇帝實錄_卷1381_qsilok_007_1381_0010_0010_0080_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1381_0010_0010_0080_0010 |  |
| 1381 | viet | `ThanhThucLuc_q1381_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1381 | 196294 |
| 1384 | han | `清實錄_高宗純皇帝實錄_卷1384_qsilok_007_1384_0010_0010_0150_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1384_0010_0010_0150_0010 |  |
| 1384 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1384.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1384 | 196296 |
| 1410 | han | `清實錄_高宗純皇帝實錄_卷1410_qsilok_007_1410_0010_0010_0090_0070.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1410_0010_0010_0090_0070 |  |
| 1410 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1410.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1410 | 196288 |
| 1419 | han | `清實錄_高宗純皇帝實錄_卷1419_qsilok_007_1419_0010_0010_0090_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1419_0010_0010_0090_0010 |  |
| 1419 | viet | `ThanhThucLuc_q1419_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1419 | 196337 |
| 1420 | han | `清實錄_高宗純皇帝實錄_卷1420_qsilok_007_1420_0010_0010_0100_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1420_0010_0010_0100_0010 |  |
| 1420 | han | `清實錄_高宗純皇帝實錄_卷1420_qsilok_007_1420_0010_0010_0120_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1420_0010_0010_0120_0010 |  |
| 1420 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1420.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1420 | 196292 |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0040_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0040_0010 |  |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0070_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0070_0020 |  |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0070_0030.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0070_0030 |  |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0070_0040.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0070_0040 |  |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0070_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0070_0050 |  |
| 1421 | han | `清實錄_高宗純皇帝實錄_卷1421_qsilok_007_1421_0010_0010_0070_0060.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1421_0010_0010_0070_0060 |  |
| 1421 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1421.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1421 | 196286 |
| 1428 | han | `清實錄_高宗純皇帝實錄_卷1428_qsilok_007_1428_0010_0010_0040_0010.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1428_0010_0010_0040_0010 |  |
| 1428 | han | `清實錄_高宗純皇帝實錄_卷1428_qsilok_007_1428_0010_0010_0040_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1428_0010_0010_0040_0020 |  |
| 1428 | han | `清實錄_高宗純皇帝實錄_卷1428_qsilok_007_1428_0010_0010_0050_0020.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1428_0010_0010_0050_0020 |  |
| 1428 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1428.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1428 | 196298 |
| 1429 | han | `清實錄_高宗純皇帝實錄_卷1429_qsilok_007_1429_0010_0010_0140_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1429_0010_0010_0140_0050 |  |
| 1429 | viet | `ThanhThucLuc_q1429_viet.txt` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1429 | 196314 |
| 1438 | han | `清實錄_高宗純皇帝實錄_卷1438_qsilok_007_1438_0010_0010_0020_0070.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1438_0010_0010_0020_0070 |  |
| 1438 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1438.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1438 | 196316 |
| 1445 | han | `清實錄_高宗純皇帝實錄_卷1445_qsilok_007_1445_0010_0010_0130_0050.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1445_0010_0010_0130_0050 |  |
| 1445 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1445.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1445 | 196318 |
| 1463 | han | `清實錄_高宗純皇帝實錄_卷1463_qsilok_007_1463_0010_0010_0070_0070.html` | html | https://sillok.history.go.kr/mc/id/qsilok_007_1463_0010_0010_0070_0070 |  |
| 1463 | viet | `Biên_dịch_Thanh_thực_lục_Cao_Tông_Thuần_Hoàng_đế_thực_lục_Quyển_1463.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:Thanh_th%E1%BB%B1c_l%E1%BB%A5c/Cao_T%C3%B4ng_Thu%E1%BA%A7n_Ho%C3%A0ng_%C4%91%E1%BA%BF_th%E1%BB%B1c_l%E1%BB%A5c/Quy%E1%BB%83n_1463 | 196320 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_14.yaml`, `config/phan_cong.tsv`.
