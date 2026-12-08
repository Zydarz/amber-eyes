#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zoom 10 anh nen 9:16 co bien do cuc bo cao nhat o goc duoi-phai -> soi mat tim chu AI ve."""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"
OUT.mkdir(exist_ok=True)

res = []
for p in sorted(BG.glob("jhtk_*.png")):
    im = Image.open(p).convert("L")
    w, h = im.size
    reg = np.asarray(im.crop((int(w * 0.70), int(h * 0.78), w, h))).astype(np.float32)
    res.append((float(np.abs(np.diff(reg, axis=1)).mean()), p.stem))

res.sort(reverse=True)
tiles = []
for e, name in res[:10]:
    im = Image.open(BG / (name + ".png")).convert("RGB")
    w, h = im.size
    crop = im.crop((int(w * 0.68), int(h * 0.76), w, h))
    crop = crop.resize((440, int(440 * crop.height / crop.width)), Image.LANCZOS)
    crop.save(OUT / f"{name}.png")
    tiles.append((name, crop))

# ghep 2 cot x 5 hang
cw = max(t.width for _, t in tiles)
ch = max(t.height for _, t in tiles)
sheet = Image.new("RGB", (cw * 2 + 30, (ch + 26) * 5 + 10), (18, 18, 20))
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, (name, t) in enumerate(tiles):
    cx = 10 + (i % 2) * (cw + 10)
    cy = 10 + (i // 2) * (ch + 26)
    d.text((cx, cy), name.replace("jhtk_", ""), fill=(230, 200, 120))
    sheet.paste(t, (cx, cy + 16))
sheet.save(OUT / "_sheet_top10.png")
print("sheet:", OUT / "_sheet_top10.png")
print("tung anh:", OUT)
