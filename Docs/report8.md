# Báo cáo phiên 8 – Sửa theo nhận xét của giảng viên sau khi xem toàn bài (30/11/2026)

**Dành cho:** cả nhóm CV02. **Phiên bản chương trình:** hvalign 0.4.0.

## A. Nhận xét của giảng viên và cách hiểu

Giảng viên thấy "kết quả tốt và có báo cáo chi tiết từng cuốn", nhưng có ba điểm cần kiểm tra lại:

| # | Nhận xét | Nguyên nhân thực tế |
|---|---|---|
| 1 | HCB_12: `03_text_sach/viet.txt` thiếu chữ so với cặp đầu tiên | Dòng "Nam Việt Vương (南越王)" bị luật R08 bỏ vì giống tiêu đề; hiệu đính thêm lại chữ đó **chỉ ở TSV**. Tương tự 太史公曰, 索隱述贊 bên Hán. |
| 2 | HCB_01: "Hiệu đính: sửa chữ 74" – dữ liệu không OCR thì cần giải thích; không thấy ghi chú cụ thể; không nên tự sửa nguồn đầu vào, nhất là không truy vết | 74 quyết định `sua` gộp hai loại khác hẳn nhau: khoảng 40 chỉ **chia lại ranh giới** (không đổi chữ) và khoảng 30 **sửa lỗi của bản số hóa** (chữ PUA, chữ tách bộ, rác chuyển phồn–giản…). Lý do chỉ nằm trong `hieu_dinh/` và `Docs/` của repo, **không có trong bài nộp**. |
| 3 | Bổ sung báo cáo tổng quát ngắn gọn (pipeline, tổng số cặp…) | Chưa có. |

Người dùng chọn hướng **(a)**: được sửa lỗi của bản số hóa, nhưng chỉ ở Bước 5 và có truy vết đầy đủ trong bài nộp; `01_nguon` giữ nguyên.

## B. Thay đổi chương trình (hvalign 0.4.0)

- **R14 `sua_nguon`** (`clean.py`): người khai báo trong `config/works/<MA>.yaml` chuỗi `tim` → `thay`, quyển, bản, lý do. Phải khớp đúng số lần khai báo (`so_lan`, mặc định 1); lệch thì Bước 5 báo ⚠ và kiểm định báo LỖI. Mỗi lần áp dụng ghi `work/<MA>/sua_nguon.tsv` (trước → sau có ngữ cảnh, chữ PUA hiện thành `[U+XXXX]`).
- **R15 `noi_dong`**: dòng tiêu đề/đề mục thực ra là đầu câu ở bản kia → nối vào đầu đoạn nội dung kế tiếp (đề mục vẫn giữ để chia mục khi dóng), có truy vết.
- **`truy_vet.py`** và kiểm định: mỗi vế Hán/Việt của TSV phải là **đoạn liên tục của `03_text_sach`, đúng thứ tự** (bỏ qua khoảng trắng); phần text sạch không vào TSV phải giải thích được (câu máy không ghép được, hoặc cặp người bỏ có lý do). Sai thì kiểm định báo LỖI.
- **Bài nộp có truy vết:** `.xlsx` thêm sheet `SUA_NGUON`, `HIEU_DINH` (loại, chữ máy dóng → chữ sau hiệu đính, lý do), `KHONG_DONG`; `TRUY_VET` thêm cột "Lý do hiệu đính"; `THONG_KE` tách nhãn (chia lại ranh giới / bỏ cặp thừa / gộp / bỏ cặp / xác nhận đúng; sửa nguồn ở Bước 5; số vế lấy nguyên từ text sạch). `bao_cao.md` có mục **4. Truy vết** (bảng sửa nguồn đầy đủ, bảng hiệu đính theo khúc cặp), mục Nguồn → 5, Công cụ → 6; bỏ các đường dẫn tới tệp không nộp.
- Ghi chú nội dung (cột Ghi chú) chỉ lấy ghi chú người viết khi xác nhận/gộp; lý do chia lại ranh giới nằm ở cột "Lý do hiệu đính".
- Cảnh báo R09/R06/PUA của một khối được bỏ khi R14 đã sửa đúng chữ đó; `bao_cao.md` ghi LF trên mọi máy.
- App: nút "✎ Sửa chữ" đổi thành "✎ Sửa ranh giới", kèm nhắc không đổi chữ.
- Kiểm thử: 27/27 (thêm `test_r14_r15_sua_nguon_co_truy_vet`, `test_truy_vet_doi_chieu_va_khoang_ho`).
- Công cụ mới: `cong_cu/rut_thua.py` (rút quyết định `sua` đã thừa), `cong_cu/ghi_ly_do.py` (điền lý do từ dòng `# ly_do:` của tệp khúc); `chia_lai.py` và `mkkhuc.py` ghi lý do vào quyết định.

## C. Chuyển mọi sửa chữ lên Bước 5

