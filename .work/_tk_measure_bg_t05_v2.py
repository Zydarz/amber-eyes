# -*- coding: utf-8 -*-
"""Do + montage bo nen DOC 9:16 Tap 05 (ban 2) — 35 nen.

Do 3 chi so (dung luminance L nhu QC):
  1. mean vung hook (y 270-730, x 120-780)  — chu hook lon nhat   nguong <= 58
  2. mean vung sub  (y 996-1254, x 120-780) — chu phu de          nguong <= 72
  3. vet ngang: dong nao >70% pixel trong x 120-780 vuot nguong sang 120  => 0

Montage: 4 cot x 4 hang / to, o 384 px => soi mat 100% nen moi (H2/H19/H20).

usage: py -3 .work/_tk_measure_bg_t05_v2.py
"""
import glob
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HOOK = (270, 730)
SUB = (996, 1254)
X0, X1 = 120, 780
THRESH = 120
PCT = 0.70
T_HOOK, T_SUB = 58.0, 72.0
ROOT = r"D:/TEST/Gax/amber-eyes"
MONT_DIR = os.path.join(ROOT, ".work/qc_montage")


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
                best = max(best, run)
            else:
                run = 0
        total += best
    return total


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "assets/bg/tk05_*.png")))
    print("so anh nen:", len(files))
    print("%-38s %9s %8s %8s %8s %9s %6s" %
          ("file", "hook_mean", "hook_max", "sub_mean", "sub_max", "size", "ngang"))
    hm = hx = sm = sx = 0.0
    bad, fail, wrongsize = [], [], []
    thumbs = []
    measures = {}
    for p in files:
        with Image.open(p) as im:
            size = im.size
            g = np.asarray(im.convert("L"), dtype=np.float32)
            rgb = im.convert("RGB")
        b = bands(g)
        st = streaks(g)
        hm += b["hook"][0]; hx = max(hx, b["hook"][1])
        sm += b["sub"][0]; sx = max(sx, b["sub"][1])
        if st:
            bad.append((os.path.basename(p), st))
        if b["hook"][0] > T_HOOK or b["sub"][0] > T_SUB:
            fail.append((os.path.basename(p), round(b["hook"][0], 1), round(b["sub"][0], 1)))
        if size != (1080, 1920):
            wrongsize.append((os.path.basename(p), size))
        thumbs.append((os.path.basename(p), rgb))
        measures[os.path.basename(p)[:-4]] = {
            "hook_mean": round(b["hook"][0], 1), "hook_max": round(b["hook"][1], 1),
            "sub_mean": round(b["sub"][0], 1), "sub_max": round(b["sub"][1], 1),
            "streak_rows": st, "size": list(size),
        }
        print("%-38s %9.1f %8.1f %8.1f %8.1f %9s %6d" %
              (os.path.basename(p), b["hook"][0], b["hook"][1], b["sub"][0], b["sub"][1],
               "%dx%d" % size, st))
    n = max(1, len(files))
    print()
    print("TRUNG BINH hook mean %.1f · hook max %.1f · sub mean %.1f · sub max %.1f"
          % (hm / n, hx, sm / n, sx))
    print("anh co vet ngang: %d %s" % (len(bad), bad if bad else ""))
    print("anh vuot nguong vung chu: %d %s" % (len(fail), fail if fail else ""))
    print("anh sai kich thuoc: %d %s" % (len(wrongsize), wrongsize if wrongsize else ""))
    with open(os.path.join(ROOT, ".work/_tk05_measure_v2.json"), "w", encoding="utf-8") as f:
        json.dump(measures, f, ensure_ascii=False, indent=1)

    os.makedirs(MONT_DIR, exist_ok=True)
    try:
        font = ImageFont.truetype("arial.ttf", max(14, 384 // 14))
    except Exception:  # noqa: BLE001
        font = ImageFont.load_default()
    COLS, ROWS = 4, 4
    CW = 384
    CH = int(CW * 9 / 16)
    PAD, LAB = 4, 26
    per = COLS * ROWS
    for si in range(0, len(thumbs), per):
        chunk = thumbs[si:si + per]
        rows = (len(chunk) + COLS - 1) // COLS
        W = COLS * (CW + PAD)
        H = rows * (CH + LAB + PAD)
        sheet = Image.new("RGB", (W, H), (8, 8, 10))
        d = ImageDraw.Draw(sheet)
        for i, (name, rgb) in enumerate(chunk):
            c, r = i % COLS, i // COLS
            x, y = c * (CW + PAD), r * (CH + LAB + PAD)
            sheet.paste(rgb.resize((CW, CH), Image.Resampling.LANCZOS), (x, y))
            d.text((x + 3, y + CH + 4), name[5:-4][:30], font=font, fill=(232, 232, 238))
        out = os.path.join(MONT_DIR, "tk05_bg_v2_sheet%d.jpg" % (si // per + 1))
        sheet.save(out, quality=92)
        print("  %s  %dx%d  %d anh" % (os.path.relpath(out, ROOT), W, H, len(chunk)))


if __name__ == "__main__":
    main()
