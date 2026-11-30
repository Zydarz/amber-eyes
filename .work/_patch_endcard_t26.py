# -*- coding: utf-8 -*-
"""Thêm chữ thẻ kết (H12) vào shot cuối shots[_EN|_JA]_t26.json (map_shot_anh --shots không sinh phần này). Mẫu = _patch_endcard_t25.py."""
import json, shutil, sys
from pathlib import Path
W = Path(__file__).parent; EP = "26"
TXT = {"": (f"HỒ SƠ TẬP {EP} · ĐÃ ĐÓNG", "AMBER EYES · Phân tích tâm lý tội phạm qua những hồ sơ có thật"),
       "_EN": (f"CASE FILE {EP} · CONCLUDED", "AMBER EYES · True Crime Criminal Psychology Analysis"),
       "_JA": ("事件ファイル · 終結", "AMBER EYES · 実録の事件記録から読み解く犯罪心理学")}
for suf, (a, b) in ((k, v) for k, v in TXT.items() if k in (sys.argv[1:] or TXT)):
    p = W / f"shots{suf}_t{EP}.json"
    shutil.copy(p, W / "_cu" / f"shots{suf}_t{EP}_truoc_endcard_20261130.json")
    d = json.load(open(p, encoding="utf-8")); s = d["shots"][-1]
    assert not s["sentences"], "shot cuối phải là thẻ kết"
    s["template"] = "T2"; s["beat_text"] = "—"
    s["segments"] = [{"at_sentence": None, "elems": ([["bold", a], ["ital", b]] if suf != "_JA" else [["ital", a], ["bold", f"第{EP}話"], ["ital", b]])}]
    json.dump(d, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print(p.name, s["id"], a)