| Tác phẩm | Sửa nguồn ở Bước 5 | Quyết định hiệu đính rút lại | Ghi chú |
|---|---|---|---|
| HCB_01 | 32 R14 (23 chữ Hán: PUA, tách bộ, 乙太/位元, dấu/chữ lặp; 6 lời dịch chú nhỏ bên Việt; 3 ký tự rác 卷005) + `loai_tru` đoạn lặp q5 (2 khối) | 36 (`xoa`, có lý do) | Cặp #631 cũ (2-2) nay máy tự tách đúng thành 2 cặp 1-1 → 8.093 cặp (+1, Kiên) |
| HCB_11 | 8 R14: khôi phục 6 mã lỗi chữ của nguồn ([BD77]錢 → 倓錢, [B258]楚 → 箠楚, [E8E6]桹 → 桄桹, [CF3D]楡 → 楪楡, <曷毛> → 毼, <名頁> → 頟; đối chiếu văn bản chuẩn và lời dịch) và 2 mã bản Việt chép theo | – | Hết cảnh báo chữ Latin ở vế Hán |
| HCB_12 | 3 R15 (Nam Việt Vương, 太史公曰：, 索隱述贊：) | 3 | TSV giống hệt bản cũ; `03_text_sach` nay chứa đủ chữ |
| HCB_13 | 1 R14 (bỏ chữ Hán 安南國王父 bản Việt để sót) | – | Còn [犭+朋], [巾+雇]: dạng ghép có sẵn ở cả hai bản, giữ nguyên |
| HCB_14 | 2 R14 (元閔鶚, 阮光平 bản Việt để sót) | 1; 1 `sua` chỉ để ghi chú (省河) đổi thành `dung` | 540 quyết định chia lại ranh giới nhận lý do từ tệp khúc |

Lý do cho mọi quyết định còn hiệu lực: tệp khúc HCB_01 (17) và HCB_14 (34) có dòng `# ly_do:`; 8 quyết định `gop` (HCB_05, 11, 13) được viết lý do cụ thể sau khi đọc lại cặp. Không còn quyết định nào thiếu lý do.

## D. Báo cáo tổng quát `Nop_bai/report.pdf`

Dựng bằng `python Docs/bao_cao_tong_quat/tao_report.py` (số liệu đọc từ `Nop_bai/`, manifest, `phan_cong.tsv`; in PDF bằng Edge headless). Đầu báo cáo ghi họ tên và MSSV các thành viên, xếp theo MSSV tăng dần (biến `THANH_VIEN`). Ba trang: kết quả (theo người, theo tác phẩm), tóm tắt pipeline, sửa nguồn và hiệu đính (trả lời nhận xét 2), kiểm tra chất lượng, hạn chế, cấu trúc bài nộp.

## D2. Theo thông báo nộp bài GK (30/11)

- **`report.pdf` viết lại theo 6 mục bắt buộc** (4 trang, < 5): 1. Giới thiệu (mục tiêu, bài toán, phạm vi, kết quả mong đợi); 2. Dữ liệu và công cụ (157 tệp văn bản số + 80 PDF bản in, nguồn, hvalign/PyYAML/pytest, thuật toán Gale–Church + mốc, không dùng mô hình học máy); 3. Quy trình; 4. Kết quả (số cặp theo người và tác phẩm, số dòng, kiểu ghép, sản phẩm, 5 ví dụ trích từ TSV); 5. Đánh giá và thảo luận (cách đánh giá, tỷ lệ cặp máy dóng phải sửa, bảng vấn đề – nguyên nhân – cách xử lý); 6. Kết luận, hạn chế, hướng phát triển. Họ tên và MSSV xếp theo MSSV tăng dần, ghi rõ Huy là nhóm trưởng.
- **Tỷ lệ lỗi của máy** (cặp máy dóng phải sửa khi đọc toàn bộ / cặp máy dóng): 634/11.818 = 5,4%; trừ HCB_14 là 0,7%; HCB_14 là 60,3% (máy trượt ranh giới câu do Thực lục dùng 。 cả ở chỗ ngắt nhỏ).
- **Tệp nộp**: `CV02_24122035_24122051_24122039_24122030.zip` (theo bảng đăng ký nhóm: Huy – nhóm trưởng, Tài, Kiên, Đăng), dựng bằng `Docs/bao_cao_tong_quat/dong_goi.py`: 308 tệp, 30 MB, khớp từng byte với `Nop_bai/`; giải nén bằng Windows (Expand-Archive) đúng tên tiếng Việt và chữ Hán; đường dẫn dài nhất trong zip 144 ký tự.

## E. Kiểm chứng

- 14/14 kiểm định ĐẠT; truy vết **11.778/11.778** vế Hán và Việt lấy nguyên từ `03_text_sach`, 0 đoạn text sạch bị bỏ ngoài TSV (kiểm thêm bằng script độc lập `GK_tam/trace_check.py`, `gap_check.py`).
- Kiểm toán từng tệp `Nop_bai/` (`GK_tam/audit_nop.py`): cấu trúc, UTF-8/LF/không BOM, không sót markup, `.xlsx` khớp TSV, `bao_cao.md` khớp số liệu, nguồn khớp SHA-256 manifest, mọi quyết định và mọi chỗ sửa nguồn có lý do → **0 vấn đề**.
- Hai bản sao sạch (clone + thay đổi chưa commit), chạy độc lập: 70/70 tệp nộp giống repo từng byte và giống nhau. Dấu vân tay TSV: `2ad6dd112d611998`.
- TSV so với bản đã nộp: chỉ HCB_01 (cặp #631 tách đôi), HCB_11 (6 chữ khôi phục), HCB_13 (bỏ 安南國王父) đổi; 11 tác phẩm còn lại giống hệt.

**Số cặp:** Kiên 3.464, Huy 3.502, Đăng 2.663, Tài 2.149 – tổng 11.778.
