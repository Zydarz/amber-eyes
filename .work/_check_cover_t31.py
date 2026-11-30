#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phủ câu của kịch bản tập 31: câu nào chưa có job ảnh nào liệt kê."""
import glob
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
spec = importlib.util.spec_from_file_location("pk", WORK / "parse_kichban.py")
pk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pk)

n = int(sys.argv[1]) if len(sys.argv) > 1 else 31
fs = [f for f in glob.glob(str(ROOT / f"01_KICH_BAN/Ho_So_Toi_Pham/Tap{n:02d}/kichban_tap{n:02d}_*.md"))
      if not re.search(r"_cu|_EN|_JA|_KO|backup", f)]
els = pk.parse_file(sorted(fs)[-1])

order, text, act = [], {}, {}
for e in els:
    for s in e.get("sentences") or []:
        order.append(s["id"]); text[s["id"]] = s; act[s["id"]] = e["act"]

jobs = json.loads((WORK / f"bg_jobs_tap{n:02d}.json").read_text(encoding="utf-8"))
cover = {}
for j in jobs:
    for c in re.split(r"[,;s]+", str(j.get("sentences", "") or "")):
        c = c.strip()
        if c in order:
            cover.setdefault(c, []).append(j["name"])

uncovered = [c for c in order if c not in cover]
multi = {c: v for c, v in cover.items() if len(v) > 1}
no_meta = [j["name"] for j in jobs if not j.get("sentences")]

print(f"tap {n}: {len(order)} cau · {len(jobs)} job · phu {len(order)-len(uncovered)}/{len(order)}")
print(f"job thieu metadata (act/sentences/desc): {len(no_meta)}")
for nm in no_meta:
    print("   -", nm)
print(f"cau bi job nhieu lan: {len(multi)}")
for c, v in multi.items():
    print(f"   - {c}: {v}")
print(f"CAU CHUA CO ANH: {len(uncovered)}")
for c in uncovered:
    print(f"   - {c} (act {act[c]}): {text[c].get('text','')[:220]}")

orphan = [j["name"] for j in jobs if j.get("sentences") and
          not any(c in cover for c in re.split(r"[,;s]+", str(j.get("sentences", ""))))]
print(f"job khong ghep duoc cau nao: {orphan}")
