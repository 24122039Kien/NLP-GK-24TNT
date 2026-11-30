# CLAUDE.md – Đồ án GK dóng hàng Hán–Việt (CV02)

Hướng dẫn cho Claude khi làm việc trong thư mục `Lab/GK`. Đọc hết tệp này trước khi làm gì.

## 0. Việc đầu tiên mỗi phiên

1. Đọc `Docs/kiem_tra_toan_bo/TIEN_DO.md`. Nếu có việc dở dang thì làm tiếp **đúng chỗ đã dừng**: không đọc lại phần đã xong, không bỏ sót phần chưa đọc. Chi tiết từng tác phẩm nằm ở `Docs/kiem_tra_toan_bo/<MA>.md`.
2. `git status` và `git log --oneline -5`: xem có thay đổi chưa commit hay commit mới của bạn trong nhóm không.

## 1. Sắp hết quota hoặc context: ghi bàn giao NGAY

Khi thấy quota hoặc context sắp hết, hoặc phải dừng giữa chừng, **trước khi dừng** phải cập nhật `Docs/kiem_tra_toan_bo/TIEN_DO.md`:

- **Đang làm:** đợt nào, tác phẩm nào, quyển nào, đã đọc tới cặp số mấy (theo thứ tự trong `work/<MA>/xuat/<MA>_parallel.tsv`).
- **Đã sửa:** tệp cấu hình hoặc tệp hiệu đính nào. Đã chạy lại và kiểm chứng chưa, đã commit chưa.
- **Bước tiếp theo:** ghi cụ thể, để phiên sau làm được ngay mà không phải đoán.
- Lỗi hoặc nghi vấn còn mở.

Ghi tiến độ thường xuyên (sau mỗi khúc cặp đọc xong), không đợi tới cuối. Phiên sau bắt đầu bằng mục 0.

## 2. Nhóm và repo

- Nhóm 4 người: **Kiên** (người dùng), Huy, Tài, Đăng. Mỗi người cần **≥ 2.000 cặp** sau hiệu đính.
- Đề tài CV02, 14 tác phẩm HCB_01 → HCB_14. Phân công ở `config/phan_cong.tsv` (HCB_01 và HCB_14 chia quyển cho cả 4 người).
- Repo: https://github.com/24122039Kien/NLP-GK-24TNT, nhánh `main`.
- Chương trình: `hvalign` (Bước 4 → 7, xuất, kiểm định, báo cáo). Hướng dẫn ở `Docs/huong_dan_hvalign.md`.
- Mỗi phiên làm việc có báo cáo `Docs/reportN.md` (phiên mới nhất là số lớn nhất).

## 3. Quy tắc bắt buộc

- **Commit và push chỉ khi người dùng yêu cầu.** Người dùng bảo "commit" thì chỉ commit; bảo push mới push.
- **Không thêm** dòng `Co-Authored-By: Claude …` hay "Generated with Claude Code" vào commit hoặc PR.
- Email cá nhân của người dùng là thông tin riêng. Repo dùng email noreply của GitHub.
- **Không sửa tay nội dung `01_nguon/`.** Nguồn thiếu hoặc sai thì tải lại bản đúng:
  - User-Agent chung `HanVietAlignStudentProject/1.0 (university NLP course project)`, giãn cách 3 giây, không đưa email hay thông tin cá nhân vào yêu cầu;
  - ghi vào manifest `Docs/nguon_manifest*.tsv`.
- Tác phẩm của Huy, Tài, Đăng: được tự sửa. Quyết định hiệu đính ghi vào `hieu_dinh/<MA>__<tên người làm>.tsv`.
- **Không sửa chữ ở bước hiệu đính** (nhận xét của giảng viên 30/11, từ hvalign 0.4.0). Hiệu đính chỉ ghép / chia / bỏ cặp / xác nhận, và **mỗi quyết định phải có lý do** (`ghi_chu`; tệp khúc có dòng `# ly_do:`). Lỗi chữ của bản số hóa sửa ở Bước 5 bằng `sua_nguon` (R14) hoặc `noi_dong` (R15) trong `config/works/<MA>.yaml`, có lý do; đoạn chép trùng bỏ bằng `loai_tru` theo `id`. Kiểm định báo LỖI nếu một vế TSV không phải đoạn liên tục của `03_text_sach`, hoặc có đoạn text sạch bị bỏ mà không rõ lý do.
- Sửa code trong `hvalign/`:
  1. chạy `python -m pytest -q`;
  2. chạy lại `python -m hvalign run` cho cả 14 tác phẩm;
  3. so dấu vân tay các tệp nộp. Chỉ được đổi đúng những gì cố ý sửa.
