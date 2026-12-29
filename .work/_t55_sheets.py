# -*- coding: utf-8 -*-
"""Cat montage ep55_stills_vi.jpg thanh cac to 32 anh (4 cot x 8 hang, o 384px) de soi mat."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[1]
mont = Image.open(R / ".work/qc_montage/ep55_stills_vi.jpg")
W, H = mont.size
cols, cell = 4, 384
cellh = cell * 9 // 16 + 22
per = cols * 8
total_rows = H // cellh
n = 194
out = R / ".work/_t55"; out.mkdir(exist_ok=True)
font = ImageFont.truetype("arial.ttf", 20)
idx = 0
sheet = 0
made = []
while idx < n:
    rows = min(8, (n - idx + cols - 1) // cols)
    sh = Image.new("RGB", (cols * cell, rows * cellh), (0, 0, 0))
    d = ImageDraw.Draw(sh)
    for r in range(rows):
        for c in range(cols):
            k = idx + r * cols + c
            if k >= n: break
            y0 = (k // cols) * cellh
            cell_im = mont.crop((c * cell, y0, (c + 1) * cell, y0 + cellh))
            sh.paste(cell_im, (c * cell, r * cellh))
    p = out / f"sheet_vi_{sheet:02d}.png"
    sh.save(p); made.append(p.name)
    idx += rows * cols; sheet += 1
print("\n".join(made))
