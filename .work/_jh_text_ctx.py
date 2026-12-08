#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xac minh lai 3 anh nghi ngo chu gia voi vung rong (de phan biet
'chu gia' voi 'soi/tho/den cua phong' - phong o gay ra mau chu nho)."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

TARGETS = {
    "jhtk_tk2_01_penthouse_window": (0, 850, 1080, 1500),
    "jhtk_tk3_01_three_boxes": (250, 1250, 850, 1750),
    "jhtk_tk6_02_hourglass": (0, 1150, 520, 1700),
}

for name, (x0, y0, x1, y1) in TARGETS.items():
    im = Image.open(BG / f"{name}.png").convert("RGB")
    crop = im.crop((x0, y0, x1, y1))
    f = max(2, min(5, int(1200 / crop.width)))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"CTX_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]}) f={f}")
print("xong")
