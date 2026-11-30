# Báo cáo tự sinh – HCB_01

Ngày: 2026-11-30 · hvalign 0.4.0 · **Trạng thái: dóng tự động, ghi chú tự động; người đã xem 15/1129 cặp máy gắn cờ**

## 1. Số cặp

Tổng: **8093** cặp.

| Thành viên | Số cặp |
|---|---|
| Dang | 2341 |
| Huy | 2124 |
| Kien | 1956 |
| Tai | 1672 |

| Quyển | Thành viên | Số cặp |
|---|---|---|
| 1 | Tai | 419 |
| 2 | Kien | 452 |
| 3 | Huy | 394 |
| 4 | Dang | 398 |
| 5 | Huy | 495 |
| 6 | Kien | 371 |
| 7 | Huy | 454 |
| 8 | Tai | 438 |
| 9 | Dang | 405 |
| 10 | Kien | 460 |
| 11 | Huy | 403 |
| 12 | Dang | 412 |
| 13 | Dang | 374 |
| 14 | Dang | 337 |
| 15 | Kien | 352 |
| 16 | Huy | 378 |
| 17 | Tai | 351 |
| 18 | Dang | 415 |
| 19 | Tai | 464 |
| 20 | Kien | 321 |

Kiểu ghép: `1-1` 7691, `1-2` 307, `2-1` 28, `2-2` 27, `1-3` 25, `1-5` 7, `1-4` 5, `1-7` 1, `3-1` 1, `1-8` 1

- Phạm vi được giao (`config/phan_cong.tsv`): 20 quyển; đã dóng **20/20** (đủ).
- Độ phủ: các cặp chứa **100.0%** số chữ Hán và **100.0%** số âm tiết Việt của `03_text_sach` (phần chưa phủ, nếu có, liệt kê ở sheet `KHONG_DONG`; phần chỉ một bản có đã bị loại trừ từ Bước 5, không tính ở đây).

## 2. Số dòng văn bản sạch

- `03_text_sach/han.txt`: 2641 dòng
- `03_text_sach/viet.txt`: 2842 dòng
- Thư mục nộp: `01_nguon` (dữ liệu đã tải/crawl), `03_text_sach` (text Hán và Việt đã trích xuất và làm sạch), `04_dong_hang` (TSV + XLSX), `bao_cao.md`. Không có `02_ocr_tho`: nguồn là text số (wikitext/HTML/txt), không phải ảnh/PDF scan, nên không OCR (theo nhận xét của giảng viên 18/11). Tệp `.pdf` trong `01_nguon` là bản in của trang nguồn, lưu để đối chiếu.

## 3. Kết quả tự kiểm tra

- Kiểm định định dạng TSV/XLSX: **đạt**; cảnh báo: 13 cặp trùng lặp hoàn toàn; 38 câu Hán xuất hiện ở hơn một cặp (có thể là câu lặp thật, ví dụ 帝曰)
- Luật làm sạch đã áp dụng: R04_bo_chu_nho ×87, R06_bo_chu_han_trong_viet ×1442, R08_bo_dong_tieu_de ×285, R10_chuan_hoa_khoang_trang_dau_cau ×87, R12_loai_tru ×3, R14_sua_nguon ×32, rong_sau_lam_sach ×4
- Loại trừ (không có bản dịch / không phải chính văn): 3 khối – Bản dịch lời chú nhỏ {{*|帝諱匡胤…}} – bên Hán đã bỏ lời chú (R04) (1); Đoạn lặp: nguồn zh 卷005 chép trùng đoạn 「戊申，北漢主殂…遼遣使弔祭。」 hai lần liền nhau – bỏ bản thứ hai (1); Đoạn lặp: nguồn vi Quyển 5 chép trùng đoạn 'Ngày Mậu Thân, Bắc Hán chúa băng…' hai lần liền nhau – bỏ bản thứ hai (1)
- Câu máy không ghép được (sau hiệu đính còn nằm ngoài TSV thì liệt kê ở sheet `KHONG_DONG`): 0
- Cặp máy gắn cờ: 1129 (`lech_moc` 1021, `lech_do_dai` 101, `n-m` 27); người đã xem 15
- Sửa nguồn ở Bước 5: 32 chỗ; hiệu đính: 45 quyết định (chi tiết ở mục 4).
- Cảnh báo khi làm sạch: 2 (tệp trung gian `work/HCB_01/canh_bao.tsv`, không nộp)
- Ghi chú tự động (dịch rút gọn, vế Việt thêm diễn giải, câu không được dịch): 5 cặp, ghi ở cột `Ghi chú` của sheet TRUY_VET
- Phạm vi theo trả lời của giảng viên: chỉ dóng hàng phần có song ngữ; phần chỉ một bản có thì không đưa vào dữ liệu (đã liệt kê ở mục Loại trừ và Câu không ghép được).
- Tỷ lệ lỗi theo §8 Guideline: chưa chấm mẫu (tuỳ chọn: app → Nâng cao → Chấm mẫu).

