#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So sánh shot thẻ kết (shot cuối) của các tập + tính mức mờ đen ở total-2 s."""
import json
import sys
from pathlib import Path

W = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


for f in ["shots_t33.json", "shots_EN_t33.json", "shots_t34.json", "shots_EN_t34.json",
          "shots_JA_t34.json", "shots_t35.json", "shots_EN_t35.json", "shots_JA_t35.json",
          "shots_t32.json", "shots_t37.json"]:
    p = W / f
    if not p.exists():
        print(f"{f:22} MISSING")
        continue
    sh = json.loads(p.read_text(encoding="utf-8"))["shots"][-1]
    dur = sh["end"] - sh["start"]
    # build_video3.py:2336 — k = ease((t - start - 4.0)/3.0)
    k = ease((dur - 2.0 - 4.0) / 3.0)
    print(f"{f:22} shot={sh['id']} dai={dur:6.2f}s  cam={sh.get('camera')}  "
          f"mờ-đen tai total-2s: k={k:.3f} ({'ĐEN HẾT' if k >= 0.999 else 'còn thấy'})")
