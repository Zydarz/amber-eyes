# -*- coding: utf-8 -*-
"""Xem truoc 5 nen Cloudflare (vuong 1024x1024) sau khi canh 9:16 + hau ky noir
   DUNG CHUNG ham voi _tk_postprocess_t10.py -> ket qua y het file ban giao.

usage: py -3 .work/_tk_cf_preview_t10.py
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _tk_postprocess_t10 import (  # noqa: E402
    DST, ROOT, crop_9x16, darken_bands_strict, noir_grade, vignette_grain,
)

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tk_cf_raw_t10")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tk_cf_preview_t10")
W, H = 1080, 1920

os.makedirs(OUT, exist_ok=True)
for name in sorted(os.listdir(SRC)):
    if not name.startswith("tk10_") or not name.endswith(".png"):
        continue
    src = os.path.join(SRC, name)
    with Image.open(src) as im:
        base = im.size
        im = im.convert("RGB")
        im = crop_9x16(im)
        if im.size != (W, H):
            im = im.resize((W, H), Image.Resampling.LANCZOS)
        im = noir_grade(im)
        im = vignette_grain(im)
        im, depth, hook, sub, streak = darken_bands_strict(im)
        dst = os.path.join(OUT, name)
        im.save(dst, "PNG", optimize=True)
        print("%-46s %s -> %dx%d  depth=%.2f hook=%.1f sub=%.1f streak=%.2f  %dKB" % (
            name, base, im.size[0], im.size[1], depth, hook, sub, streak,
            os.path.getsize(dst) // 1024))
print("thu muc xem truoc: %s" % OUT)
print("(thu muc ban giao that: %s)" % DST)
