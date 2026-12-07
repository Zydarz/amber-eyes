#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi chu H26 vao provenance cho 5 nen sinh lai 07/12/2026 (L7/L6)."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "provenance.json"

TARGETS = [
    "assets/bg/jhtk_tk2_01_penthouse_window.png",
    "assets/bg/jhtk_tk3_01_three_boxes.png",
    "assets/bg/jhtk_tk4_02_singapore_datacenter.png",
    "assets/bg/jhtk_tk6_02_hourglass.png",
    "assets/bg/jhtk_tk6_06_founders_workshop.png",
]
NOTE = ("TINH LAI 07/12/2026: ban dau co chu gia (vi pham H26 - khung hinh phai sach chu 100%). "
        "Da sua prompt o .work/jh_bg_plan.py (bo tu kich hoat chu: city/skyline/desk/paper/circuit board), "
        "sinh lai bang Cloudflare Workers AI FLUX.1-schnell, va SOI ZOOM 3-6x toan anh - khong con chu. "
        "Backup ban cu: .work/_cu/jhtk_h26_20261207_1212/")

prov = json.loads(PROV.read_text(encoding="utf-8"))
items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
n = 0
for it in items:
    if it.get("file") in TARGETS:
        it["ghi_chu"] = NOTE
        it["kiem_tra_thuong_mai"] = ("chua kiem - da soi mat H2/H19/H20 va H26 (khong chu) 07/12/2026; "
                                     "van con phai doi chieu dieu khoan thuong mai Cloudflare Workers AI")
        n += 1
if isinstance(prov, list):
    out = items
else:
    out = prov
    for k in ("tai_san", "items"):
        if k in out:
            out[k] = items
PROV.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("cap nhat %d dong provenance" % n)
