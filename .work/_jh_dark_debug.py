#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Debug: vi sao detector chu toi tren nen sang khong bat duoc.

In cac so do dem cho 3 anh biet CO chu (tk3_01, tk6_02, tk2_01) va 2 anh
sach (tk8_10 endcard, tk7_04 tv_camera) de sua nguong.
"""
import pathlib
import sys

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"

TESTS = [
    "jhtk_tk3_01_three_boxes",
    "jhtk_tk6_02_hourglass",
    "jhtk_tk2_01_penthouse_window",
    "jhtk_tk4_02_singapore_datacenter",
    "jhtk_tk8_10_endcard",
    "jhtk_tk7_04_tv_camera",
]


def analyse(path, open_k=2, area_max=0.85):
    img = cv2.imread(str(path))
    h, w = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bright = (gray > 135).astype(np.uint8) * 255
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n_lab, lab_lab, stats_lab, _ = cv2.connectedComponentsWithStats(bright, 8)
    paper = np.zeros_like(bright)
    big_regions = 0
    for i in range(1, n_lab):
        if stats_lab[i, cv2.CC_STAT_AREA] > h * w * 0.004:
            paper[lab_lab == i] = 255
            big_regions += 1
    dark = (gray < 115).astype(np.uint8) * 255
    dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((open_k, open_k), np.uint8))
    near = cv2.dilate(paper, np.ones((25, 25), np.uint8))
    cand = cv2.bitwise_and(dark, near)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(cand, 8)
    print(f"  paper_regions={big_regions}  cand_pixels={int(cand.sum()/255)}  components={n-1}")
    kept = []
    reasons = {"bh<4": 0, "bh>h*.045": 0, "bw>w*.10": 0, "bh>bw*4": 0, "area<6": 0, "area>fill": 0, "bw>bh*6": 0}
    for i in range(1, n):
        x, y, bw, bh, area = stats[i]
        if bh < 4:
            reasons["bh<4"] += 1
            continue
        if bh > h * 0.045:
            reasons["bh>h*.045"] += 1
            continue
        if bw > w * 0.10:
            reasons["bw>w*.10"] += 1
            continue
        if bh > bw * 4.0:
            reasons["bh>bw*4"] += 1
            continue
        if area < 6:
            reasons["area<6"] += 1
            continue
        if area > bw * bh * area_max:
            reasons["area>fill"] += 1
            continue
        if bw > bh * 6.0:
            reasons["bw>bh*6"] += 1
            continue
        kept.append((int(x), int(y), int(bw), int(bh)))
    print(f"  kept={len(kept)}  rejected={reasons}")
    # dem hang
    rows = {}
    for x, y, bw, bh in kept:
        rows.setdefault(int(round(y / max(bh, 1) * 2.0)), []).append((x, y, bw, bh))
    best = 0
    for k, items in rows.items():
        items.sort()
        run = 1
        for i in range(1, len(items)):
            gap = items[i][0] - (items[i - 1][0] + items[i - 1][2])
            if 0 <= gap <= max(items[i - 1][3], 1) * 4.0:
                run += 1
            else:
                best = max(best, run)
                run = 1
        best = max(best, run)
    print(f"  max_run={best}  n_rows={len(rows)}")
    return best


for t in TESTS:
    p = BG / f"{t}.png"
    if not p.exists():
        print(t, "THIEU")
        continue
    print(t)
    analyse(p)
print("xong")