- Thử app hoặc thử nghiệm thì làm trên bản sao, không ghi vào `hieu_dinh/` thật.
- **Thư mục làm việc tạm: `D:/study_file/Nhập môn NLP/Lab/GK_tam`** (ổ C gần đầy, từ 26/11). Bản sao sạch để kiểm chứng, tệp tải về để đối chiếu và script phụ (`deliver_all.py`, `probe_sillok.py`, `add_sillok.py`, `fetch_*.py`) đặt ở đây, không đặt trong scratchpad trên ổ C. Kiểm chứng xong thì xóa bản sao cũ.
- Tệp khúc sửa tay để ở `Docs/kiem_tra_toan_bo/khuc/<MA>/` (trong repo) để áp lại được khi máy dóng lại.
- Mọi tệp sinh ra phải **giống hệt nhau giữa các máy và giữa các lần chạy**: không đưa ngày giờ, đường dẫn máy hay số phiên bản vào nội dung tệp. Riêng dòng ngày trong `bao_cao.md` là ngoại lệ đã biết.
- Lệnh trên Windows: đặt `PYTHONUTF8=1 PYTHONIOENCODING=utf-8`. Script nằm ngoài repo cần `PYTHONPATH=.`.

## 4. Yêu cầu của giảng viên (bắt buộc theo)

**Trả lời Q&A ngày 16/11** (ảnh ở `QA/`):
- Chỉ dóng phần **có song ngữ**. Phần chỉ một bản có thì loại trừ (cấu hình `loai_tru` trong `config/works/<MA>.yaml`).
- HCB_11 là bản dịch rút gọn: vẫn dùng được, nhưng .xlsx phải có cột **"Ghi chú"** nêu rõ phần bị lược hoặc không được dịch (`cot_ghi_chu: true`). TSV vẫn giữ 2 cột.
- HCB_14: được lấy bản Hán từ sillok (sillok.history.go.kr).

**Nhận xét bản demo ngày 18/11:**
- "Kết quả dóng hàng tốt, có ghi chú rõ ràng."
- "Cần xác nhận cuốn HCB_11 chỉ mới thực hiện 1 phần, chưa đủ toàn bộ."
  - Bản demo chỉ trích 49 cặp đầu của HCB_11.
  - Bản đầy đủ dóng **toàn bộ Hậu Hán thư quyển 86** (cả phạm vi được giao), 512 cặp, độ phủ 100% chữ Hán và 100% âm tiết Việt. Số liệu này ghi ở `Nop_bai/CV02_HCB_11/bao_cao.md` mục 1.
  - Mọi `bao_cao.md` đều có dòng "Phạm vi được giao / đã dóng / độ phủ".
- "File output cuối cùng nên có thêm folder **03_text_sach** chứa text Hán và Việt sau khi đã trích xuất và làm sạch. Với nguồn không phải ảnh/PDF scan thì **không cần folder 02**. Có thể bổ sung **folder 01** (dữ liệu đã tải/crawl)."

Cấu trúc nộp hiện tại (từ hvalign 0.3.1; từ 27/11 cả 14 thư mục nằm chung trong `Nop_bai/`, khóa `thu_muc_nop` trong `config/project.yaml`):

