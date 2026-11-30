"""Điền lý do cho các quyết định `sua` (chia lại ranh giới) chưa có ghi chú, lấy từ tệp khúc đã tạo ra chúng.

    python ghi_ly_do.py HCB_14 [--thu]

Với mỗi tệp Docs/kiem_tra_toan_bo/khuc/<MA>/q<quyển>*.txt có dòng "# ly_do: …" (hoặc dòng '#' đầu tiên):
quyết định `sua` cùng quyển, chưa có ghi chú, mà vế Hán (và vế Việt nếu khúc có VB/V) GIỐNG HỆT một cặp mới
của khúc (bỏ qua khoảng trắng) thì được ghi lại với lý do đó. Dòng mới ghi vào tệp của chính người đã ra
quyết định, cùng nội dung, chỉ thêm ghi chú (quyết định mới nhất thắng); lịch sử cũ vẫn giữ.
Cuối cùng in các quyết định còn thiếu lý do để ghi tay (hd.py … sua "lý do" …).
"""
import re
import sys
from pathlib import Path

from hvalign import review
from hvalign.config import load_project, norm_vol

w = sys.argv[1]
dry = "--thu" in sys.argv
P = load_project()
nows = lambda s: re.sub(r"\s+", "", s)


def khuc_pairs(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    notes = [l.lstrip()[1:].strip() for l in lines if l.lstrip().startswith("#")]
    note = next((n[6:].strip() for n in notes if n.startswith("ly_do:")), notes[0] if notes else "")
    hs, vs, pairs, cur = None, None, [], {}
    for l in lines:
        if l.startswith("HB:"):
            hs = [x for x in l[3:].split("|")]
        elif l.startswith("VB:"):
            vs = [x for x in l[3:].split("|")]
        elif l[:2] in ("H:", "V:"):
            cur[l[0]] = l[2:].strip()
            if l[0] == "V":
                pairs.append((cur["H"], cur["V"]))
                cur = {}
    if hs is not None:
        pairs = [(h, vs[i] if vs else None) for i, h in enumerate(hs)]
    return note, [(nows(h), nows(v) if v is not None else None) for h, v in pairs]


machine = {review.key_of(m): m for m in review.machine_pairs(P, w)}
todo = {k: d for k, d in review.load_decisions(P, w).items() if d["quyet_dinh"] == "sua" and not d["ghi_chu"]}
done = {}
for f in sorted((P.root / "Docs" / "kiem_tra_toan_bo" / "khuc" / w).glob("q*.txt")):
    vol = norm_vol(re.match(r"q(\d+)", f.stem).group(1))
    note, pairs = khuc_pairs(f)
    if not note:
        print(f"  ! {f.name}: không có dòng lý do – bỏ qua")
        continue
    n = 0
    for k, d in todo.items():
        if k in done or str(machine[k]["vol"]) != vol:
            continue
        h, v = nows(d["han_sua"]), nows(d["viet_sua"])
        if any(h == ph and (pv is None or v == pv) for ph, pv in pairs):
            done[k] = note
            n += 1
            if not dry:
                review.save_decision(P, w, d["nguoi"], k, "sua", han=d["han_sua"], viet=d["viet_sua"], note=note)
    print(f"  {f.name}: {n} quyết định nhận lý do")
left = [k for k in todo if k not in done]
print(f"{w}: {'sẽ ghi' if dry else 'đã ghi'} lý do cho {len(done)}/{len(todo)} quyết định sua chưa có ghi chú; "
      f"còn {len(left)}:")
final = review.final_pairs(P, w)[0]
idx = {p["khoa"]: i for i, p in enumerate(final, start=1)}
for k in left:
    print(f"    #{idx.get(k)} q{machine[k]['vol']} {todo[k]['nguoi']}: {todo[k]['han_sua'][:40]}")
