#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xem cac truong cua provenance cho anh 9:16 TikTok JH (jhtk_*) va so sanh 16:9 (jh_*)."""
import json
import pathlib

import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "provenance.json").read_text(encoding="utf-8"))
items = d if isinstance(d, list) else d.get("items", [])

n = [i for i in items if "jhtk_" in str(i.get("file", ""))]
print("so dong jhtk_ (9:16):", len(n))
if n:
    i = n[0]
    for k in ["file", "loai", "cong_cu", "ngay", "seed", "nguon_anh_tham_chieu",
              "kich_thuoc_goc", "dieu_khoan", "kiem_tra_thuong_mai", "ghi_chu"]:
        v = i.get(k, "<THIEU>")
        if isinstance(v, str) and len(v) > 260:
            v = v[:260] + "..."
        print(f"  {k}: {v}")

print()
print("--- so sanh 2 dong 16:9 (jh_*) ---")
m = [x for x in items if str(x.get("file", "")).startswith("assets/bg/jh_")][:2]
for x in m:
    print("---", x.get("file"))
    for k in ["dieu_khoan", "kiem_tra_thuong_mai", "ghi_chu"]:
        print(f"  {k}: {str(x.get(k, '<THIEU>'))[:240]}")

print()
print("--- thong ke gia tri 'kiem tra thuong mai' tren toan bo 9730 dong ---")
vals = {}
for x in items:
    v = str(x.get("kiem_tra_thuong_mai", "<THIEU>"))[:60]
    vals[v] = vals.get(v, 0) + 1
for k, c in sorted(vals.items(), key=lambda kv: -kv[1])[:10]:
    print(f"  {c:>6} x  {k}")
