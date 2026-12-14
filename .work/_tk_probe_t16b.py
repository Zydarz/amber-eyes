# -*- coding: utf-8 -*-
"""In toan bo 83 job cua bg_jobs_tap16.json + kiem tra cau truc SPEC json."""
import io
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = r"D:/TEST/Gax/amber-eyes"

jobs = json.loads(io.open(ROOT + "/.work/bg_jobs_tap16.json", encoding="utf-8-sig").read())
for j in jobs:
    print("%-46s act%s  %-14s" % (j["name"], j.get("act"), j.get("sentences")))

sp = json.loads(io.open(ROOT + "/02_SAN_XUAT/TIKTOK/Tap16/SPEC_AUDIO_CLIP_TAP16.json", encoding="utf-8-sig").read())
print("\nSPEC top-level type:", type(sp))
if isinstance(sp, dict):
    print("keys:", list(sp.keys())[:30])
    for k in list(sp.keys())[:4]:
        v = sp[k]
        print("  ", k, type(v), (len(v) if hasattr(v, "__len__") else v))
    # find first list of dicts
    for k, v in sp.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            print("\nLIST '%s' item0 keys: %s" % (k, list(v[0].keys())))
            print(json.dumps(v[0], ensure_ascii=False, indent=1)[:900])
            break
elif isinstance(sp, list):
    print("item0 keys:", list(sp[0].keys()))
    print(json.dumps(sp[0], ensure_ascii=False, indent=1)[:900])
