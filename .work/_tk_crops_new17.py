# -*- coding: utf-8 -*-
"""Cat 5 vung ngoi nghi cua 17 nen moi, sang 2,2x, gop 1 anh de anh QC soi."""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")

JOBS = [
    ("tk15_b67_borderline_splitting_black_w", (0, 150, 600, 1150), "A_ bust marble"),
    ("tk15_jodi_arias_a3_06_gascan", (380, 450, 980, 1150), "B_ 3 nguoi cua moi"),
    ("tk15_jodi_arias_a4_10_mesa", (0, 0, 1080, 420), "C_ viet nho tren tuong"),
    ("tk15_slashed_car_tires_curbside", (0, 150, 760, 1150), "D_ nguoi ao sang"),
    ("tk15_trauma_bonding_push_pull_tangle", (0, 1150, 760, 1920), "E_ giay vo"),
]

CW, CH, COLS = 520, 640, 3


def main():
    cells = []
    for name, box, label in JOBS:
        p = os.path.join(BG, name + ".png")
        if not os.path.exists(p):
            print("THIEU", name)
            continue
        with Image.open(p) as im:
            reg = im.convert("RGB").crop(box)
            reg = reg.resize((CW, CH), Image.Resampling.LANCZOS)
            reg = reg.point(lambda v: min(255, int(v * 2.2)))
        cells.append((label, name, reg))
    rows = (len(cells) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CW, rows * (CH + 28)), (12, 12, 14))
    d = ImageDraw.Draw(sheet)
    for i, (label, name, reg) in enumerate(cells):
        x = (i % COLS) * CW
        y = (i // COLS) * (CH + 28)
        sheet.paste(reg, (x, y + 28))
        d.text((x + 4, y + 8), "%s  %s" % (label, name[:40]), fill=(240, 240, 245))
    out = os.path.join(HERE, "_tk15_new17_crops.jpg")
    sheet.save(out, "JPEG", quality=92)
    print("->", out, sheet.size, len(cells))


if __name__ == "__main__":
    main()
