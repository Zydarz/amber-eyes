# -*- coding: utf-8 -*-
"""Kham pha Tap18: SPEC 3 ngon ngu + bg_jobs_tap18 + Danh_Sach_Anh_Tap18."""
import json
import os
import re
import sys
from collections import OrderedDict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"D:/TEST/Gax/amber-eyes"
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")


def rd(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


specs = {}
for tag, d in (("VI", "Tap18"), ("EN", "Tap18_EN"), ("JA", "Tap18_JA")):
    p = os.path.join(TIK, d, "SPEC_AUDIO_CLIP_TAP18.json")
    j = json.loads(rd(p))
    clips = j["clips"]
    print("=" * 70)
    print(tag, d, "clips:", list(clips.keys()))
    tk1 = clips["TK1"]
    print("  clip type:", type(tk1).__name__)
    if isinstance(tk1, dict):
        print("  clip keys:", list(tk1.keys())[:12])
        first = tk1.get("lines") or tk1.get("cau") or tk1.get("rows")
        print("  lines type:", type(first).__name__, "len", len(first) if first else 0)
        if first:
            print("  sample:", json.dumps(first[0], ensure_ascii=False)[:600])
    else:
        print("  sample:", json.dumps(tk1[0], ensure_ascii=False)[:600])
    specs[tag] = j

print()
print("=" * 70)
print("BG JOBS tap18")
for f in ("bg_jobs_tap18.json", "bg_jobs_tap18_new61.json"):
    p = os.path.join(ROOT, ".work", f)
    arr = json.loads(rd(p))
    names = [a.get("name") for a in arr]
    print("%-28s items=%d  unique_names=%d" % (f, len(arr), len(set(names))))
    print("   first:", names[:3], "... last:", names[-3:])

print()
print("=" * 70)
print("Danh_Sach_Anh_Tap18.md")
md = rd(os.path.join(ROOT, "02_SAN_XUAT", "Ho_So_Toi_Pham", "Tap18", "Danh_Sach_Anh_Tap18.md"))
print("len", len(md))
print(md[:1500])
