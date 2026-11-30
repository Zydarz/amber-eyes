#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xem riêng Tập 01–09: bao nhiêu job có file (ảnh cũ tên không chuẩn)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
WORK = ROOT / ".work"

for ep in range(1, 10):
    f = WORK / f"bg_jobs_tap{ep:02d}.json"
    if not f.exists():
        print(f"Tap{ep:02d}: khong co bg_jobs")
        continue
    jobs = json.loads(f.read_text(encoding="utf-8"))
    ok = sum(1 for j in jobs if (BG / f"{j['name']}.png").exists())
    print(f"Tap{ep:02d}: {ok}/{len(jobs)} job co file · ten mau: {jobs[0]['name'][:60]}")
