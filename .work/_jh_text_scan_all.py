#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quet 64 anh nen 9:16 tim KY TU AI (glyph gia) bang heuristic:
- pixel sang mau amber/ky tu tren nen toi
- nhom sang nho, kich thuoc nho (glyph), xep thanh hang
Output: sheet zoom 4x4 cho 64 anh (16/ sheet) de soi mat.
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"
OUT.mkdir(exist_ok=True)

files = sorted(BG.glob("jhtk_*.png"))
scores = {}
for p in files:
    im = Image.open(p).convert("RGB")
    w, h = im.size
    a = np.asarray(im).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # mau ky tu: sang, am (r>g>b), khac nhau deu la mau nen teal
    amber = (r > 120) & (r - b > 40) & (g > b)
    # loai vung goc tren-phai (logo) va vien
    mask = np.zeros_like(amber)
    mask[int(h * 0.05):int(h * 0.97), int(w * 0.03):int(w * 0.97)] = True
    amber = amber & mask
    frac = float(amber.mean())
    # so pixel amber rat sang (net chu)
    bright = amber & (r > 165)
    scores[p.stem] = (frac, float(bright.mean()))

ranked = sorted(scores.items(), key=lambda kv: -(kv[1][0] * 100 + kv[1][1] * 1000))
print("=== xep hang theo mau amber (ung vien chu AI) ===")
for n, (f, b) in ranked[:18]:
    print(f"  {n:46} amber={f * 100:5.3f}%  sang={b * 100:5.3f}%")

print()
print("=== sheet zoom 4x4 toan bo 64 anh (vung duoi 45%) ===")
TILE_W = 470
for s in range(4):
    batch = files[s * 16:(s + 1) * 16]
    if not batch:
        break
    cells = []
    for p in batch:
        im = Image.open(p).convert("RGB")
        w, h = im.size
        c = im.crop((0, int(h * 0.55), w, h)).resize((TILE_W, int(TILE_W * 0.45)), Image.LANCZOS)
        cells.append((p.stem, c))
    ch = cells[0][1].height
    sheet = Image.new("RGB", (TILE_W * 4 + 30, (ch + 22) * 4 + 10), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    for i, (name, t) in enumerate(cells):
        cx = 10 + (i % 4) * (TILE_W + 6)
        cy = 10 + (i // 4) * (ch + 22)
        d.text((cx, cy), name.replace("jhtk_", "")[:38], fill=(235, 200, 110))
        sheet.paste(t, (cx, cy + 14))
    out = OUT / f"ALL_sheet{s + 1}.png"
    sheet.save(out)
    print(" ", out)
