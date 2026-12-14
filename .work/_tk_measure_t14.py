# -*- coding: utf-8 -*-
"""Do lai chi so 36 nen doc Tap 14 va xuat markdown bang do de nhung vao bao cao.

Chi do KY THUAT (khong ket luan dat/khong dat ve noi dung anh) — nguoi dung la QC.
usage: py -3 .work/_tk_measure_t14.py
"""
import glob
import json
import os
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")

HOOK_BAND = (270, 730)
SUB_BAND = (996, 1254)
SX0, SX1 = 120, 780
TARGET_HOOK = 58.0
TARGET_SUB = 72.0
TARGET_STREAK = 0.70
STREAK_LUM = 140
STREAK_FRAC = 0.55


def band_profile(im):
    g = np.asarray(im.convert("L"), dtype=np.float32)
    h, w = g.shape
    x0, x1 = int(w * SX0 / 1080.0), int(w * SX1 / 1080.0)
    hook = g[int(h * HOOK_BAND[0] / 1920.0):int(h * HOOK_BAND[1] / 1920.0), x0:x1]
    sub = g[int(h * SUB_BAND[0] / 1920.0):int(h * SUB_BAND[1] / 1920.0), x0:x1]
    return float(hook.mean()), float(sub.mean())


def _streak_row(gray, y0, y1, th=120):
    reg = gray[y0:y1, SX0:SX1]
    if reg.size == 0:
        return 0.0
    return float((reg > th).mean(axis=1).max())


def streak_text(im):
    """VET NGANG THEO CONG HAU KY: chi trong 2 vung chu (hook + sub), nguong sang 120.

    Day la dinh nghia chuan cua _tk_postprocess_t14.py (STREAK_TH=120, STREAK_PCT=0.70).
    """
    g = np.asarray(im.convert("L"), dtype=np.float32)
    return max(_streak_row(g, HOOK_BAND[0], HOOK_BAND[1]),
               _streak_row(g, SUB_BAND[0], SUB_BAND[1]))


def streak_full(im):
    """Vet ngang tren TOAN chieu cao anh — CHI de quan sat, KHONG phai cong chuan."""
    g = np.asarray(im.convert("L"), dtype=np.float32)
    return _streak_row(g, 0, g.shape[0])


def streak_full_row(im):
    """Vi tri dong (y trong anh 1080x1920) co vet sang lon nhat tren toan anh."""
    g = np.asarray(im.convert("L"), dtype=np.float32)
    frac = (g[:, SX0:SX1] > STREAK_LUM).mean(axis=1)
    y = int(frac.argmax())
    return float(frac.max()), y


def main():
    files = sorted(glob.glob(os.path.join(BG, "tk14_*.png")))
    rows = []
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0]
        with Image.open(f) as im:
            size = im.size
            hook, sub = band_profile(im)
            st = streak_text(im)
            sf, sy = streak_full_row(im)
        rows.append({
            "name": name,
            "size": "%dx%d" % size,
            "ok_size": size == (1080, 1920),
            "hook": round(hook, 1),
            "sub": round(sub, 1),
            "streak": round(st, 2),
            "streak_full": round(sf, 2),
            "streak_full_y": sy,
            "pass_hook": hook <= TARGET_HOOK,
            "pass_sub": sub <= TARGET_SUB,
            "pass_streak": st <= TARGET_STREAK,
        })

    L = ["| Nền | Kích thước gốc → chuẩn | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |",
         "|---|---|---:|---:|---:|---:|"]
    for r in rows:
        L.append("| `%s` | 1536×2720 → 1080×1920 | %.1f | %.1f | %.2f | %.2f (%d) |" % (
            r["name"], r["hook"], r["sub"], r["streak"], r["streak_full"], r["streak_full_y"]))
    md = "\n".join(L)

    n = len(rows)
    npass_size = sum(1 for r in rows if r["ok_size"])
    npass_hook = sum(1 for r in rows if r["pass_hook"])
    npass_sub = sum(1 for r in rows if r["pass_sub"])
    npass_streak = sum(1 for r in rows if r["pass_streak"])
    hs = [r["hook"] for r in rows]
    ss = [r["sub"] for r in rows]
    stf = [r["streak_full"] for r in rows]
    print("TONG %d anh" % n)
    print("kich thuoc dung: %d/%d" % (npass_size, n))
    print("hook <= %.0f: %d/%d (min %.1f - max %.1f, TB %.1f)" % (TARGET_HOOK, npass_hook, n, min(hs), max(hs), sum(hs) / n))
    print("sub  <= %.0f: %d/%d (min %.1f - max %.1f, TB %.1f)" % (TARGET_SUB, npass_sub, n, min(ss), max(ss), sum(ss) / n))
    print("streak vung chu <= %.2f: %d/%d (max %.2f)" % (TARGET_STREAK, npass_streak, n, max(r["streak"] for r in rows)))
    print("streak TOAN ANH (quan sat): max %.2f; vuot %.2f o %d anh" % (
        max(stf), TARGET_STREAK, sum(1 for r in rows if r["streak_full"] > TARGET_STREAK)))
    print("--- fail ---")
    for r in rows:
        bad = []
        if not r["pass_hook"]:
            bad.append("hook %.1f" % r["hook"])
        if not r["pass_sub"]:
            bad.append("sub %.1f" % r["sub"])
        if not r["pass_streak"]:
            bad.append("streak %.2f" % r["streak"])
        if bad:
            print("  %s: %s" % (r["name"], ", ".join(bad)))
    print("--- vung chu OK nhung vet sang toan anh > nguong (chi quan sat) ---")
    for r in rows:
        if r["streak_full"] > TARGET_STREAK:
            print("  %s: %.2f tai y=%d" % (r["name"], r["streak_full"], r["streak_full_y"]))
    print("---")
    print(md)
    open(os.path.join(HERE, "_tk14_measure_36.md"), "w", encoding="utf-8", newline="\n").write(md)
    json.dump(rows, open(os.path.join(HERE, "_tk14_measure_36.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
