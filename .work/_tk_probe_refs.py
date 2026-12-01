# -*- coding: utf-8 -*-
"""Soi vung nghi van chu tren cac anh tham chieu con lai cua Tap 08."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "tk_img_ref_t08")
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("tk08_iron_gate_closing", 0.00, 1.00),
    ("tk08_buddhist_mandala_distortion", 0.00, 1.00),
]

for name, a, b in TARGETS:
    p = os.path.join(REF, name + ".jpg")
    if not os.path.exists(p):
        print("MISSING", p)
        continue
    im = Image.open(p).convert("RGB")
    w, h = im.size
    crop = im.crop((0, int(h * a), w, int(h * b)))
    cw, ch = crop.size
    scale = 1400.0 / cw
    crop = crop.resize((1400, int(ch * scale)), Image.LANCZOS)
    dst = os.path.join(OUT, name + "_ref.png")
    crop.save(dst)
    print("saved", dst, crop.size)
