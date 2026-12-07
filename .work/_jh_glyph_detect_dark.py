#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detector chu gia v2: BAT CA chu TOI tren nen SANG (giay, bia, man hinh).

v1 chi tim net sang tren nen toi -> bo sot 'chu viet tren giay' (net toi tren
nen be/cream). v2:
  1. vung sang lon (paper/panel) -> mask
  2. lay cac connected-component TOI nam trong/ngan cach vung sang
  3. loai bo net qua lon (nguon sang nho, vien, khe)
  4. gom theo HANG ngang, hang >= 4 ky tu -> ung vien chu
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


def find_rows(mask, w, h, min_run=4):
    n, lab, stats, cent = cv2.connectedComponentsWithStats(mask, 8)
    boxes = []
    for i in range(1, n):
        x, y, bw, bh, area = stats[i]
        if bh < 4 or bh > h * 0.045:
            continue
        if bw > w * 0.10 or bh > bw * 4.0:
            continue
        if area < 6 or area > bw * bh * 0.85:
            continue
        if bw > bh * 6.0:          # net ngang dai -> ke, khong phai ky tu
            continue
        boxes.append((int(x), int(y), int(bw), int(bh)))
    if len(boxes) < min_run:
        return [], []
    rows = {}
    for x, y, bw, bh in boxes:
        rows.setdefault(int(round(y / max(bh, 1) * 2.0)), []).append((x, y, bw, bh))
    hits = []
    for k, items in rows.items():
        items.sort()
        run = 1
        best = 1
        bstart = 0
        for i in range(1, len(items)):
            gap = items[i][0] - (items[i - 1][0] + items[i - 1][2])
            if 0 <= gap <= max(items[i - 1][3], 1) * 4.0:
                run += 1
            else:
                if run > best:
                    best, bstart = run, i - run + 1
                run = 1
        if run > best:
            best, bstart = run, len(items) - run
        if best >= min_run:
            grp = items[bstart:bstart + best]
            x0 = min(g[0] for g in grp)
            y0 = min(g[1] for g in grp)
            x1 = max(g[0] + g[2] for g in grp)
            y1 = max(g[1] + g[3] for g in grp)
            hits.append((best, x0, y0, x1, y1))
    return hits, boxes


results = []
for p in sorted(BG.glob("jhtk_*.png")):
    img = cv2.imread(str(p))
    if img is None:
        continue
    h, w = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bright = (gray > 135).astype(np.uint8) * 255
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    # vung sang "lon" (giay/panel) - loai bo vung qua nho
    n_lab, lab_lab, stats_lab, _ = cv2.connectedComponentsWithStats(bright, 8)
    paper = np.zeros_like(bright)
    for i in range(1, n_lab):
        if stats_lab[i, cv2.CC_STAT_AREA] > h * w * 0.004:
            paper[lab_lab == i] = 255
    dark = (gray < 115).astype(np.uint8) * 255
    dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    near = cv2.dilate(paper, np.ones((25, 25), np.uint8))
    cand = cv2.bitwise_and(dark, near)
    hits, boxes = find_rows(cand, w, h)
    score = sum(hh[0] for hh in hits)
    results.append((score, p.stem, hits, len(boxes)))

results.sort(reverse=True, key=lambda t: t[0])
print("=== CHU TOI TREN NEN SANG (hang >=4) ===")
for s, name, hits, nb in results[:30]:
    if s <= 0:
        break
    d = " | ".join(f"n={c} x{x0}-{x1} y{y0}-{y1}" for c, x0, y0, x1, y1 in sorted(hits, key=lambda r: -r[0])[:5])
    print(f"{s:5d}  {name:38s} {d}")

print("\n=== bang zoom 6x ===")
for s, name, hits, nb in [t for t in results if t[0] > 0][:14]:
    im = Image.open(BG / f"{name}.png").convert("RGB")
    w, h = im.size
    c, x0, y0, x1, y1 = max(hits, key=lambda r: r[0])
    pad = 50
    crop = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad)))
    f = max(2, min(8, int(1200 / crop.width)))
    big = crop.resize((crop.width * f, crop.height * f), Image.LANCZOS)
    out = OUT / f"DARK_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]})")
print("xong")
