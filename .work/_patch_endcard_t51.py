# -*- coding: utf-8 -*-
"""Thêm chữ thẻ kết (H12) vào shot cuối shots[_EN|_JA]_t51.json — map_shot_anh.py --shots không sinh phần này.
Mẫu = _patch_endcard_t35.py (Tập 51, 23/12/2026). Sao lưu vào .work/_cu/ trước khi ghi (L5).
"""
import json, shutil, sys, time
from pathlib import Path

W = Path(__file__).resolve().parent
EP = "51"
TXT = {"": (f"HỒ SƠ TẬP {EP} · ĐÃ ĐÓNG", "AMBER EYES · Phân tích tâm lý tội phạm qua những hồ sơ có thật"),
       "_EN": (f"CASE FILE {EP} · CONCLUDED", "AMBER EYES · True Crime Criminal Psychology Analysis"),
       "_JA": ("事件ファイル · 終結", "AMBER EYES · 実録の事件記録から読み解く犯罪心理学")}

BACKUP = W / "_cu" / f"t51_endcard_{time.strftime('%Y%m%d_%H%M%S')}"
BACKUP.mkdir(parents=True, exist_ok=True)

for suf, (a, b) in TXT.items():
    p = W / f"shots{suf}_t{EP}.json"
    if not p.exists():
        print("THIẾU", p.name)
        continue
    shutil.copy(p, BACKUP / p.name)
    d = json.load(open(p, encoding="utf-8"))
    s = d["shots"][-1]
    assert not s["sentences"], "shot cuối phải là thẻ kết"
    s["template"] = "T2"
    s["beat_text"] = "—"
    s["segments"] = [{"at_sentence": None,
                       "elems": ([["bold", a], ["ital", b]] if suf != "_JA"
                                  else [["ital", a], ["bold", f"第{EP}話"], ["ital", b]])}]
    json.dump(d, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print(p.name, "->", s["id"], "|", a)
print("sao lưu:", BACKUP)
