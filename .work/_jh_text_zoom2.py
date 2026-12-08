#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi muc do zoom 4x cac vung ngo nho cua 7 anh nen can kiem tra H26."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

# (ten, x0, y0, x1, y1) trong toa do pixel anh goc 1080x1920
TARGETS = {
    "jhtk_tk2_01_penthouse_window": (380, 1060, 780, 1320),   # context: man hinh / toa nha?
    "jhtk_tk8_04_storm_capitol": (470, 620, 700, 740),        # vet gi tren mai dome
    "jhtk_tk8_10_endcard": (860, 1170, 1010, 1300),          # so "8" tren giay
    "jhtk_tk4_05_two_over_blueprints": (280, 820, 700, 1200),  # ban ve ky thuat
    "jhtk_tk3_01_three_boxes": (330, 1330, 760, 1650),       # giay co chu viet
    "jhtk_tk6_02_hourglass": (0, 1250, 420, 1620),           # giay duoi trai
    "jhtk_tk6_06_founders_workshop": (600, 80, 1010, 480),    # bang dieu khien may
}

for name, (x0, y0, x1, y1) in TARGETS.items():
    p = BG / (name + ".png")
    if not p.exists():
        print("thieu", name)
        continue
    im = Image.open(p).convert("RGB")
    crop = im.crop((x0, y0, x1, y1))
    f = max(2, int(1400 / crop.width))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"Z2_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]}) f={f}")
print("xong")