## 4. Truy vết: sửa nguồn và hiệu đính

Nguồn là text số (wikitext/HTML/txt), không OCR, nên không có lỗi nhận dạng chữ. Chuỗi xử lý:
`01_nguon` (giữ nguyên bản tải về) → Bước 4–5: luật làm sạch tự động R01–R13 và **sửa nguồn có truy vết** R14/R15 → `03_text_sach` → Bước 6–7: tách câu, dóng hàng → **hiệu đính** (người chỉ ghép / chia cặp, không thêm, bớt hay đổi chữ) → `04_dong_hang`.

- Kiểm tra truy vết (tự động, khi kiểm định): **8093/8093** vế Hán và **8093/8093** vế Việt là đoạn liên tục của `03_text_sach/han.txt`, `viet.txt`, đúng thứ tự (bỏ qua khoảng trắng): TSV không có chữ nào ngoài text sạch.
- Đoạn của `03_text_sach` không vào TSV: 0.

### 4.1. Sửa nguồn ở Bước 5 (sheet `SUA_NGUON` của tệp .xlsx)

Mỗi dòng là một chỗ người sửa lỗi của bản số hóa (R14 sửa chữ) hoặc nối nhãn bị tách thành dòng riêng vào câu (R15 nối dòng), kèm chữ trước → sau và lý do. Mục sửa khai báo trong `config/works/HCB_01.yaml` của repo (`sua_nguon`, `noi_dong`), phải khớp đúng số lần khai báo; tệp trong `01_nguon` giữ nguyên bản tải về.

