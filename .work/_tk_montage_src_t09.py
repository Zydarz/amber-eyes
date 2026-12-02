# -*- coding: utf-8 -*-
"""Montage 29 nen 16:9 GOC cua Tap 09 (assets/bg/_raw/t9_*) de soi mat truoc khi sinh 9:16.

Muc dich:
  · xac nhan nen nao co CHU AI san (se bi MiniMax copy sang nen 9:16) -> sinh thuan
  · xac nhan nen nao co vien den / vien trang (cat vien truoc khi upload)

usage: py -3 .work/_tk_montage_src_t09.py
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tk_src_t09 import PAIRS, RAW  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_src_montage_t09")

CELL_W, CELL_H, LABEL_H = 480, 270, 26


def main():
    os.makedirs(OUT, exist_ok=True)
    cols = 4
    files = []
    for name, ref in PAIRS:
        p = os.path.join(RAW, ref)
        if os.path.exists(p):
            files.append((name, ref, p))
        else:
            print("MISSING", ref)
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * CELL_W, rows * (CELL_H + LABEL_H)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (name, ref, p) in enumerate(files):
        with Image.open(p) as im:
            sz = im.size
            im = im.convert("RGB").resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
            x = (i % cols) * CELL_W
            y = (i // cols) * (CELL_H + LABEL_H)
            sheet.paste(im, (x, y + LABEL_H))
            d.text((x + 4, y + 4), "%s [%dx%d]" % (name.replace("tk09_", ""), sz[0], sz[1]),
                   fill=(235, 235, 240))
    out = os.path.join(OUT, "montage_src_t09_all29.png")
    sheet.save(out, "PNG")
    print("so anh:", len(files), "->", out, sheet.size)


if __name__ == "__main__":
    main()
