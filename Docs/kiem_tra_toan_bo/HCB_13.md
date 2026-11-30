# HCB_13 – 宋史 卷488 / Tống sử quyển 488, Giao Chỉ truyện (Kiên)

**Trạng thái:** XONG (đợt 1, 2026-11-26). Đã đọc hết; sau khi sửa còn **338 cặp**, tất cả đúng.

| Bước | Kết quả |
|---|---|
| 1. Tài liệu | Đủ `01_nguon`, `03_text_sach`, `04_dong_hang` (.tsv, .xlsx), `bao_cao.md`; có trong `phan_cong.tsv` (`*`, Kien) |
| 2. Nguồn | Hán: zh.wikisource 宋史/卷488. Việt: vi.wikisource Biên dịch:Tống sử/Quyển 488. 4/4 tệp khớp SHA-256; bản Việt dịch trọn mục 交阯 |
| 3. Bản text | Hán 25 dòng, Việt 105 dòng; không sót markup |
| 4. Dóng hàng | Có 1 chỗ lệch, đã sửa. Độ phủ 100% / 100% |

**Loại trừ:** 7 khối Hán, gồm mục 大理 (bản Việt không dịch) và 校勘記 (ghi chú hiệu khám). Đúng theo nguyên tắc chỉ dóng phần song ngữ.

## Lỗi và cách sửa

| Cặp | Lỗi | Sửa |
|---|---|---|
| 22–24 | Chiếu phong Đinh Bộ Lĩnh: lời chiếu bắt đầu ngay trong câu Hán 降制曰「率土來王…」, nhưng bản Việt tách "hạ chiếu rằng:" thành dòng riêng, làm vế Việt trượt đi một cặp; 眷拱極之外臣，舉顯親之茂典 chỉ được dịch lướt | `gop` 22–24, có ghi chú (`hieu_dinh/HCB_13__Kien.tsv`) |

Nhờ Bước 6 không tách câu sau ':' nữa, máy tự sửa đúng 2 chỗ trước đây sai: "Hoàng thượng nói:" ↔ 上曰 (cặp 143) và "Hàn Kỳ nói:" ↔ 韓琦曰 (cặp 254).

## Ghi chú khi đọc

- Cặp 337: vế Việt có sẵn chữ Hán 安南國王父 trong bản dịch nguồn (kiểm định báo "có chữ Hán ở vế Việt"). Không phải lỗi dóng hàng.
- Cặp 196: bản dịch tự thêm "Năm thứ 4" ở đầu câu. Vẫn đúng cặp.
- Các cờ `lech_moc` là báo động giả, do bản dịch ghi tên đầy đủ hoặc dịch nghĩa tên riêng.

## Cập nhật 30/11 (report8)

- Cặp 337: bỏ chữ Hán 安南國王父 bản Việt để sót bằng R14 `sua_nguon` (có truy vết), như 元閔鶚/阮光平 ở HCB_14.
- Cặp 153, 234: dạng ghép [犭+朋], [巾+雇] có sẵn ở **cả** nguồn Hán lẫn bản Việt (cách zh.wikisource ghi chữ ngoài bảng mã) → giữ nguyên, ghi ở hạn chế của `Nop_bai/report.pdf`.