| # | Luật | Quyển | Bản | Trước | Sau | Lý do |
|---|---|---|---|---|---|---|
| 1 | R14 sửa chữ | 1 | Việt | ở Tuyên châu. (Mô bị lưu đày Nhiêu châu, Loan bị giáng làm Phó sứ Tuyên châu, là việc tháng 10 năm trước.) | ở Tuyên châu. | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 2 | R14 sửa chữ | 1 | Việt | vương Am Tát Ngạ (trước chép là Yểm Triệt Cát, nay sửa lại), là con thứ hai | vương Am Tát Ngạ, là con thứ hai | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 3 | R14 sửa chữ | 2 | Việt | suất công dịch. (Sau đổi gọi là sông Huệ Dân.) | suất công dịch. | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 4 | R14 sửa chữ | 2 | Việt | dĩ mà thôi.” (Sau đổi gọi là sông Quảng Tế.) | dĩ mà thôi.” | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 5 | R14 sửa chữ | 2 | Việt | Liêu là Hài Lý (trước chép là Giải Lý, nay sửa) đến hàng. | Liêu là Hài Lý đến hàng. | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 6 | R14 sửa chữ | 2 | Việt | và sông Hoàng. (Liêu từ trước thời Thái Tổ đã có lễ tế núi. Nghi lễ là đặt vị trí thần trời, thần đất ở phía đông núi Mộc Diệp, quay mặt về hướng nam, dựng một cây làm “quân thụ” ở giữa, phía trước trồng nhiều cây tượng trưng cho triều ban; lại ghép đôi 2 cây làm “thần môn”. Đế, hậu thân hành dâng lễ. Về sau các đời đều làm, để tỏ không bỏ tục cũ.) | và sông Hoàng. | Bỏ phần trong ngoặc: bản dịch lời chú nhỏ {{*\|…}} của bản Hán (bên Hán R04 đã bỏ lời chú) |
| 7 | R14 sửa chữ | 3 | Hán | 秦叔寶、張公謹、唐休璟、渾[U+E4C0]鹹、裴度、李光顏、李愬、鄭畋 | 秦叔寶、張公謹、唐休璟、渾瑊、裴度、李光顏、李愬、鄭畋 | Nguồn ghi 渾瑊 bằng {{PUA\|…}}鹹 (bộ thủ 王 vùng riêng + 鹹) → chữ 瑊 |
| 8 | R14 sửa chữ | 3 | Hán | 命典軍列校遙領湘南諸郡，不[U+E848]俞歲，果得其地。辛丑，復以龍 | 命典軍列校遙領湘南諸郡，不踰歲，果得其地。辛丑，復以龍 | Nguồn ghi 不踰歲 bằng {{PUA\|…}}俞 (bộ thủ 足 vùng riêng + 俞) → chữ 踰 |
| 9 | R14 sửa chữ | 5 | Hán | [U+E029]廝北漢主繼恩，惡郭無爲專政，欲逐 | 北漢主繼恩，惡郭無爲專政，欲逐 | Bỏ ký tự rác của bản số hóa zh.wikisource (卷005), không có trong bản dịch ([U+E029]廝 đầu đoạn) |
| 10 | R14 sửa chữ | 5 | Hán | 北漢主劉繼元弒其母郭氏。齋 | 北漢主劉繼元弒其母郭氏。 | Bỏ ký tự rác của bản số hóa zh.wikisource (卷005), không có trong bản dịch (齋 cuối đoạn) |
| 11 | R14 sửa chữ | 5 | Hán | 是冬，遼主駐黑山東川。齋 | 是冬，遼主駐黑山東川。 | Bỏ ký tự rác của bản số hóa zh.wikisource (卷005), không có trong bản dịch (齋 cuối đoạn) |
| 12 | R14 sửa chữ | 7 | Hán | 之制遂墮，歷代之患弗弭。凡扌晉紳多士，草澤之倫，有素習河 | 之制遂墮，歷代之患弗弭。凡搢紳多士，草澤之倫，有素習河 | Nguồn zh viết 扌晉 (ghép bộ 扌 + 晉) cho chữ 搢 (搢紳) – gộp lại một chữ |
| 13 | R14 sửa chữ | 8 | Hán | 有詔乃來也。」臨行，賜一黃衤復，封識甚固，戒俶曰：「途中 | 有詔乃來也。」臨行，賜一黃複，封識甚固，戒俶曰：「途中 | Nguồn zh viết 衤復 (ghép bộ 衤 + 复) cho chữ 複 – gộp lại một chữ |
| 14 | R14 sửa chữ | 8 | Hán | 出，召貴州防禦使德芳。繼恩乙太祖傳國晉王之志素定，乃不 | 出，召貴州防禦使德芳。繼恩以太祖傳國晉王之志素定，乃不 | nguồn zh: 乙太 là rác của bộ chuyển phồn/giản (以太→乙太) |
| 15 | R14 sửa chữ | 10 | Hán | ，召還，令御史臺盡索財計簿钅句校，歲餘而畢，卒無欺隱，乃 | ，召還，令御史臺盡索財計簿鉤校，歲餘而畢，卒無欺隱，乃 | Nguồn zh viết 钅句 (ghép bộ 钅 + 句) cho chữ 鉤 (鉤校) – gộp lại một chữ |
| 16 | R14 sửa chữ | 12 | Hán | 林學士宋白乘傳祭白馬津，沈乙太牢，加璧焉，河決將塞故也 | 林學士宋白乘傳祭白馬津，沈以太牢，加璧焉，河決將塞故也 | nguồn zh: 乙太 là rác của bộ chuyển phồn/giản (以太→乙太) |
| 17 | R14 sửa chữ | 12 | Hán | ，臣但羈縻而已，非能制也。。」 | ，臣但羈縻而已，非能制也。」 | nguồn zh thừa một dấu 。 (。。) |
| 18 | R14 sửa chữ | 12 | Hán | 禋以來，豈不在念！然此等嶮[U+E4C1]戲，若小得志，即復結朋植黨， | 禋以來，豈不在念！然此等嶮巇，若小得志，即復結朋植黨， | chữ PUA của nguồn zh: PUA bộ 山 + 戲 = 巇 (嶮巇) |
| 19 | R14 sửa chữ | 13 | Hán | 。上以用兵之際，宏循默備位元，而昌言多上邊事利害，故兩 | 。上以用兵之際，宏循默備位，而昌言多上邊事利害，故兩 | nguồn zh: 備位元 – chữ 元 là rác của bộ chuyển phồn/giản (位→位元) |
| 20 | R14 sửa chữ | 13 | Hán | 詔：「諸州暑月五日一滌囹圄」，給飲漿，病者令醫治，小罪 | 詔：「諸州暑月五日一滌囹圄，給飲漿，病者令醫治，小罪 | nguồn zh thừa dấu 」 sau 囹圄 |
| 21 | R14 sửa chữ | 14 | Hán | 猗頓窮士也，陶朱公教以畜五牜字，乃適西河，大畜牛羊於猗氏 | 猗頓窮士也，陶朱公教以畜五牸，乃適西河，大畜牛羊於猗氏 | chữ ghép bộ của nguồn zh: 牜字 = 牸 (bò cái) |
| 22 | R14 sửa chữ | 16 | Hán | 坐私監軍家婢，除籍為民，窮[U+E3AB]妻京師者累年，蒙正在中書，極 | 坐私監軍家婢，除籍為民，窮棲京師者累年，蒙正在中書，極 | chữ PUA của nguồn zh: PUA bộ 木 + 妻 = 棲 (窮棲) |
| 23 | R14 sửa chữ | 16 | Hán | 葉彥安等百二十三人，欠錢俶俶日官倉米八十四萬餘石，鹽五 | 葉彥安等百二十三人，欠錢俶日官倉米八十四萬餘石，鹽五 | nguồn zh lặp chữ 俶 (錢俶俶日) |
| 24 | R14 sửa chữ | 16 | Hán | 癸未，帝作《刑政》、《稼[U+E402]嗇》詩賜近臣。 | 癸未，帝作《刑政》、《稼穡》詩賜近臣。 | chữ PUA của nguồn zh: PUA bộ 禾 + 嗇 = 穡 (稼穡) |
| 25 | R14 sửa chữ | 17 | Hán | 則訓以詩書。」帝顧左右曰：』今之孟母也。」是日，又以樞 | 則訓以詩書。」帝顧左右曰：「今之孟母也。」是日，又以樞 | nguồn zh dùng nhầm dấu mở 』 thay 「 |
| 26 | R14 sửa chữ | 18 | Hán | 並為開封府判官，喬維岳、楊[U+E3FF]曆、夏侯嶠並為推官。徽之等入 | 並為開封府判官，喬維岳、楊礪、夏侯嶠並為推官。徽之等入 | chữ PUA của nguồn zh: PUA bộ 石 + 曆 = 礪: tên người 楊礪 (Thôi quan phủ Khai Phong năm 994) |
| 27 | R14 sửa chữ | 18 | Hán | 之務。溥等條上利害七十一事，，中書參校其可行者四十四事 | 之務。溥等條上利害七十一事，中書參校其可行者四十四事 | nguồn zh thừa một dấu ， |
| 28 | R14 sửa chữ | 18 | Hán | ，遣閤門使馮訥持詔以繼遷為鹿阝州節度使，繼遷不奉詔。 | ，遣閤門使馮訥持詔以繼遷為鄜州節度使，繼遷不奉詔。 | chữ ghép bộ của nguồn zh: 鹿阝 = 鄜 (鄜州) |
| 29 | R14 sửa chữ | 19 | Hán | 立至。春夏賑恤，吏多雜以糠[U+E4B7]比，重以掊克，不過數月，又復 | 立至。春夏賑恤，吏多雜以糠秕，重以掊克，不過數月，又復 | chữ PUA của nguồn zh: PUA bộ 禾 + 比 = 秕 (糠秕) |
| 30 | R14 sửa chữ | 19 | Hán | 罕自慶州，錦州刺史張守恩自鹿阝州，凡五路，率兵抵烏白池， | 罕自慶州，錦州刺史張守恩自鄜州，凡五路，率兵抵烏白池， | chữ ghép bộ của nguồn zh: 鹿阝 = 鄜 (鄜州) |
| 31 | R14 sửa chữ | 19 | Hán | 既即位，端平立殿下不拜，請扌捲簾，升殿審視，然後降階， | 既即位，端平立殿下不拜，請捲簾，升殿審視，然後降階， | chữ ghép bộ của nguồn zh: thừa bộ 扌 trước 捲 (請捲簾) |
| 32 | R14 sửa chữ | 19 | Hán | 司句院為三，命官各判之。乙太常丞新喻王欽若判三司都催 | 司句院為三，命官各判之。以太常丞新喻王欽若判三司都催 | nguồn zh: 乙太 là rác của bộ chuyển phồn/giản (以太→乙太) |

