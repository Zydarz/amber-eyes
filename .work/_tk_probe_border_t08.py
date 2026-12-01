# -*- coding: utf-8 -*-
"""Do vien/sang cua 27 anh nguon 16:9 Tap 08 (assets/bg/_raw/t8_*) de canh dung khi cat 9:16.

Canh "khung trang" (matsumoto_court_dossier) va "vach den" (letterbox) khac nhau:
  · vach den: hang/cot co max <= 30  -> bo bang content_box()
  · khung sang: hang/cot deu sac & sang (>200) o canh vien -> bo bang bien_trang()
"""
import glob
import os
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

RAW = r"D:/TEST/Gax/amber-eyes/assets/bg/_raw"


def vach_den(gray):
    h, w = gray.shape
    rows = np.where(gray.max(axis=1) > 30)[0]
    cols = np.where(gray.max(axis=0) > 30)[0]
    t = int(rows[0]) if len(rows) else 0
    b = int(rows[-1]) + 1 if len(rows) else h
    l = int(cols[0]) if len(cols) else 0
    r = int(cols[-1]) + 1 if len(cols) else w
    return t, b, l, r


def bien_trang(gray, thresh=200, tol=12):
    """Cat vien deu sang (khung trang) — chi lo cac hang/cot LIEN TUCH bien va deu sac."""
    h, w = gray.shape
    t, b, l, r = vach_den(gray)

    def row_bien(y):
        return gray[y].min() >= thresh and gray[y].max() - gray[y].min() <= tol

    def col_bien(x):
        return gray[:, x].min() >= thresh and gray[:, x].max() - gray[:, x].min() <= tol

    # canh tren
    while t < b - 1 and row_bien(t):
        t += 1
    # canh duoi
    while b > t + 1 and row_bien(b - 1):
        b -= 1
    # canh trai
    while l < r - 1 and col_bien(l):
        l += 1
    # canh phai
    while r > l + 1 and col_bien(r - 1):
        r -= 1
    return t, b, l, r


def main():
    names = sorted(os.path.basename(p) for p in glob.glob(os.path.join(RAW, "t8_*")))
    print("%-46s %12s %12s %10s" % ("file", "content_box", "trim_trang", "cat_thay"))
    for n in names:
        p = os.path.join(RAW, n)
        with Image.open(p) as im:
            g = np.asarray(im.convert("L"), dtype=np.uint8)
        t1, b1, l1, r1 = vach_den(g)
        t2, b2, l2, r2 = bien_trang(g)
        chg = (t1, b1, l1, r1) != (t2, b2, l2, r2)
        print("%-46s %12s %12s %10s" % (
            n, "%d,%d,%d,%d" % (t1, b1, l1, r1), "%d,%d,%d,%d" % (t2, b2, l2, r2),
            "CO" if chg else "-"))


if __name__ == "__main__":
    main()
