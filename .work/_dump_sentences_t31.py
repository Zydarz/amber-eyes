#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""In ra các câu của tập 31 theo mã (dùng parse_kichban.py) — đọc kịch bản mới."""
import glob
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
spec = importlib.util.spec_from_file_location("pk", WORK / "parse_kichban.py")
pk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pk)

n = int(sys.argv[1]) if len(sys.argv) > 1 else 31
want = sys.argv[2] if len(sys.argv) > 2 else ""
fs = [f for f in glob.glob(str(ROOT / f"01_KICH_BAN/Ho_So_Toi_Pham/Tap{n:02d}/kichban_tap{n:02d}_*.md"))
      if not re.search(r"_cu|_EN|_JA|_KO|backup", f)]
f = sorted(fs)[-1]
print("FILE:", f)
els = pk.parse_file(f)
print("so element:", len(els))
for e in els:
    sents = e.get("sentences") or []
    ids = [s["id"] for s in sents]
    if want and not any(i.startswith(want) for i in ids):
        continue
    print(f"\n=== element act={e['act']} id={e.get('id')} | {len(sents)} cau ===")
    for s in sents:
        role = s.get("role") or ""
        print(f"  {s['id']:<10} [{role}] {s.get('text','')[:300]}")
