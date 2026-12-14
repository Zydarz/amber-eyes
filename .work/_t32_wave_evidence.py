#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bằng chứng H24: sóng badge phải ĐỔI HÌNH giữa 3 khung liên tiếp trong mp4.
Cắt vùng badge, ghép 3 ô, và đo khác biệt pixel giữa các khung."""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ROOT = Path("D:/TEST/Gax/amber-eyes")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
lang = sys.argv[1] if len(sys.argv) > 1 else "vi"
d = ROOT / f".work/_t32_frames_{lang}"
files = sorted(d.glob("wave_*.png"), key=lambda p: float(p.stem.split("_")[-1]))
if len(files) < 3:
    sys.exit("thiếu khung")

imgs = [Image.open(f).convert("RGB") for f in files[:3]]
# vùng badge vai: x 60–540, y 55–175 (theo khung 1920x1080)
box = (60, 55, 545, 180)
crops = [im.crop(box) for im in imgs]
diff12 = ImageChops.difference(crops[0], crops[1])
diff23 = ImageChops.difference(crops[1], crops[2])
import numpy as np
a12 = np.asarray(diff12, float)
a23 = np.asarray(diff23, float)
w, h = crops[0].size
print(f"[{lang}] khung: {[f.name for f in files[:3]]}")
print(f"  vùng badge {w}×{h} px")
print(f"  |khung1−khung2| trung bình {a12.mean():.2f} · max {a12.max():.0f} · "
      f"pixel khác >10: {(a12.max(axis=2) > 10).sum()}")
print(f"  |khung2−khung3| trung bình {a23.mean():.2f} · max {a23.max():.0f} · "
      f"pixel khác >10: {(a23.max(axis=2) > 10).sum()}")
sheet = Image.new("RGB", (w, h * 3 + 20), (16, 16, 16))
for i, c in enumerate(crops):
    sheet.paste(c, (0, i * (h + 10)))
d2 = ImageDraw.Draw(sheet)
for i, f in enumerate(files[:3]):
    d2.text((4, i * (h + 10) + h), f.name, fill=(255, 220, 120))
out = d / f"wave_evidence_{lang}.png"
sheet.save(out)
print(f"  -> {out}")
