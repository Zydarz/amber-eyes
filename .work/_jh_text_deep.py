#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zoom cuc bo 4 anh nen co nét chu giá de kiem tra H26 (anh nen phai sach chu 100%)."""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

TARGETS = {
    "jhtk_tk6_06_founders_workshop": (0.30, 0.52, 0.92, 0.92),
    "jhtk_tk8_07_house_window": (0.00, 0.62, 0.62, 0.86),
    "jhtk_tk7_04_tv_camera": (0.36, 0.50, 1.00, 0.80),
    "jhtk_tk4_04_balance_scale": (0.00, 0.60, 0.60, 0.86),
}

for name, (x0, y0, x1, y1) in TARGETS.items():
    p = BG / (name + ".png")
    if not p.exists():
        print("thieu", name)
        continue
    im = Image.open(p).convert("RGB")
    w, h = im.size
    crop = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    big = crop.resize((1000, int(1000 * crop.height / crop.width)), Image.LANCZOS)
    out = OUT / f"DEEP_{name}.png"
    big.save(out)
    a = np.asarray(big.convert("L")).astype(np.float32)
    print(f"{name}: {out.name}  kich thuoc {big.size}")
print("xong")
