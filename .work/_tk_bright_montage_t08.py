# -*- coding: utf-8 -*-
"""Montage BAN TANG SANG de soi chu bi an trong anh noir (A11 #191).
Goc: gain 2.0 + contrast 1.15 — CHI dung de soi, KHONG sua file goc.

usage: py -3 .work/_tk_bright_montage_t08.py
"""
import os
import re
import sys

from PIL import Image, ImageDraw, ImageEnhance

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_montage_t08")
MD = os.path.normpath(os.path.join(HERE, "..", "02_SAN_XUAT", "TIKTOK", "Tap08",
                                   "KE_HOACH_CLIP_TAP08.md"))
BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")
GAIN, CONTRAST = 2.0, 1.15


def bright(im):
    im = im.convert("RGB")
    im = ImageEnhance.Brightness(im).enhance(GAIN)
    im = ImageEnhance.Contrast(im).enhance(CONTRAST)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    txt = open(MD, encoding="utf-8").read()
    names = []
    for t in BG_RE.findall(txt):
        if t not in names:
            names.append(t)
    files = [(n, os.path.join(BG, n + ".png")) for n in names]
    files = [(n, f) for n, f in files if os.path.exists(f)]
    cols, cell_w, cell_h, label_h = 4, 360, 640, 22
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(files):
        with Image.open(f) as im:
            im = bright(im).resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 5), n, fill=(255, 220, 120))
    out = os.path.join(OUT, "montage_tk08_bright.png")
    sheet.save(out, "PNG")
    print("so anh:", len(files), "->", out, sheet.size)


if __name__ == "__main__":
    main()
