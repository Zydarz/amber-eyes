# -*- coding: utf-8 -*-
"""Crop vung co kha nang chu trong anh nguon 16:9 (de biet AI lay chu tu tham chieu?).

usage: py -3 .work/_tk_crop_raw_t08.py <ten raw> <x0> <y0> <x1> <y1> [ten raw ...]
"""
import os
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.normpath(os.path.join(HERE, "..", "assets", "bg", "_raw"))
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)


def find(name):
    for ext in (".jpg", ".png"):
        p = os.path.join(RAW, name + ext)
        if os.path.exists(p):
            return p
    return None


def main():
    args = sys.argv[1:]
    if len(args) < 5:
        print("usage: py -3 .work/_tk_crop_raw_t08.py <ten raw> <x0> <y0> <x1> <y1> [...]")
        return
    name = args[0]
    box = tuple(int(v) for v in args[1:5])
    p = find(name)
    if not p:
        print("MISSING", name)
        return
    with Image.open(p) as im:
        c = im.convert("RGB").crop(box)
        c = c.resize((c.size[0] * 2, c.size[1] * 2), Image.Resampling.LANCZOS)
        out = os.path.join(OUT, "%s_raw_crop.png" % name)
        c.save(out, "PNG")
        print("%s -> %s %dx%d" % (name, out, c.size[0], c.size[1]))


if __name__ == "__main__":
    main()
