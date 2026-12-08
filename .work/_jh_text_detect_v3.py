#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detector vung chu (scene-text) cho 64 anh nen - phuong phap gradient + noi ngang.

Buoc:
  1. gray -> morphological GRADIENT (3x3) -> nhan manh moi bien
  2. nhi phan (Otsu) -> binary
  3. dilate ngang (15x3) -> gom ky tu cung dong thanh "dong chu"
  4. connected components -> chi nhung blob rong, thap, ti le >2.5 (dong chu)
  5. chay cho ca 2 cuc cua chu (sang tren toi, toi tren sang) va ghep

Ket qua CHI la xep hang ngo nho de soi mat - khong tu ket luan vi pham.
"""
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"
OUT.mkdir(parents=True, exist_ok=True)


def text_lines(binary, min_w=22, max_h_ratio=0.05):
    h, w = binary.shape
    ker = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 3))
    merged = cv2.dilate(binary, ker, iterations=1)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(merged, 8)
    lines = []
    for i in range(1, n):
        x, y, lw, lh, area = stats[i]
        if lw < min_w:
            continue
        if lh < 4 or lh > h * max_h_ratio:
            continue
        if lw / max(lh, 1) < 2.5:
            continue
        if area > lw * lh * 0.95:      # khoi dat, khong phai duong net
            continue
        lines.append((int(x), int(y), int(lw), int(lh)))
    return lines


def detect(path):
    img = cv2.imread(str(path))
    if img is None:
        return [], [], []
    h, w = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    grad = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    _, binary = cv2.threshold(grad, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8))
    dark = cv2.bitwise_and(binary, (gray < 150).astype(np.uint8) * 255)
    light = cv2.bitwise_and(binary, (gray > 90).astype(np.uint8) * 255)
    ld = text_lines(dark)
    ll = text_lines(light)
    return ld, ll, (w, h)


results = []
for p in sorted(BG.glob("jhtk_*.png")):
    ld, ll, _ = detect(p)
    # chi giu dong chu "nho" (chieu cao < 4% khung) va do dai < 60% chieu rong
    ld2 = [t for t in ld if t[3] < 0.04 * 1920 and t[2] < 0.6 * 1080]
    ll2 = [t for t in ll if t[3] < 0.04 * 1920 and t[2] < 0.6 * 1080]
    results.append((len(ld2) + len(ll2), len(ld2), len(ll2), p.stem, ld2, ll2))

results.sort(reverse=True, key=lambda t: t[0])
print("=== XEP HANG VUNG CHU (so dong chu nho) ===")
print(f"{'tong':>5} {'toi':>4} {'sang':>4}  ten")
for tot, d, l, name, ld2, ll2 in results[:26]:
    if tot == 0:
        break
    print(f"{tot:5d} {d:4d} {l:4d}  {name}")

print("\n=== bang zoom 6x cho 10 anh top ===")
for tot, d, l, name, ld2, ll2 in [t for t in results if t[0] > 0][:10]:
    im = Image.open(BG / f"{name}.png").convert("RGB")
    src = ld2 if len(ld2) >= len(ll2) else ll2
    if not src:
        continue
    x0 = min(t[0] for t in src)
    y0 = min(t[1] for t in src)
    x1 = max(t[0] + t[2] for t in src)
    y1 = max(t[1] + t[3] for t in src)
    if x1 - x0 > 700 or y1 - y0 > 700:
        # gioi han 1 vung lon nhat
        big = max(src, key=lambda t: t[2] * t[3])
        x0, y0, x1, y1 = big
    pad = 45
    crop = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(1080, x1 + pad), min(1920, y1 + pad)))
    f = max(2, min(9, int(1300 / crop.width)))
    big_im = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"TXT_{name}.png"
    big_im.save(out)
    print(f"{name}: {out.name} ({big_im.size[0]}x{big_im.size[1]}) box=({x0},{y0})-({x1},{y1})")
print("xong")