### 4.2. Hiệu đính (sheet `HIEU_DINH` của tệp .xlsx: chữ máy dóng → chữ sau hiệu đính của từng cặp)

- Chia lại ranh giới (dời chữ giữa các cặp kề nhau, không đổi chữ): **40**
- Xác nhận đúng, có ghi chú: **5**

| Cặp (số dòng TSV) | Quyển | Người | Loại | Lý do |
|---|---|---|---|---|
| #15–#17 | 1 | Tai | chia lại ranh giới | Máy đặt ranh giới lệch quanh câu 將士環列待旦 ('Tướng sĩ vây quanh xếp hàng đợi sáng'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #1230–#1231 | 3 | Huy | chia lại ranh giới | Máy đặt ranh giới lệch ở câu 得非抱倜儻者… ('Há chẳng phải người ôm chí khí…'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #1892 | 5 | Huy | xác nhận đúng | Nguồn zh.wikisource thiếu chủ ngữ 「霸榮」 trước 「者，邢州人」; bản Việt dịch đủ 'Bá Vinh là người Hình châu' |
| #2211–#2212 | 6 | Kien | chia lại ranh giới | Máy đặt ranh giới lệch ở chỗ 昉愕然 ('Phưởng kinh ngạc…'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #2373–#2375 | 6 | Kien | chia lại ranh giới | Máy đặt ranh giới lệch quanh câu 崇嶽無謀勇… ('Sùng Nhạc không có mưu lược…'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #2422–#2423 | 6 | Kien | chia lại ranh giới | Máy đặt ranh giới lệch ở chỗ 辛卯，赦廣南管內… ('Ngày Tân Mão, xá miễn cho các châu, huyện…'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #2455–#2456 | 6 | Kien | chia lại ranh giới | Máy đặt ranh giới lệch ở chỗ 既至，舍玉津園… ('Đến nơi, cho ở Ngọc Tân viên…'); dời ranh giới cho từng vế Hán khớp câu Việt (không đổi chữ). |
| #3422–#3426 | 9 | Dang | chia lại ranh giới | Nguồn zh đặt tiêu đề 太宗至仁應運…皇帝 sau đoạn tiểu sử, bản Việt đưa tên hiệu lên đầu câu → máy trượt 1 vế (không đổi chữ). |
| #3773–#3774 | 9 | Dang | chia lại ranh giới | "Bân đáp" (彬對曰) bị ghép vào cặp trước (không đổi chữ). |
| #4517–#4520 | 11 | Huy | chia lại ranh giới | Vế Việt 'nếu là đế vương…' nằm nhầm cặp sau, câu 宋琪曰 dính vào cặp trước (không đổi chữ). |
| #5706–#5707 | 14 | Dang | chia lại ranh giới | Vế Việt 'Sách Quân chí nói' (軍志曰) dính vào cặp trước (không đổi chữ). |
| #5724 | 14 | Dang | xác nhận đúng | Nguồn zh có 1 chữ PUA trước 庶 ({{PUA\|U+E491}}), không xác định được chữ gốc nên giữ nguyên (nghĩa theo bản Việt: 'trăm họ') |
| #6110 | 15 | Kien | xác nhận đúng | Nguồn zh có 1 chữ PUA (U+E789) sau 亢, không xác định được chữ gốc nên giữ nguyên (bản Việt hiểu là 'khô hạn', có thể là 亢旱/亢陽) |
| #6114–#6115 | 15 | Kien | chia lại ranh giới | Vế Việt 'Hoằng tính nhút nhát…' (宏性懦謹) dính vào cặp trước (không đổi chữ). |
| #6387–#6388 | 16 | Huy | chia lại ranh giới | Vế Việt 'Hoàng đế đặc biệt yêu thương' (帝尤所鍾愛) dính vào cặp trước (không đổi chữ). |
| #6626 | 17 | Tai | xác nhận đúng | Nguồn zh có 1 chữ PUA trước 朁 ({{PUA\|U+E407}}), không xác định được chữ gốc nên giữ nguyên (bản Việt: 'bị giết sạch') |
| #6687 | 17 | Tai | xác nhận đúng | Nguồn zh viết 钅屈 (bộ kim giản thể + 屈), không tra được chữ gốc nên giữ nguyên (bản Việt: 'kích') |
| #6914–#6915 | 18 | Dang | chia lại ranh giới | Vế Việt 'Hoàng đế vui, phê ở cuối tờ giấy' (帝悅，批紙尾曰) nằm ở cặp sau (không đổi chữ). |
| #7327–#7328 | 19 | Tai | chia lại ranh giới | Vế Việt 'Đạt Lan nghe theo lời ấy…' (達蘭從其言) nằm ở cặp sau (không đổi chữ). |
| #7345–#7346 | 19 | Tai | chia lại ranh giới | Vế Việt 'Hoàng đế nổi giận, triệu Đoan…' (帝大怒，召責端等) dính vào cặp trước (không đổi chữ). |
| #7867–#7869 | 20 | Kien | chia lại ranh giới | Máy trượt 1 vế (詔禮官詳定 / 禮官引《春秋》) (không đổi chữ). |

