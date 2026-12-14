# -*- coding: utf-8 -*-
"""Montage xem nhanh 17 nen moi sinh (sang 2,0x) de soi mat/chu."""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
sys.path.insert(0, HERE)
from _tk_src_t15 import PAIRS  # noqa: E402

OLD = [
    "tk15_b03_washing_machine_running_dark", "tk15_b25_darryl_brewer_garage_gas_can",
    "tk15_b54_jodi_arias_a5_08_arizona", "tk15_b62_jodi_arias_a2_02_photographs",
    "tk15_cancun_plane_tickets_unopened_mail", "tk15_darryl_brewer_garage_gas_cans",
    "tk15_interstate_highway_gas_stop_midnight", "tk15_jodi_arias_a1_07_interrogation",
    "tk15_jodi_arias_a1_08_mesa", "tk15_jodi_arias_a1_09_arizona",
    "tk15_jodi_arias_a1_11_camera", "tk15_jodi_arias_a2_03_mirror",
    "tk15_jodi_arias_a2_04_interrogation", "tk15_jodi_arias_a2_05_mesa",
    "tk15_jodi_arias_a2_07_desert", "tk15_jodi_arias_a2_10_bpd",
    "tk15_jodi_arias_a2_11_abandonment",
]

CELL_W, CELL_H, LABEL_H, COLS = 384, 683, 26, 4


def bright(im, f=2.0):
    a = np.asarray(im, dtype=np.float32)
    return Image.fromarray(np.clip(a * f, 0, 255).astype(np.uint8))


def main():
    new = [n for n, _ in PAIRS if n not in OLD and os.path.exists(os.path.join(BG, n + ".png"))]
    rows = (len(new) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL_W, rows * (CELL_H + LABEL_H)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(new):
        with Image.open(os.path.join(BG, n + ".png")) as im:
            im = bright(im.convert("RGB")).resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
        x = (i % COLS) * CELL_W
        y = (i // COLS) * (CELL_H + LABEL_H)
        sheet.paste(im, (x, y + LABEL_H))
        d.text((x + 4, y + 6), n, fill=(235, 235, 240))
    out = os.path.join(HERE, "_prev_new17.jpg")
    sheet.save(out, "JPEG", quality=90)
    print("->", out, sheet.size, len(new))
    for i, n in enumerate(new):
        print(i, n)


if __name__ == "__main__":
    main()