```
Nop_bai/report.pdf   báo cáo ngắn (< 5 trang, 6 mục theo thông báo nộp bài GK 30/11; Docs/bao_cao_tong_quat/tao_report.py)
Nop_bai/CV02_HCB_xx/
├── 01_nguon/        dữ liệu đã tải/crawl (.pdf = bản in trang nguồn để đối chiếu, không phải scan)
├── 03_text_sach/    CHỈ có han.txt, viet.txt do hvalign sinh ra
├── 04_dong_hang/    HCB_xx_parallel.tsv, HCB_xx_parallel.xlsx (sheet DONG_HANG, THONG_KE, TRUY_VET, SUA_NGUON,
│                    HIEU_DINH, KHONG_DONG)
└── bao_cao.md       mục 4 = truy vết sửa nguồn và hiệu đính
```

- Không có `02_ocr_tho`. Text thô trung gian nằm ở `work/<MA>/02_ocr_tho` và không nộp.
- Mốc tên riêng cho dóng hàng lấy thẳng từ `01_nguon`, nên mọi máy ra cùng kết quả.

**Đã chốt (người dùng, 27/11): theo Guideline.** Sheet `DONG_HANG`, tiêu đề `Hán`/`Việt`, TSV LF. Không làm theo `example.xlsx` của giảng viên (`Sheet1`, `han`/`vi`, TSV CRLF), vì Guideline là chuẩn.

**Nhận xét sau khi xem toàn bài (30/11)** – "kết quả tốt, có báo cáo chi tiết từng cuốn", cần kiểm tra lại:
1. HCB_12: `03_text_sach/viet.txt` thiếu chữ so với cặp đầu (hiệu đính đã thêm "Nam Việt Vương" chỉ ở TSV).
2. HCB_01: thống kê "Hiệu đính: sửa chữ 74" – dữ liệu không OCR thì phải giải thích; không thấy ghi chú cụ thể; **không nên tự sửa nguồn đầu vào, nhất là sửa không truy vết**.
3. Bổ sung báo cáo tổng quát ngắn (pipeline, tổng số cặp…) → `Nop_bai/report.pdf`.

**Đã chốt (người dùng, 30/11): hướng (a)** – được sửa lỗi của bản số hóa nhưng chỉ ở Bước 5 và có truy vết trong bài nộp (sheet `SUA_NGUON`, `HIEU_DINH`, `bao_cao.md` mục 4); `01_nguon` giữ nguyên. Kết quả: report8.

## 5. Kiểm tra toàn bộ (người dùng giao ngày 26/11): ĐÃ XONG cả 6 đợt (27/11)

Kết quả: report7 mục D–I, `Docs/kiem_tra_toan_bo/`. Quy trình dưới đây giữ lại để dùng khi phải kiểm lại.

Kiểm **từng tác phẩm, từng quyển, đọc MỌI cặp**, không bỏ cặp nào. Đọc theo khúc khoảng 150–200 cặp mỗi lượt để tiết kiệm context.

**6 đợt (sau mỗi đợt thì dừng, báo người dùng và chờ người dùng đồng ý mới sang đợt sau):**

| Đợt | Tác phẩm |
|---|---|
| 1 | HCB_04, 05, 07, 11, 13 (Kiên) |
| 2 | HCB_03, 06, 08, 09 (Huy; HCB_03 bản Hán không có dấu câu) |
| 3 | HCB_02, 10, 12 (Tài, Đăng) |
| 4 | HCB_14 |
| 5 | HCB_01 quyển 1–10 |
| 6 | HCB_01 quyển 11–20 |

**Mỗi tác phẩm kiểm 4 bước:**

1. **Đủ tài liệu:** có `01_nguon`, `03_text_sach` (han.txt, viet.txt), `04_dong_hang` (.tsv và .xlsx), `bao_cao.md`. Tác phẩm có trong `phan_cong.tsv` và manifest.
2. **Nguồn đã tải đủ:** mỗi quyển được giao có cả bản Hán lẫn bản Việt. SHA-256 khớp manifest. Bản Việt không thiếu trang, không bị cắt, và đúng là bản dịch của bản Hán đó. Thiếu hoặc sai thì tự tải về.
3. **Đã có bản text:** text thô và `03_text_sach` không rỗng, không sót markup, không lỗi mã hóa, số đoạn hợp lý so với nguồn.
4. **Dóng hàng đúng:** đọc đối chiếu Hán ↔ Việt từng cặp của từng quyển. Ghi kết quả vào `Docs/kiem_tra_toan_bo/<MA>.md`: đã đọc khúc nào, cặp nào sai, kiểu sai, cách sửa.

