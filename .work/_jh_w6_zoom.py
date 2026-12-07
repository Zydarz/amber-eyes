#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi zoom 4x ban + phu cua tk6_06_founders_workshop moi (lan 3)."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

im = Image.open(BG / "jhtk_tk6_06_founders_workshop.png").convert("RGB")
regions = {
    "bench": (0, 1250, 1080, 1750),
    "left": (0, 1000, 460, 1500),
    "right": (700, 1150, 1080, 1500),
}
for tag, (x0, y0, x1, y1) in regions.items():
    crop = im.crop((x0, y0, x1, y1))
    f = max(2, min(6, int(1300 / crop.width)))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"W6_{tag}.png"
    big.save(out)
    print(out.name, big.size)
print("xong")
