"""hvalign – chương trình dóng hàng Hán–Việt dùng chung của nhóm CV02.

Các bước (theo Guideline):
  B4 extract  : đọc nguồn (.wikitext / .txt / .html), chuẩn hóa về một dạng, ghi work/<MA>/02_ocr_tho/ (không nộp)
  B5 clean    : bộ luật làm sạch R01–R13 + sửa nguồn có truy vết R14/R15, ghi 03_text_sach/ và log
  B6 segment  : tách câu, đánh dấu ranh giới cứng/mềm
  B7 align    : dóng 3 tầng (mục → đoạn → câu)
  export      : xuất TSV + XLSX (kèm sheet truy vết SUA_NGUON, HIEU_DINH, KHONG_DONG), kiểm định, báo cáo
  truy_vet    : kiểm mọi vế TSV lấy nguyên từ 03_text_sach (dóng hàng/hiệu đính không thêm, bớt, đổi chữ)

Chạy: python -m hvalign --help
"""

__version__ = "0.4.0"
