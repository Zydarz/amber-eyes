# -*- coding: utf-8 -*-
"""Zoom vung bang keo cu anh tham chieu tk08_weapons_of_mass_destruction de kiem tra vet chu."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "qc_zoom_t08")
os.makedirs(OUT, exist_ok=True)

p = os.path.join(HERE, "tk_img_ref_t08", "tk08_weapons_of_mass_destruction.jpg")
im = Image.open(p).convert("RGB")
w, h = im.size
print("size", w, h)

box = (0, int(h * 0.40), w, int(h * 0.88))
crop = im.crop(box)
cw, ch = crop.size
scale = 1400.0 / cw
crop = crop.resize((1400, int(ch * scale)), Image.LANCZOS)
dst = os.path.join(OUT, "weapons_ref_table.png")
crop.save(dst)
print("saved", dst, crop.size)
