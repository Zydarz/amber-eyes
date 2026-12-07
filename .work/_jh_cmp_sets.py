#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So sanh cung mot vung giua 2 bo nen: jhtk_* (bo video) va tkjh_* (bo post-process 06/12)."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

CASES = [
    ("tk6_02_hourglass", (0, 1150, 520, 1700)),
    ("tk3_01_three_boxes", (250, 1250, 850, 1750)),
    ("tk4_02_singapore_datacenter", (900, 980, 1080, 1140)),
]

for stem, (x0, y0, x1, y1) in CASES:
    for pref in ("jhtk", "tkjh"):
        p = BG / f"{pref}_{stem}.png"
        if not p.exists():
            print("thieu", p.name)
            continue
        im = Image.open(p).convert("RGB")
        crop = im.crop((x0, y0, x1, y1))
        f = max(2, min(5, int(1100 / crop.width)))
        big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
        out = OUT / f"CMP_{pref}_{stem}.png"
        big.save(out)
        print(f"{pref}_{stem} -> {out.name} ({big.size[0]}x{big.size[1]})")
print("xong")
