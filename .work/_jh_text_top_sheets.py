#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sheet soi mat nua TREN (0-55%) cua 64 anh nen, 4x4 moi sheet."""
import pathlib
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"
OUT.mkdir(exist_ok=True)

files = sorted(BG.glob("jhtk_*.png"))
TILE_W = 470
for s in range(4):
    batch = files[s * 16:(s + 1) * 16]
    if not batch:
        break
    cells = []
    for p in batch:
        im = Image.open(p).convert("RGB")
        w, h = im.size
        c = im.crop((0, 0, w, int(h * 0.55))).resize((TILE_W, int(TILE_W * 0.55)), Image.LANCZOS)
        cells.append((p.stem, c))
    ch = cells[0][1].height
    sheet = Image.new("RGB", (TILE_W * 4 + 30, (ch + 22) * 4 + 10), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    for i, (name, t) in enumerate(cells):
        cx = 10 + (i % 4) * (TILE_W + 6)
        cy = 10 + (i // 4) * (ch + 22)
        d.text((cx, cy), name.replace("jhtk_", "")[:38], fill=(235, 200, 110))
        sheet.paste(t, (cx, cy + 14))
    out = OUT / f"TOP_sheet{s + 1}.png"
    sheet.save(out)
    print(out)
print("xong")
