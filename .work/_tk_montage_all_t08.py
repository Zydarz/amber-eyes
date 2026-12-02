# -*- coding: utf-8 -*-
"""Montage 27 nen doc Tap 08 theo thu tu clip (TK1 -> TK5) de soi mat H2/H19.

usage: py -3 .work/_tk_montage_all_t08.py
"""
import os
import re
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_montage_t08")
TIK = os.path.normpath(os.path.join(HERE, "..", "02_SAN_XUAT", "TIKTOK"))
MD = os.path.join(TIK, "Tap08", "KE_HOACH_CLIP_TAP08.md")

BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")


def order_from_md():
    txt = open(MD, encoding="utf-8").read()
    seen = []
    for t in BG_RE.findall(txt):
        if t not in seen:
            seen.append(t)
    return seen


def main():
    os.makedirs(OUT, exist_ok=True)
    names = order_from_md()
    files = [(n, os.path.join(BG, n + ".png")) for n in names]
    files = [(n, f) for n, f in files if os.path.exists(f)]
    miss = [n for n in names if not os.path.exists(os.path.join(BG, n + ".png"))]
    cols, cell_w, cell_h, label_h = 4, 360, 640, 22
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(files):
        with Image.open(f) as im:
            im = im.convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 5), n, fill=(235, 235, 240))
    out = os.path.join(OUT, "montage_tk08_all27.png")
    sheet.save(out, "PNG")
    print("so anh:", len(files), "->", out, sheet.size)
    if miss:
        print("THIEU (%d): %s" % (len(miss), ", ".join(miss)))


if __name__ == "__main__":
    main()
