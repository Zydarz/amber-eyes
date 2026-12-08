#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detector 'glyph hang' (chu gia) cho 64 anh nen Jensen Huang.

Y tuong: ky tu AI sinh (Chu/Han/Chu gia) tao thanh nang nhat, xep thanh HANG,
co khoang cach deu. Ta tim cac connected-component sang, nho, nam tren mot
duong ngang, roi cham do vao bang zoom 6x de soi mat.

Khong ket luan "co chu" tu heuristic - chi xep hang VI PHAM KHA NANG de soi.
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

files = sorted(BG.glob("jhtk_*.png"))
print(f"so anh: {len(files)}")


def glyph_score(path):
    """Tra ve (score, boxes) cho 1 anh."""
    img = cv2.imread(str(path))
    if img is None:
        return 0.0, []
    h, w = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # vung sang: chu thuong la net sang tren nen toi
    mask = (gray > 110).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, stats, cent = cv2.connectedComponentsWithStats(mask, 8)
    boxes = []
    for i in range(1, n):
        x, y, bw, bh, area = stats[i]
        # ky tu: chieu rong nho, chieu cao nho, khong phai vung lon
        if bh < 4 or bh > h * 0.06:
            continue
        if bw > w * 0.12:
            continue
        if area < 4:
            continue
        boxes.append((x, y, bw, bh, area))

    score = 0.0
    rows = {}
    for x, y, bw, bh, area in boxes:
        rows.setdefault(int(round(y / max(bh, 1) / 2.0)), []).append((x, y, bw, bh))
    # hang >= 4 ky tu xep ngang -> gia duong chu
    hit_rows = []
    for k, items in rows.items():
        items.sort()
        # dem chuoi lien tiep theo x (gap < 3 lan chieu rong TB)
        run = 1
        best = 1
        start = 0
        for i in range(1, len(items)):
            gap = items[i][0] - (items[i - 1][0] + items[i - 1][2])
            if 0 <= gap <= max(items[i - 1][3], 1) * 3.0:
                run += 1
            else:
                if run > best:
                    best = run
                    start = i - run + 1
                run = 1
        if run > best:
            best = run
            start = len(items) - run
        if best >= 4:
            ys = [items[j][1] for j in range(start, start + best)]
            x0 = min(items[j][0] for j in range(start, start + best))
            x1 = max(items[j][0] + items[j][2] for j in range(start, start + best))
            y0 = min(ys)
            y1 = max(items[j][1] + items[j][3] for j in range(start, start + best))
            hit_rows.append((best, x0, y0, x1, y1))
    for cnt, x0, y0, x1, y1 in hit_rows:
        score += cnt
    return score, hit_rows


results = []
for p in files:
    s, rows = glyph_score(p)
    results.append((s, p.stem, rows))

results.sort(reverse=True, key=lambda t: t[0])
print("\n=== XEP HANG KY TU HANG (>=4 ky tu) ===")
for s, name, rows in results[:24]:
    if s <= 0:
        break
    detail = " | ".join(
        f"n={c} x{x0}-{x1} y{y0}-{y1}" for c, x0, y0, x1, y1 in sorted(rows, key=lambda r: -r[0])[:4]
    )
    print(f"{s:6.1f}  {name:38s} {detail}")

# bang zoom cho 12 anh dang nghi ngo nhat
print("\n=== Tao bang zoom 6x cho 12 anh dang nghi ngo nhat ===")
picks = [t for t in results if t[0] > 0][:12]
for s, name, rows in picks:
    im = Image.open(BG / f"{name}.png").convert("RGB")
    w, h = im.size
    if not rows:
        continue
    c, x0, y0, x1, y1 = max(rows, key=lambda r: r[0])
    pad = 40
    box = (max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad))
    crop = im.crop(box)
    big = crop.resize((crop.width * 3, crop.height * 3), Image.LANCZOS)
    out = OUT / f"GLYPH_{name}.png"
    big.save(out)
    print(f"{name}: {out.name} ({big.size[0]}x{big.size[1]}) box={box}")
print("xong")
