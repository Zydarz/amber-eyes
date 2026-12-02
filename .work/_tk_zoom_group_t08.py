# -*- coding: utf-8 -*-
"""Zoom vung noi dung (giua khung) cua mot nhom nen de soi mat H26 (chu AI).

usage: py -3 .work/_tk_zoom_group_t08.py <ten1> [ten2 ...]
"""
import os
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)

Y0, Y1 = 480, 1500          # vung noi dung chinh, bo vung chu da toi
CELL_W, CELL_H = 700, 661   # 1080x1020 -> 700x661


def main():
    names = sys.argv[1:]
    if not names:
        print("can truyen it nhat 1 ten nen")
        return
    ims = []
    for n in names:
        p = os.path.join(BG, n + ".png")
        if not os.path.exists(p):
            print("MISSING", n)
            continue
        with Image.open(p) as im:
            im = im.convert("RGB")
            c = im.crop((0, Y0, im.size[0], min(Y1, im.size[1])))
            c = c.resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
            d = ImageDraw.Draw(c)
            d.rectangle((0, 0, CELL_W - 1, CELL_H - 1), outline=(255, 90, 0), width=3)
            ims.append((n, c))
    if not ims:
        return
    cols = 2
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * CELL_W, rows * (CELL_H + 24)), (12, 12, 14))
    d = ImageDraw.Draw(sheet)
    for i, (n, c) in enumerate(ims):
        x = (i % cols) * CELL_W
        y = (i // cols) * (CELL_H + 24)
        d.text((x + 6, y + 6), n, fill=(255, 220, 120))
        sheet.paste(c, (x, y + 24))
    out = os.path.join(OUT, "zoom_%s.png" % ("_".join(names[:2])))
    sheet.save(out, "PNG")
    print("->", out, sheet.size)


if __name__ == "__main__":
    main()
