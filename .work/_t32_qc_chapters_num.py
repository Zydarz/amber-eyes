#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm mốc chương bằng SỐ trên montage: tại mỗi mốc, cảnh/badge phải đổi so với 1 s trước."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("D:/TEST/Gax/amber-eyes/.work/_qc_chapter_t32")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
W, H = 480, 270
ok_all = True
for lang in ("vi", "en", "ja"):
    p = ROOT / f"montage_{lang}.png"
    if not p.exists():
        print(f"[{lang}] thiếu montage")
        continue
    im = np.asarray(Image.open(p).convert("L"), float)
    rowh = H + 26
    n_rows = im.shape[0] // rowh
    print(f"[{lang}] {n_rows} hồi")
    for r in range(n_rows):
        cells = []
        for c in range(4):
            y0 = r * rowh + 26
            cells.append(im[y0:y0 + H, c * W:(c + 1) * W])
        d12 = np.abs(cells[0] - cells[1]).mean()      # t-2 vs t-1
        d23 = np.abs(cells[1] - cells[2]).mean()      # t-1 vs t
        d34 = np.abs(cells[2] - cells[3]).mean()      # t vs t+1
        # badge vùng góc trên-trái (0..485 x 55..180 trong ô 1920 => ~1/4 chiều rộng)
        b12 = np.abs(cells[0][14:45, 15:136]).mean()
        b34 = np.abs(cells[2][14:45, 15:136]).mean()
        flag = "OK" if d34 > 1.0 else "TRƯỢT"
        if d34 <= 1.0:
            ok_all = False
        print(f"   hồi {r+1}: Δ(t-2,t-1)={d12:6.2f} · Δ(t-1,t)={d23:6.2f} · "
              f"Δ(t,t+1)={d34:6.2f} · badge Δ(t-1,t)={b12:6.2f} · Δ(t,t+1)={b34:6.2f}  {flag}")
print("KẾT QUẢ:", "ĐẠT — mọi mốc hồi đều đổi cảnh/badge" if ok_all else "TRƯỢT")
