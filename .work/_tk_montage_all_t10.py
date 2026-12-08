# -*- coding: utf-8 -*-
"""Montage 28 nen doc Tap 10 theo thu tu clip (TK1 -> TK6) + ban tang sang 2.0x de soi chu an.

usage: py -3 .work/_tk_montage_all_t10.py
"""
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_montage_t10")
TIK = os.path.normpath(os.path.join(HERE, "..", "02_SAN_XUAT", "TIKTOK"))
MD = os.path.join(TIK, "Tap10", "KE_HOACH_CLIP_TAP10.md")

BG_RE = re.compile(r"`(t10_[a-z0-9_]+)`")


def order_from_md():
    txt = open(MD, encoding="utf-8").read()
    seen = []
    for t in BG_RE.findall(txt):
        n = "tk10_" + t[4:]  # t10_ -> 4 ky tu
        if n not in seen:
            seen.append(n)
    return seen


def bright(im, factor=2.0):
    a = np.asarray(im, dtype=np.float32)
    a = np.clip(a * factor, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def build(files, names, out_path, enhancer=None):
    cols, cell_w, cell_h, label_h = 4, 360, 640, 22
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(zip(names, files)):
        with Image.open(f) as im:
            im = im.convert("RGB")
            if enhancer is not None:
                im = enhancer(im)
            im = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 5), n, fill=(235, 235, 240))
    sheet.save(out_path, "PNG")
    print("->", out_path, sheet.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    names = order_from_md()
    files, keep = [], []
    for n in names:
        p = os.path.join(BG, n + ".png")
        if os.path.exists(p):
            files.append(p)
            keep.append(n)
        else:
            print("THIEU", n)
    if not files:
        raise SystemExit("khong co nen 9:16 Tap 10 trong %s" % BG)
    build(files, keep, os.path.join(OUT, "montage_tk10_all28.png"))
    build(files, keep, os.path.join(OUT, "montage_tk10_bright.png"),
          enhancer=lambda im: bright(im, 2.0))
    print("so anh:", len(files))


if __name__ == "__main__":
    main()
