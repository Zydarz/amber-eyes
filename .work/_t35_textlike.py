#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo 'text-like' trên 150 nền Tập 35 — bổ sung cho soi mắt (H2/H20).

Cùng cách đo như .work/_t11_textlike.py (edge map -> connected components ->
gom hàng). KHÔNG khẳng định vi phạm — chỉ là bảng xếp hạng để đối chiếu bằng mắt.
"""
import json
import pathlib
import sys

import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_t35" / "textlike.json"


def text_score(bgr):
    h, w = bgr.shape[:2]
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 60, 180)
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 2))
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, k, iterations=1)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(closed, 8)
    comps = []
    for i in range(1, n):
        x, y, cw, ch, area = stats[i]
        if 5 <= ch <= 70 and 1 <= cw <= 260 and area >= 8:
            comps.append((x, y, cw, ch))
    if not comps:
        return 0.0, 0
    comps.sort(key=lambda c: c[1])
    rows = []
    for c in comps:
        placed = False
        for r in rows:
            lo = min(v[1] for v in r)
            hi = max(v[1] + v[3] for v in r)
            ov = min(hi, c[1] + c[3]) - max(lo, c[1])
            if ov > 0.5 * min(c[3], hi - lo):
                r.append(c)
                placed = True
                break
        if not placed:
            rows.append([c])
    score = 0.0
    hits = 0
    for r in rows:
        if len(r) < 3:
            continue
        x0 = min(v[0] for v in r)
        x1 = max(v[0] + v[2] for v in r)
        if (x1 - x0) < 0.06 * w:
            continue
        hits += 1
        score += len(r) * min(1.0, (x1 - x0) / w)
    return round(score / 12.0, 2), hits


def main():
    rows = []
    for p in sorted(BG.glob("t35_*.png")):
        img = cv2.imread(str(p), cv2.IMREAD_COLOR)
        if img is None:
            print("LOI DOC:", p.name)
            continue
        s, hits = text_score(img)
        rows.append({"name": p.stem, "score": s, "rows": hits})
    rows.sort(key=lambda r: -r["score"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    scores = [r["score"] for r in rows]
    n = len(scores)
    print(f"{n} nen · ghi {OUT.relative_to(ROOT)}")
    print(f"score: max={max(scores):.2f}  trung vị={np.median(scores):.2f}  "
          f"trung bình={np.mean(scores):.2f}  #>1.0={sum(1 for s in scores if s > 1.0)}  "
          f"#>2.0={sum(1 for s in scores if s > 2.0)}")
    print("--- 25 nen co diem cao nhat ---")
    for r in rows[:25]:
        print(f"  {r['score']:6.2f}  rows={r['rows']:3d}  {r['name']}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