**Thứ tự sửa, để chạy lại vẫn ra đúng:**

1. Lỗi có hệ thống trước: lệch cả đoạn, thiếu dấu câu, phần không song ngữ. Sửa tận gốc bằng cấu hình `config/works/<MA>.yaml` (`loai_tru`, `dong_hang`…), chấm câu, hoặc sửa `hvalign`.
2. **Chỗ nào hvalign không tự dóng chuẩn thì sửa tay cho chính xác** (người dùng yêu cầu 26/11, coi là human in the loop): ranh giới lệch, nhãn hoặc tiêu đề bị bỏ ở một vế (ví dụ 太史公曰 ↔ "Thái Sử Công nói:"), câu thừa hoặc thiếu. Không dừng ở "ghi chú khi đọc". Lỗi chữ của nguồn (ví dụ 高後) không phải lỗi dóng: giữ nguyên. Nhãn bị tách thành dòng riêng thì nối bằng `noi_dong` (R15) ở Bước 5, không thêm chữ ở TSV.
3. Sau đó mới sửa từng cặp lẻ bằng `hieu_dinh/<MA>__<người>.tsv` (`gop` / `sai` / `sua` / `dung` / `xoa`); `sua` chỉ để dời ranh giới, không đổi chữ. Quyết định gắn với mã câu, nên phải làm **sau** khi cách tách câu đã ổn định.
4. Lỗi đã sửa ở mức chương trình thì thêm kiểm thử vào `tests/`.

**Kiểm chứng trước khi coi một đợt là xong:**

1. Chạy hvalign từ đầu trên **bản sao sạch** (clone từ git vào `Lab/GK_tam` trên ổ D).
2. Rà lại đúng các cặp đã sửa.
3. Hai lần chạy cho cùng dấu vân tay.
4. Bản trong `04_dong_hang` khớp với lần chạy lại.
5. Kiểm định ĐẠT.

Sau đó: ghi bản nộp vào `04_dong_hang` + `bao_cao.md`, cập nhật `Docs/report7.md` và `TIEN_DO.md`, commit (khi được bảo), rồi báo người dùng.

