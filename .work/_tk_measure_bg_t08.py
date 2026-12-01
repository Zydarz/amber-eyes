# -*- coding: utf-8 -*-
"""Do + montage 27 nen doc 9:16 Tap 08 (assets/bg/tk08_*.png).

Do 3 chi so moi anh (giong bo tk01..tk07 da xuat ban):
  1. mean/max vung hook (y 270-730, x 120-780)  - chu hook lon nhat
  2. mean/max vung sub  (y 996-1254, x 120-780) - chu phu de
  3. vet ngang: dong nao co >70% pixel trong x 120-780 vuot nguong sang 120
Nguong: hook mean <= 58 · sub mean <= 72 · vet ngang = 0 dong.

Montage: 3 cot x 9 hang / to, o 360 px => soi mat 100% nen moi (H2/H19).
"""
import glob
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HOOK = (270, 730)
SUB = (996, 1254)
X0, X1 = 120, 780
THRESH = 120
PCT = 0.70
ROOT = r"D:/TEST/Gax/amber-eyes"
MONT_DIR = os.path.join(ROOT, ".work/qc_montage_t08")
W, H = 1080, 1920


def bands(gray):
    out = {}
    for name, (y0, y1) in (("hook", HOOK), ("sub", SUB)):
        reg = gray[y0:y1, X0:X1]
        out[name] = (float(reg.mean()), float(reg.max()))
    return out


def streaks(gray):
    total = 0
    for (y0, y1) in (HOOK, SUB):
        reg = gray[y0:y1, X0:X1]
        frac = (reg > THRESH).mean(axis=1)
        run = best = 0
        for f in frac:
            if f > PCT:
                run += 1
                best = max(run, best)
            else:
                run = 0
        total += best
    return total


def montage(files, cols=3, cell_w=360, cell_h=640):
    """Cell 360x640 (giong ty le 9:16) + nhan 22 px. KHONG cat anh (cell_h phai
    bang chieu cao sau resize — truoc day dung cell=360 lam anh bi cat mat duoi)."""
    os.makedirs(MONT_DIR, exist_ok=True)
    rows = (len(files) + cols - 1) // cols
    label_h = 22
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        with Image.open(f) as im:
            im = im.convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 5), os.path.basename(f).replace(".png", ""),
                   fill=(235, 235, 240))
    out = os.path.join(MONT_DIR, "montage_tk08.png")
    sheet.save(out, "PNG")
    return out, sheet.size


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "assets/bg/tk08_*.png")))
    print("so anh nen:", len(files))
    print("%-38s %9s %8s %8s %8s %11s %6s" %
          ("file", "hook_mean", "hook_max", "sub_mean", "sub_max", "size", "ngang"))
    hm = hx = sm = sx = 0.0
    bad_size = []
    bad_streak = []
    for f in files:
        with Image.open(f) as im:
            size = im.size
            gray = np.asarray(im.convert("L"), dtype=np.float32)
        b = bands(gray)
        st = streaks(gray)
        hm += b["hook"][0]
        hx += b["hook"][1]
        sm += b["sub"][0]
        sx += b["sub"][1]
        flag = ""
        if size != (W, H):
            flag += " SAI-KT"
            bad_size.append((os.path.basename(f), size))
        if st > 0:
            flag += " VET-NGANG"
            bad_streak.append((os.path.basename(f), st))
        print("%-38s %9.1f %8.0f %8.1f %8.0f %11s %6d%s" %
              (os.path.basename(f), b["hook"][0], b["hook"][1], b["sub"][0], b["sub"][1],
               "%dx%d" % size, st, flag))
    n = max(len(files), 1)
    print("\nTRUNG BIN: hook_mean=%.1f hook_max=%.0f sub_mean=%.1f sub_max=%.0f" %
          (hm / n, hx / n, sm / n, sx / n))
    print("sai kich thuoc (khong phai %dx%d): %d %s" % (W, H, len(bad_size), bad_size))
    print("anh co vet ngang: %d %s" % (len(bad_streak), bad_streak))
    if files:
        out, sz = montage(files)
        print("montage:", out, sz)


if __name__ == "__main__":
    main()
