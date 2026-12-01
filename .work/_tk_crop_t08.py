# -*- coding: utf-8 -*-
"""Cat vung ngu nghi theo toa do (thuoc tinh) de soi chu AI (H26).

usage: py -3 .work/_tk_crop_t08.py <ten nen> <x0> <y0> <x1> <y1> [ten nen ...]
"""
import os
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)


def main():
    args = sys.argv[1:]
    if len(args) < 5:
        print("usage: py -3 .work/_tk_crop_t08.py <ten nen> <x0> <y0> <x1> <y1> [...]")
        return
    name = args[0]
    box = tuple(int(v) for v in args[1:5])
    p = os.path.join(BG, name + ".png")
    with Image.open(p) as im:
        c = im.convert("RGB").crop(box)
        out = os.path.join(OUT, "%s_crop.png" % name)
        c = c.resize((c.size[0] * 2, c.size[1] * 2), Image.Resampling.LANCZOS)
        c.save(out, "PNG")
        print("%s -> %s %dx%d" % (name, out, c.size[0], c.size[1]))


if __name__ == "__main__":
    main()
