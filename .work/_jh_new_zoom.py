#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi zoom gia/paper tren ban cua tk6_06_founders_workshop moi + kiem tra 4 anh moi con lai."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

TARGETS = {
    "jhtk_tk6_06_founders_workshop": (150, 1180, 700, 1720),
    "jhtk_tk2_01_penthouse_window": (600, 900, 1080, 1400),
    "jhtk_tk4_02_singapore_datacenter": (100, 700, 700, 1250),
    "jhtk_tk6_02_hourglass": (150, 1150, 950, 1500),
}

for name, (x0, y0, x1, y1) in TARGETS.items():
    im = Image.open(BG / f"{name}.png").convert("RGB")
    crop = im.crop((x0, y0, x1, y1))
    f = max(2, min(6, int(1200 / crop.width)))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"V2_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]})")
print("xong")
