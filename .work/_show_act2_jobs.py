#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xem chi tiết các job rủi ro của t31 (act 2) + file tương ứng."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
jobs = json.loads((ROOT / ".work" / "bg_jobs_tap31.json").read_text(encoding="utf-8"))

for x in jobs:
    nm = x["name"]
    if any(k in nm for k in ("a2_07b", "a2_08b", "a2_10c", "a2_09", "a2_10_", "a2_10b")):
        p = BG / f"{nm}.png"
        kb = p.stat().st_size // 1024 if p.exists() else "-"
        print(f"{nm}\n   file: {p.exists()} {kb} KB")
        print(f"   keys: {list(x.keys())}")
        print(f"   act={x.get('act')} sentences={x.get('sentences')}")
        print(f"   desc={x.get('desc')}")
        print(f"   prompt={x.get('prompt')}")
        print()
