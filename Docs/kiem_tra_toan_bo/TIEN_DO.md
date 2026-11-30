# Tiến độ kiểm tra toàn bộ

Cập nhật lần cuối: 2026-11-30. Kế hoạch và quy trình: `CLAUDE.md`, mục 5.

## Trạng thái các đợt

| Đợt | Tác phẩm | Trạng thái |
|---|---|---|
| 1 | HCB_04, 05, 07, 11, 13 | **XONG** 26/11 (report7 mục D), đã push bcaf883 |
| 2 | HCB_03, 06, 08, 09 | **XONG** 26/11 (report7 mục E), đã push 587a97a |
| 3 | HCB_02, 10, 12 | **XONG** 26/11 (report7 mục F), đã push 32db2ae |
| 4 | HCB_14 | **XONG** 26/11 (report7 mục G), đã push 3142d80 |
| 5 | HCB_01 quyển 1–10 | **XONG** 27/11 (report7 mục H), đã push 5123b3e |
| 6 | HCB_01 quyển 11–20 | **XONG** 27/11 (report7 mục I), đã push b93862b |

## Đang làm

Không có việc dở. **Sửa theo nhận xét của giảng viên 30/11 đã XONG** (report8), đã commit và push 52e1e2f. **Theo thông báo nộp bài GK (30/11)**: `report.pdf` viết lại theo 6 mục, đóng gói `CV02_24122035_24122051_24122039_24122030.zip` (report8 mục D2); hạn nộp 23h59 30/11, nhóm trưởng nộp lên Drive.

Nhận xét: (1) HCB_12 `viet.txt` thiếu chữ so với cặp 1; (2) HCB_01 "sửa chữ 74" không rõ, không truy vết, không nên tự sửa nguồn; (3) cần báo cáo tổng quát `Nop_bai/report.pdf`. Người dùng chọn hướng (a): được sửa lỗi bản số hóa nhưng chỉ ở Bước 5 và có truy vết trong bài nộp. Chi tiết: report8; tác phẩm: mục "Cập nhật 30/11" trong HCB_01/11/12/13/14.md.

Nếu sau này sửa code hay cấu hình làm máy dóng lại:
1. Chạy `python -m hvalign run`.
2. Kiểm `khong_khop = 0`. Nếu lệch, xóa quyết định của quyển đó và áp lại tệp khúc ở `khuc/`.
3. Kiểm chứng trên bản sao sạch ở `GK_tam`, rồi bàn giao bằng `GK_tam/deliver_all.py`.

## Mốc sau khi sửa theo nhận xét 30/11 (report8)

- hvalign 0.4.0 (R14 `sua_nguon`, R15 `noi_dong`, kiểm tra truy vết, sheet SUA_NGUON/HIEU_DINH/KHONG_DONG), 14/14 kiểm định ĐẠT, kiểm thử 27/27, dấu vân tay TSV `2ad6dd112d611998`.
- Truy vết 11.778/11.778 vế lấy nguyên từ `03_text_sach`; 0 đoạn text sạch ngoài TSV; mọi quyết định có lý do; kiểm toán `GK_tam/audit_nop.py` 0 vấn đề; 2 bản sao sạch 70/70 tệp giống từng byte.
- Số cặp: Kiên 3.464, Huy 3.502, Đăng 2.663, Tài 2.149 (tổng 11.778). HCB_01: 8.093 cặp, 32 sửa nguồn, 45 quyết định.

## Mốc sau khi gom thư mục nộp vào `Nop_bai/` (27/11)

- 14 thư mục `CV02_HCB_xx/` chuyển vào `Nop_bai/` (report7 mục J). Nội dung tệp nộp không đổi, dấu vân tay TSV `afb9a88ede60aa8b`, kiểm thử 25/25.

## Mốc sau đợt 6

- hvalign 0.3.5 (không đổi code), 14/14 kiểm định ĐẠT, `khong_khop = 0`, dấu vân tay TSV `afb9a88ede60aa8b`, kiểm thử 24/24.
- Số cặp: Kiên 3.463, Huy 3.502, Đăng 2.663, Tài 2.149. HCB_01: 8.092 cặp; 81 quyết định hiệu đính.

## Mốc sau khi bỏ ô ngày trong `.xlsx` (27/11)

- hvalign 0.3.5 (bỏ ô "Ngày xuất", report7 mục H1), 14/14 kiểm định ĐẠT, dấu vân tay TSV `3881da12c970ac7b` (không đổi), kiểm thử 24/24. Số cặp không đổi.

## Mốc sau đợt 5

- hvalign 0.3.4 (không đổi code), 14/14 kiểm định ĐẠT, `khong_khop = 0`, dấu vân tay TSV `3881da12c970ac7b`, kiểm thử 24/24.
- Số cặp: Kiên 3.463, Huy 3.502, Đăng 2.663, Tài 2.149. HCB_01: 8.092 cặp; 40 quyết định hiệu đính.

## Mốc sau đợt 4

- hvalign 0.3.4, 14/14 kiểm định ĐẠT, dấu vân tay TSV `904a47c9d0bec7a3`, kiểm thử 24/24.
- Số cặp: Kiên 3.463, Huy 3.504, Đăng 2.663, Tài 2.149.

## Mốc sau đợt 3

- hvalign 0.3.3 (không đổi code), 14/14 kiểm định ĐẠT, dấu vân tay TSV `5abc170b74b6ee51`, kiểm thử 23/23.
- Số cặp: Kiên 3.463, Huy 3.498, Đăng 2.637, Tài 2.137.

## Mốc sau đợt 2

- hvalign 0.3.3, 14/14 kiểm định ĐẠT, dấu vân tay TSV `5983599663f5422a`, kiểm thử 23/23.
- Số cặp: Kiên 3.463, Huy 3.498, Đăng 2.637, Tài 2.115.

## Mốc sau đợt 1

- hvalign 0.3.2, 14/14 kiểm định ĐẠT, dấu vân tay TSV `5cc1173362968165`.
- Số cặp: Kiên 3.463, Huy 3.256, Đăng 2.637, Tài 2.115.

## Mốc trước khi kiểm tra

- hvalign 0.3.1, 14/14 tác phẩm kiểm định ĐẠT.
- Dấu vân tay TSV (14 tệp nối lại): `c42c5baf7219ce35`.
- Số cặp: Kiên 3.483, Huy 3.265, Đăng 2.640, Tài 2.114.
