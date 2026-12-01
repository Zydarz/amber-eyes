# -*- coding: utf-8 -*-
"""Kiem tra vien cua 3 anh nguon Tap 08 can sinh lai (canh vien trang / vien den).

t8_matsumoto_court_dossier co khung trang ~45 px (theo Danh_Sach_Anh_Tap08.md).
Neu tai ANH THAM CHIEU co khung trang => MiniMax se ve lai khung trang tren nen 9:16
=> vi pham H26 (anh nen phai full-bleed, khong vien).
=> Phai cat vien TRUOC khi upload anh tham chieu.

usage: py -3 .work/_tk_probe_edge_t08.py
"""
import os
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

RAW = r"D:/TEST/Gax/amber-eyes/assets/bg/_raw"
NAMES = ["t8_matsumoto_court_dossier", "t8_buddhist_mandala_distortion", "t8_iron_gate_closing"]


def find(n):
    for e in (".jpg", ".png"):
        p = os.path.join(RAW, n + e)
        if os.path.exists(p):
            return p
    return None


def main():
    for n in NAMES:
        p = find(n)
        if not p:
            print("MISSING", n)
            continue
        with Image.open(p) as im:
            g = np.asarray(im.convert("L"), dtype=np.int16)
            rgb = np.asarray(im.convert("RGB"), dtype=np.int16)
        h, w = g.shape
        print("\n== %s  %dx%d ==" % (n, w, h))
        regions = [("top", g[0:60, :], rgb[0:60, :]),
                   ("bottom", g[-60:, :], rgb[-60:, :]),
                   ("left", g[:, 0:60], rgb[:, 0:60]),
                   ("right", g[:, -60:], rgb[:, -60:])]
        for label, arr, rgbarr in regions:
            m = rgbarr.reshape(-1, 3).mean(axis=0)
            print("   %-7s mean=%6.1f min=%3d max=%3d  RGB mean=(%5.1f,%5.1f,%5.1f)" % (
                label, arr.mean(), arr.min(), arr.max(), m[0], m[1], m[2]))


if __name__ == "__main__":
    main()