**Điểm đã biết, cần xem kỹ:**
- ~~HCB_03: chỉ 8 cặp là đoạn dài~~ → đã sửa ở đợt 2 (chấm câu thủ công R13, 59 cặp).
- Bản Việt do thành viên chép tay (`.txt` không có `{{đầu đề…}}`) có thể mất khối `<div>`, `<poem>`, `{{quote}}`; đợt 2 gặp ở HCB_06, 08, 09. Mỗi đợt phải so với wikitext tải qua API (xem `TIEN_DO.md`).
- Nguồn Hán chấm câu thưa (cả đoạn nối bằng ，) làm cặp rất dài: dùng chấm câu thủ công R13 như HCB_02 (đợt 3), chỉ đổi dấu ở chỗ bản Việt hết câu.
- Manifest: đã đủ cho mọi tác phẩm sau đợt 6 (HCB_01 cả 20 quyển, HCB_14 ở đợt 4).
- HCB_10: bản Hán zh.wikisource là giản thể, không có bản phồn thể dùng được; đã ghi hạn chế, không chuyển bằng máy.
- ~~HCB_14 Q1421, Q1445 lệch ranh giới~~ → đợt 4 đã chia lại toàn bộ HCB_14.
- Sillok dùng 。 cả ở chỗ ngắt nhỏ: máy hay trượt 1 vế suốt quyển → chia lại bằng `cong_cu/chia_lai.py` (giữ nguyên chữ). Câu Việt không có vế Hán thường là do **thiếu bài sillok cùng ngày** → tải thêm (id `…_<ngày×10>_<số bài>`), đừng bỏ.
- Quyết định `sua`/`sai` gắn với cặp máy: sửa code/cấu hình làm máy dóng lại thì kiểm `khong_khop`, lệch thì xóa quyết định của quyển đó và áp lại tệp khúc.
- HCB_01 phần của Kiên là 1.956 cặp (< 2.000 nếu tính riêng HCB_01; tổng của Kiên là 3.464 từ 30/11).
- HCB_01 (nguồn zh.wikisource), điểm đã gặp ở đợt 5–6:
  - Chữ ghép bộ: một chữ bị viết thành bộ thủ + chữ khác (扌晉 = 搢, 衤復 = 複, 钅句 = 鉤, 牜字 = 牸, 鹿阝 = 鄜). Từ 30/11 sửa bằng `sua_nguon` (R14) trong `config/works/HCB_01.yaml`, không bằng `sua`.
  - Chữ PUA `{{PUA|…}}`: bộ thủ ở vùng riêng + phần còn lại của chữ (足 + 俞 = 踰, 山 + 戲 = 巇, 禾 + 嗇 = 穡). Không ghép ra chữ chắc chắn thì để nguyên, ghi `dung` (#5723, #6109, #6625, #6686).
  - Rác do bộ chuyển phồn–giản: 乙太 (= 以太), 位元 (= 位).
  - Cách tìm: regex `[衤礻扌氵亻犭忄阝钅牜糹訁釒飠讠纟饣]` cộng vùng PUA `U+E000–U+F8FF` trên vế Hán, và các cụm 乙太, 位元.
  - Đầu mỗi đời vua: ở q9, tiêu đề đế hiệu nằm trong câu, đặt sau đoạn tiểu sử, làm máy trượt 1 vế. Ở q20, tiêu đề là dòng `== … ==` nên bị bỏ, cặp đầu vẫn đúng.
  - Lỗi dóng hay gặp nhất: một vế Việt ngắn ở ranh giới ("Hoàng đế nổi giận…", "X nói") bị dính sang cặp bên cạnh. Sửa bằng `cong_cu/mkkhuc.py` + `chia_lai.py`.
- Từ hvalign 0.4.0, `bao_cao.md` ghi LF trên mọi máy. Từ 0.3.5, `.xlsx` không còn ô "Ngày xuất" (người dùng chốt bỏ 27/11; mẫu `example.xlsx` của GV và Guideline đều không có ô ngày). Chạy lại khác ngày thì `.xlsx` giống hệt từng byte. Chỉ còn dòng ngày trong `bao_cao.md` đổi theo ngày chạy: tác phẩm không sửa thì `git checkout` lại `bao_cao.md`, đừng commit thay đổi chỉ do ngày.

## 6. Lệnh hay dùng

```
python -m hvalign run [--work HCB_xx ...]   # chạy đủ các bước; xuất vào work/<MA>/xuat
python -m hvalign status                    # bảng số cặp theo tác phẩm / thành viên
python -m pytest -q                         # kiểm thử
python -m hvalign app                       # app web cục bộ (cổng 8765)
```

Sau khi ghi bản nộp: `python Docs/bao_cao_tong_quat/tao_report.py` để dựng lại `Nop_bai/report.pdf` (số liệu đọc từ `Nop_bai/` và `work/`, in bằng Edge headless; tệp PDF không giống từng byte giữa các lần in, so `report.html`). Rồi `python Docs/bao_cao_tong_quat/dong_goi.py` để đóng gói `CV02_24122035_24122051_24122039_24122030.zip` (thông báo nộp bài 30/11: `Mãđềtài_MSV1_MSV2_MSV3_MSV4.zip`, MSV1 = nhóm trưởng; theo bảng đăng ký: Huy (nhóm trưởng), Tài, Kiên, Đăng; zip ở `Lab/GK`, không commit; nhóm trưởng tự nộp lên Drive).

Ghi bản nộp vào repo: dùng `app.build_zip` rồi giải nén chỉ `04_dong_hang` và `bao_cao.md` vào `Nop_bai/CV02_<MA>/` (`GK_tam/deliver_all.py` ghi theo `Project.deliver_root`), hoặc chạy `run --ban-giao` (chỉ ghi `04_dong_hang`).
