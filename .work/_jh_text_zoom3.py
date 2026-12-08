#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi zoom vung ngo nho phat hien o nua TREN 64 anh."""
import pathlib
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

TARGETS = {
    "jhtk_tk5_07_endcard": (30, 60, 430, 900),        # bia treo co net chu?
    "jhtk_tk6_07_kitchen_parent": (640, 900, 960, 1180),  # bai nho tren ke
    "jhtk_tk4_08_train_phone": (0, 850, 420, 1300),   # bia nho tren tuong
    "jhtk_tk5_01_vault_keyhole": (0, 350, 1080, 1056),  # vong hoa van tren cua
    "jhtk_tk5_02_newspaper_kiosk": (0, 560, 620, 1056),  # bao tin
    "jhtk_tk5_05_boxes_touching": (80, 880, 1000, 1056),  # chu tren hop
}

for name, (x0, y0, x1, y1) in TARGETS.items():
    p = BG / (name + ".png")
    if not p.exists():
        print("thieu", name)
        continue
    im = Image.open(p).convert("RGB")
    crop = im.crop((x0, y0, x1, y1))
    f = max(2, min(9, int(1300 / crop.width)))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"Z3_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]}) f={f}")
print("xong")
