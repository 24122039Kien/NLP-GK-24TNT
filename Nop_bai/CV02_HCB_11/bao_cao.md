# Báo cáo tự sinh – HCB_11

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động; người đã xem 27/86 cặp máy gắn cờ**

## 1. Số cặp

Tổng: **499** cặp.

| Thành viên | Số cặp |
|---|---|
| Kien | 499 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 86 | Kien | 499 |

Kiểu ghép: `1-1` 448, `2-1` 36, `1-2` 4, `5-2` 2, `3-1` 2, `6-3` 2, `5-1` 1, `6-2` 1, `10-4` 1, `6-1` 1, `3-2` 1

- Phạm vi được giao (`config/phan_cong.tsv`): **cả tác phẩm** (Kien); quyển có trong nguồn và đã dóng: 86.
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 59 dòng
- `03_text_sach/viet.txt`: 60 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**
- Luật làm sạch đã áp dụng: R06_bo_chu_han_trong_viet ×495, R07_bo_nam_duong_lich ×76, R10_chuan_hoa_khoang_trang_dau_cau ×1, R14_sua_nguon ×8
- Loại trừ (không có bản dịch / không phải chính văn): 0 khối
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 86 (`rut_gon` 66, `lech_moc` 29, `lech_do_dai` 8); người đã xem 27
- Sửa nguồn ở Bước 5: 8 chỗ; hiệu đính: 22 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 0 (tệp trung gian `work/HCB_11/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 27 cặp, ghi ở cột `Ghi chú` của sheet DONG_HANG
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **499/499** vế Hán và **499/499** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Mỗi dòng là một chỗ người sửa lỗi của bản số hóa (R14 sửa chữ) hoặc nối nhãn bị tách thành dòng riêng vào câu (R15 nối dòng), kèm chữ trước → sau và lý do. Mục sửa khai báo trong `config/works/HCB_11.yaml` của repo (`sua_nguon`, `noi_dong`), phải khớp đúng số lần khai báo; tệp trong `01_nguon` giữ nguyên bản tải về.

| # | Luật | Quyển | Bản | Trước | Sau | Lý do |
|---|---|---|---|---|---|---|
| 1 | R14 sửa chữ | 86 | Hán | 算，傷人者論，殺人者得以[BD77]錢贖死。盟曰：「秦犯夷，輸 | 算，傷人者論，殺人者得以倓錢贖死。盟曰：「秦犯夷，輸 | Mã lỗi chữ [BD77] của nguồn → 倓 (倓錢 – tiền chuộc tội của người Man; bản Việt: 'nộp tiền chuộc chết') |
| 2 | R14 sửa chữ | 86 | Hán | 長吏鄉亭，更賦至重，僕役[B258]楚，過於奴虜，亦有嫁妻賣子 | 長吏鄉亭，更賦至重，僕役箠楚，過於奴虜，亦有嫁妻賣子 | Mã lỗi chữ [B258] của nguồn → 箠 (箠楚 – đánh bằng roi gậy; bản Việt: 'đánh đập') |
| 3 | R14 sửa chữ | 86 | Hán | 桑，故其郡最貧。句町縣有[E8E6]桹木，可以爲面，百姓資之。 | 桑，故其郡最貧。句町縣有桄桹木，可以爲面，百姓資之。 | Mã lỗi chữ [E8E6] của nguồn → 桄 (桄桹 – cây quang lang; bản Việt: 'cây Quang Lang'; mã E8E6 theo GBK cũng là 桄) |
| 4 | R14 sửa chữ | 86 | Hán | 之。喬乃遣從事楊竦將兵至[CF3D]楡擊之，賊盛未敢進，先以詔 | 之。喬乃遣從事楊竦將兵至楪楡擊之，賊盛未敢進，先以詔 | Mã lỗi chữ [CF3D] của nguồn → 楪 (楪楡 – địa danh Diệp Du; bản Việt: 'Diệp Du') |
| 5 | R14 sửa chữ | 86 | Hán | 。又有五角羊、麝香、輕毛<曷毛>雞、牲牲。其人能作旄氈、 | 。又有五角羊、麝香、輕毛毼雞、牲牲。其人能作旄氈、 | Chữ ghép <曷毛> của nguồn (曷 + 毛) → 毼 (輕毛毼雞 – gà lông nhẹ) |
| 6 | R14 sửa chữ | 86 | Hán | 復叛，遣執金吾馬適建、龍<名頁>侯韓增、大鴻臚田廣明，將 | 復叛，遣執金吾馬適建、龍頟侯韓增、大鴻臚田廣明，將 | Chữ ghép <名頁> của nguồn → 頟 (龍頟侯 Hàn Tăng; bản Việt: 'Long Ngạch hầu') |
| 7 | R14 sửa chữ | 86 | Việt | cây Quang Lang ([E8E6]) có thể làm bột, | cây Quang Lang có thể làm bột, | Bản Việt chép nguyên mã lỗi chữ [E8E6] của nguồn Hán vào ngoặc sau 'Quang Lang' → bỏ (chữ gốc 桄 đã khôi phục bên Hán) |
| 8 | R14 sửa chữ | 86 | Việt | binh đến Diệp Du ([CF3D]) đánh giặc, giặc | binh đến Diệp Du đánh giặc, giặc | Bản Việt chép nguyên mã lỗi chữ [CF3D] của nguồn Hán vào ngoặc sau 'Diệp Du' → bỏ (chữ gốc 楪 đã khôi phục bên Hán) |

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Xác nhận đúng, có ghi chú: **11**
- Gộp với cặp ngay sau: **11**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #60 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 皆散降 (đều tan rã, đầu hàng). |
| #67 | 86 | Kien | xác nhận đúng | Dịch rút gọn lời tâu của Ngư Hủ (虞詡). Phần bị lược: 難率以禮 (khó dẫn dắt bằng lễ); 是故羈縻而綬撫之，附則受而不逆，叛則棄而不追 (nên chỉ ràng buộc vỗ về, theo thì nhận, phản thì bỏ không đuổi); 先帝舊典，貢稅多少，所由來久矣 (lệ cống thuế của tiên đế có từ lâu); 計其所得，不償所費，必有後悔 (được chẳng bù mất, ắt sẽ hối hận). |
| #80 | 86 | Kien | gộp cặp | Dịch rút gọn. Phần bị lược: toàn bộ lời can của Hồ Sảng (「蠻夷見郡無儆備…而爲逋逃之人乎！」); lời đáp của Lý Túc (「掾促去！太守今急，何暇此計。」); chi tiết 爽抱馬固諫 (Hồ Sảng ôm ngựa cố can). Bản Việt chỉ còn kết quả: Sảng can, bị Túc giết; vua xử tội. |
| #81 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: chức cũ 右校令 (Hữu hiệu lệnh) của Độ Thượng; đối tượng 長沙賊 (giặc Trường Sa). |
| #93 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: lời sứ Việt Thường 「道路悠遠，山川阻深，音使不通，故重譯而朝。」 (đường xa, núi sông hiểm trở, tiếng nói không thông nên phải qua nhiều lần thông ngôn mà đến chầu). |
| #95 | 86 | Kien | gộp cặp | Dịch rút gọn. Lời Chu Công 「德不加焉，則君子不饗其質；政不施焉，則君子不臣其人。吾何以獲此賜也！」 (đức chưa thấm tới thì quân tử không nhận lễ, chính chưa thi hành tới thì không coi dân ấy là bề tôi; ta lấy gì mà nhận lễ này) chỉ được tóm thành một câu; lời sứ giả dịch rút gọn. |
| #96 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 稱先王之神致 (nói rằng đó là do thần linh của các tiên vương đưa tới). |
| #102 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 南北五百里 (Nam Bắc 500 dặm); 東西千里 chỉ dịch là "rộng nghìn dặm". |
| #103 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: chủ thể 渠帥 (thủ lĩnh) – bản Việt dịch chung là "Tục quý tai dài". |
| #104 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: quê quán 會稽 (Cối Kê) của Tôn Hạnh; việc 調廣幅布獻之 (bắt nộp vải khổ rộng để dâng lên), bản Việt chỉ nói chung là "điều dịch quá mức"; 遂攻郡 (bèn đánh quận). |
| #105 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 合率善人還 (tập hợp người lương thiện quay về); 討擊餘黨 (đánh dẹp dư đảng); 連年乃平 (mấy năm liền mới yên) được dịch là "năm sau thì bình định xong". |
| #106 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 遣使 (sai sứ); 上書言狀 (dâng thư trình bày sự việc); chức cụ thể 珠崖太守 (Thái thú Châu Nhai) chỉ dịch là "Thái thú". |
| #107 | 86 | Kien | xác nhận đúng | Dịch rút gọn. Phần bị lược: 威政大行，獻命歲至 (uy chính thi hành rộng khắp, năm nào cũng dâng cống); 故率數歲一反 (cứ vài năm lại phản một lần) chỉ dịch là "thường phản". |
| #148 | 86 | Kien | gộp cặp | Dịch rút gọn. Lý do thứ 2–4 của Lý Cố được tóm thành 'Hai là… Ba là… Bốn là…'; gộp vì câu kết 其不可二也 / 其不可三也 đứng ngay trước lý do sau. Phần bị lược: 卒被徵發 (bị điều đi gấp), 詔書迫促 (chiếu thư thúc giục), 南州水土温暑 (thủy thổ phương nam nóng ẩm). |
| #148 | 86 | Kien | gộp cặp | Bản Hán đặt 其不可N也 ở cuối mỗi ý, bản Việt (dịch rút gọn) đánh số ở đầu ý ('Ba là…', 'Bốn là…') nên ranh giới hai bản lệch nhau nửa câu → gộp các ý liền nhau thành một cặp |
| #149 | 86 | Kien | gộp cặp | Dịch rút gọn. Lý do thứ 5–7 của Lý Cố tóm thành 'Năm là… Sáu là… Bảy là…' và chuyện Doãn Tựu; gộp vì câu kết 其不可五/六/七也 đứng ngay trước lý do sau. Phần bị lược: 軍行三十里爲程 (mỗi ngày đi 30 dặm), 計人稟五昇 (mỗi người 5 thăng), 不計將吏驢馬之食 (chưa kể lương tướng lại, lừa ngựa); lời ngạn ngữ Ích Châu 「虜來尙可，尹來殺我」. |
| #149 | 86 | Kien | gộp cặp | Bản Hán đặt 其不可N也 ở cuối mỗi ý, bản Việt (dịch rút gọn) đánh số ở đầu ý ('Ba là…', 'Bốn là…') nên ranh giới hai bản lệch nhau nửa câu → gộp các ý liền nhau thành một cặp |
| #152 | 86 | Kien | gộp cặp | Dịch rút gọn. Phần bị lược: 轉輸金帛，以爲其資 (chuyển vàng lụa làm của cấp); 昔太宗就加魏尙爲雲中守，哀帝即拜龔舍爲太山太守。宜即拜良等，便道之官 (tiền lệ Ngụy Thượng, Cung Xá; nên bái ngay Chúc Lương… cho lên đường nhậm chức). |
| #215 | 86 | Kien | gộp cặp | Dịch rút gọn lời Trình Bao (程包). Phần bị lược: 立功先世 (lập công từ đời trước); 羌人畏忌，傳語種輩，勿復南行。至建和二年，羌復大入，實賴板楯連摧破之 (người Khương sợ, dặn nhau đừng xuống nam; năm Kiến Hòa thứ 2 Khương lại vào, nhờ Bản Thuẫn liên tiếp đánh tan). |
| #215 | 86 | Kien | gộp cặp | Bản dịch rút gọn đảo thứ tự: 'Xưa giặc Khương vào Hán Xuyên…' (昔永初中…) nằm ở vế Việt cặp sau, vế Việt cặp này là lời Bao thưa ở câu trước → gộp để không ghép chéo |
| #377 | 86 | Kien | gộp cặp | Dịch rút gọn. Phần bị lược: 詩人誦詠，以爲符驗 (thi nhân ngâm vịnh, coi đó là điều ứng nghiệm). |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 86 | han | `後漢書_卷86.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E5%BE%8C%E6%BC%A2%E6%9B%B8/%E5%8D%B786 | 1523514 |
| 86 | viet | `Biên_dịch_Hậu_Hán_thư_Quyển_86.wikitext` | wikitext | https://vi.wikisource.org/wiki/Bi%C3%AAn_d%E1%BB%8Bch:H%E1%BA%ADu_H%C3%A1n_th%C6%B0/Quy%E1%BB%83n_86 | 204352 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_11.yaml`, `config/phan_cong.tsv`.
