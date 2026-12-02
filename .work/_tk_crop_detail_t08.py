# -*- coding: utf-8 -*-
"""Cat vung ngh van chu cu the trong 1 nen (dung de soi ky H26).

usage: py -3 .work/_tk_crop_detail_t08.py <ten> <x0> <y0> <x1> <y1> [out_name]
"""
import os
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)

name = sys.argv[1]
x0, y0, x1, y1 = (int(v) for v in sys.argv[2:6])
tag = sys.argv[6] if len(sys.argv) > 6 else "detail"
bright = len(sys.argv) > 7 and sys.argv[7].upper().startswith("B")

p = os.path.join(BG, name + ".png")
with Image.open(p) as im:
    im = im.convert("RGB")
    print("full size", im.size)
    c = im.crop((x0, y0, x1, y1))
    if bright:
        from PIL import ImageEnhance
        c = ImageEnhance.Brightness(c).enhance(2.0)
        c = ImageEnhance.Contrast(c).enhance(1.15)
        c.save(os.path.join(OUT, "%s_%s_BRIGHT.png" % (tag, name)), "PNG")
    w, h = c.size
    s = 1300.0 / w
    c = c.resize((1300, int(h * s)), Image.Resampling.LANCZOS)
    dst = os.path.join(OUT, "%s_%s.png" % (tag, name))
    c.save(dst, "PNG")
    print("->", dst, c.size)
