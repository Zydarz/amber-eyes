# -*- coding: utf-8 -*-
"""Montage cac nen FINAL trong assets/bg/tkjh_*.png de soi mat (H22: khong chu an)."""
import os
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(HERE, "..", "assets", "bg")
OUT = os.path.join(HERE, "qc_montage_jh_tk")

files = sorted(f for f in os.listdir(DST) if f.startswith("tkjh_") and f.endswith(".png"))
cols, cw, ch, lh = 5, 380, 675, 24
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * (ch + lh)), (12, 12, 14))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    with Image.open(os.path.join(DST, f)) as im:
        im = im.convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        x, y = (i % cols) * cw, (i // cols) * (ch + lh)
        sheet.paste(im, (x, y + lh))
        d.text((x + 5, y + 6), f.replace("tkjh_", "").replace(".png", ""), fill=(240, 240, 245))
sheet.save(os.path.join(OUT, "montage_final.png"))
print("-> montage_final.png", sheet.size, len(files), "anh")
