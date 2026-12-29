# -*- coding: utf-8 -*-
"""Ghep stills VI thanh cac to 24 anh (4 cot x 6 hang, o 512px) de soi mat."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[1]
lang = sys.argv[1] if len(sys.argv) > 1 else "vi"
d = {"vi": "video3_t55", "en": "video3_EN_t55", "ja": "video3_JA_t55"}[lang]
files = sorted((R / ".work" / d / "stills").glob("shot_*.png"),
               key=lambda p: [int(x) if x.isdigit() else x for x in p.stem.replace("shot_", "").split("-")])
cols, cell, per = 4, 512, 24
cellh = cell * 9 // 16 + 26
font = ImageFont.truetype("arial.ttf", 22)
out = R / ".work/_t55"; out.mkdir(exist_ok=True)
for s0 in range(0, len(files), per):
    chunk = files[s0:s0 + per]
    rows = (len(chunk) + cols - 1) // cols
    sh = Image.new("RGB", (cols * cell, rows * cellh), (0, 0, 0))
    dr = ImageDraw.Draw(sh)
    for i, f in enumerate(chunk):
        x, y = (i % cols) * cell, (i // cols) * cellh
        im = Image.open(f).convert("RGB").resize((cell, cell * 9 // 16))
        sh.paste(im, (x, y))
        dr.text((x + 6, y + cell * 9 // 16 + 3), f.stem[5:], fill="yellow", font=font)
    p = out / f"sheet_{lang}_{s0//per:02d}.png"
    sh.save(p)
    print(p.name, len(chunk))
print("total", len(files))
