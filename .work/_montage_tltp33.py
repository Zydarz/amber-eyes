#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Montage soi mắt ảnh nền tltp33_* — chia tờ 24 ảnh (6 cột x 4 hàng), cell 400px."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "qc_montage_tltp33"
OUT.mkdir(parents=True, exist_ok=True)

files = sorted(BG.glob("tltp33_*.png"))
cols, cell, pad = 6, 400, 4
ch = int(cell * 9 / 16)
try:
    font = ImageFont.truetype("arial.ttf", 22)
except Exception:
    font = ImageFont.load_default()
lab = 30
per = 24
sheets = []
for si in range(0, len(files), per):
    chunk = files[si:si + per]
    rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (cell + pad) + pad, rows * (ch + lab + pad) + pad), (10, 10, 12))
    dr = ImageDraw.Draw(sheet)
    for i, p in enumerate(chunk):
        r, c = divmod(i, cols)
        x = pad + c * (cell + pad)
        y = pad + r * (ch + lab + pad)
        try:
            im = Image.open(p).convert("RGB").resize((cell, ch), Image.Resampling.LANCZOS)
            sheet.paste(im, (x, y + lab))
        except Exception as ex:
            dr.text((x + 4, y + lab + 4), f"ERR {ex}", fill=(255, 80, 80), font=font)
        dr.text((x + 4, y + 3), p.stem, fill=(240, 240, 240), font=font)
    outp = OUT / f"sheet_{si // per + 1:02d}.jpg"
    sheet.save(outp, quality=88)
    sheets.append(str(outp))
    print(outp, sheet.size, len(chunk))
print("files", len(files), "sheets", len(sheets))
