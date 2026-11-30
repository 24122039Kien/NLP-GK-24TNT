"""Rút lại (ghi `xoa`) các quyết định `sua` không còn cần: chữ của cặp máy đã giống hệt chữ người sửa.

    python rut_thua.py HCB_12 Tai [--thu]

Dùng sau khi chuyển một chỗ sửa chữ từ bước hiệu đính lên Bước 5 (R14 `sua_nguon`, R15 `noi_dong` trong
config/works/<MA>.yaml, có truy vết): máy đọc text sạch đã sửa nên tự ra đúng cặp, quyết định cũ thành thừa.
Chỉ rút quyết định mà CẢ HAI vế giống hệt cặp máy (bỏ qua khoảng trắng); quyết định chia lại ranh giới vẫn giữ.
Quyết định không còn khớp cặp máy nào chỉ được rút khi chữ của nó đã có nguyên trong kết quả cuối.
Dòng `xoa` ghi vào tệp của người chạy lệnh, kèm lý do; lịch sử quyết định cũ vẫn còn trong tệp.
"""
import re
import sys

from hvalign import review
from hvalign.config import load_project

w, who = sys.argv[1], sys.argv[2]
dry = "--thu" in sys.argv
P = load_project()
nows = lambda s: re.sub(r"\s+", "", s)
machine = {review.key_of(m): m for m in review.machine_pairs(P, w)}
n = 0
for k, d in review.load_decisions(P, w).items():
    m = machine.get(k)
    if d["quyet_dinh"] != "sua" or not m:
        continue
    if nows(m["han"]) == nows(d["han_sua"]) and nows(m["viet"]) == nows(d["viet_sua"]):
        n += 1
        print(f"  rút: [{d['nguoi']}] {m['han'][:30]} | {d['ghi_chu'][:60]}")
        if not dry:
            review.save_decision(P, w, who, k, "xoa",
                                 note="không cần nữa: chữ đã sửa ở Bước 5 (sua_nguon/noi_dong, có truy vết), "
                                      "máy dóng ra đúng cặp này")
# Quyết định không còn khớp cặp máy nào (khong_khop): sửa nguồn làm đổi cách tách câu. Chỉ rút khi chữ của nó
# đã có nguyên trong kết quả cuối (máy tự dóng ra đúng); còn lại in ra để người xem và quyết định.
final = {(nows(p["han"]), nows(p["viet"])) for p in review.final_pairs(P, w)[0]}
for k, d in review.load_decisions(P, w).items():
    if k in machine:
        continue
    if d["quyet_dinh"] == "sua" and (nows(d["han_sua"]), nows(d["viet_sua"])) in final:
        n += 1
        print(f"  rút (không còn khớp, kết quả đã đúng): [{d['nguoi']}] {d['han_sua'][:30]}")
        if not dry:
            review.save_decision(P, w, who, k, "xoa",
                                 note="không cần nữa: sau khi sửa nguồn ở Bước 5, máy dóng ra đúng cặp này")
    else:
        print(f"  ? không còn khớp, cần xem tay: {d['quyet_dinh']} [{d['nguoi']}] {k[:60]} | {d['ghi_chu'][:50]}")
print(f"{w}: {'sẽ rút' if dry else 'đã rút'} {n} quyết định; thống kê {review.final_pairs(P, w)[1]}")
