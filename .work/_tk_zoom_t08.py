# -*- coding: utf-8 -*-
"""Zoom vao vung nghi ngai co chu de soi ky (H26: nen phai SACH CHU 100%).

usage: py -3 .work/_tk_zoom_t08.py <ten nen> [ten nen ...]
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
    names = sys.argv[1:]
    if not names:
        print("usage: py -3 .work/_tk_zoom_t08.py <ten nen> [...]")
        return
    for n in names:
        p = os.path.join(BG, n + ".png")
        if not os.path.exists(p):
            print("MISSING", p)
            continue
        with Image.open(p) as im:
            im = im.convert("RGB")
            w, h = im.size
            # 4 o: 1/3 tren - 1/3 duoi (vung dat chu) + giua + phai
            crops = {
                "top": (0, 0, w, h // 3),
                "mid": (0, h // 3, w, 2 * h // 3),
                "bot": (0, 2 * h // 3, w, h),
            }
            for k, box in crops.items():
                c = im.crop(box)
                c = c.resize((c.size[0], c.size[1]), Image.Resampling.LANCZOS)
                out = os.path.join(OUT, "%s_%s.png" % (n, k))
                c.save(out, "PNG")
                print("%-42s %-4s -> %s  %dx%d" % (n, k, out, c.size[0], c.size[1]))


if __name__ == "__main__":
    main()