## 5. Nguồn tài liệu

| Quyển | Bản | Tệp | Định dạng đọc được | Nguồn trực tuyến | revid |
|---|---|---|---|---|---|
| 1 | han | `續資治通鑑_卷001.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7001 | 8750223 |
| 1 | viet | `Tục_tư_trị_thông_giám_Quyển_1.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_1 | 203298 |
| 2 | han | `續資治通鑑_卷002.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7002 | 2358394 |
| 2 | viet | `Tục_tư_trị_thông_giám_Quyển_2.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_2 | 203301 |
| 3 | han | `TTTTG_q03_han.txt` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7003 | 1483702 |
| 3 | viet | `TTTTG_q03_viet.txt` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_3 | 203295 |
| 4 | han | `續資治通鑑_卷004.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7004 | 2299538 |
| 4 | viet | `Tục_tư_trị_thông_giám_Quyển_4.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_4 | 202706 |
| 5 | han | `TTTTG_q05_han.txt` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7005 | 2271037 |
| 5 | viet | `TTTTG_q05_viet.txt` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_5 | 202707 |
| 6 | han | `續資治通鑑_卷006.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7006 | 2633664 |
| 6 | viet | `Tục_tư_trị_thông_giám_Quyển_6.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_6 | 203296 |
| 7 | han | `TTTTG_q07_han.txt` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7007 | 2311071 |
| 7 | viet | `TTTTG_q07_viet.txt` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_7 | 202684 |
| 8 | han | `續資治通鑑_卷008.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7008 | 2311074 |
| 8 | viet | `Tục_tư_trị_thông_giám_Quyển_8.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_8 | 203258 |
| 9 | han | `續資治通鑑_卷009.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7009 | 2606561 |
| 9 | viet | `Tục_tư_trị_thông_giám_Quyển_9.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_9 | 202681 |
| 10 | han | `續資治通鑑_卷010.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7010 | 2311081 |
| 10 | viet | `Tục_tư_trị_thông_giám_Quyển_10.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_10 | 202674 |
| 11 | han | `TTTTG_q11_han.txt` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7011 | 2271042 |
| 11 | viet | `TTTTG_q11_viet.txt` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_11 | 202691 |
| 12 | han | `續資治通鑑_卷012.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7012 | 1515100 |
| 12 | viet | `Tục_tư_trị_thông_giám_Quyển_12.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_12 | 203303 |
| 13 | han | `續資治通鑑_卷013.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7013 | 2601957 |
| 13 | viet | `Tục_tư_trị_thông_giám_Quyển_13.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_13 | 202698 |
| 14 | han | `續資治通鑑_卷014.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7014 | 2271043 |
| 14 | viet | `Tục_tư_trị_thông_giám_Quyển_14.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_14 | 202701 |
| 15 | han | `續資治通鑑_卷015.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7015 | 1328859 |
| 15 | viet | `Tục_tư_trị_thông_giám_Quyển_15.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_15 | 202704 |
| 16 | han | `TTTTG_q16_han.txt` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7016 | 2271044 |
| 16 | viet | `TTTTG_q16_viet.txt` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_16 | 202711 |
| 17 | han | `續資治通鑑_卷017.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7017 | 2611601 |
| 17 | viet | `Tục_tư_trị_thông_giám_Quyển_17.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_17 | 202712 |
| 18 | han | `續資治通鑑_卷018.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7018 | 2260856 |
| 18 | viet | `Tục_tư_trị_thông_giám_Quyển_18.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_18 | 202715 |
| 19 | han | `續資治通鑑_卷019.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7019 | 2626397 |
| 19 | viet | `Tục_tư_trị_thông_giám_Quyển_19.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_19 | 202716 |
| 20 | han | `續資治通鑑_卷020.wikitext` | wikitext | https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7020 | 2260978 |
| 20 | viet | `Tục_tư_trị_thông_giám_Quyển_20.wikitext` | wikitext | https://vi.wikisource.org/wiki/T%E1%BB%A5c_t%C6%B0_tr%E1%BB%8B_th%C3%B4ng_gi%C3%A1m/Quy%E1%BB%83n_20 | 203331 |

## 6. Công cụ

- `hvalign` 0.4.0 (Lab/GK/hvalign), Python 3.12.6, PyYAML.
- Bước 4: tự nhận dạng định dạng nguồn (wikitext / text thuần / HTML sillok) và chuẩn hóa về một dạng.
- Bước 7: dóng 3 tầng (mục → đoạn → câu), chi phí Gale–Church + mốc can chi và tên riêng Hán Việt.
- Cấu hình: `config/project.yaml`, `config/works/HCB_01.yaml`, `config/phan_cong.tsv`.
