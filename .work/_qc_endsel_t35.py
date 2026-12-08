#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích khung theo CHỈ SỐ khung (select) trong 1 lượt giải mã — không lệch seek.
Dùng để soi thẻ kết cuối video (H12 / A11 #55)."""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FF = subprocess.run(["py", "-3", "-c", "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"],
                    capture_output=True, text=True).stdout.strip()
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = ROOT / ".work" / "_t35"
OUT.mkdir(exist_ok=True)

mp4 = Path(sys.argv[1])
total = float(sys.argv[2])
FPS = 30

want_t = [total - 0.2, total - 1.0, total - 2.0, total - 3.0, total - 4.0, total - 6.0,
          total - 9.0, total - 12.0, total - 30.0]
frames = sorted({int(round(t * FPS)) for t in want_t})
expr = "+".join(f"eq(n\\,{n})" for n in frames)
sel = OUT / f"_sel_{mp4.stem}"
sel.mkdir(exist_ok=True)
for f in sel.glob("*.png"):
    f.unlink()

cmd = [FF, "-y", "-v", "error", "-i", str(mp4), "-vf", f"select='{expr}'", "-vsync", "0",
       str(sel / "f%03d.png")]
subprocess.run(cmd, check=True)

got = sorted(sel.glob("f*.png"))
print(f"chon {len(frames)} frame: {frames}")
print(f"lay duoc {len(got)} anh")
cells = []
for p in got:
    im = Image.open(p).convert("RGB")
    a = np.asarray(im.convert("L"), dtype=np.float32)
    cells.append((p.name, a.mean(), a.max(), im))
for name, mean, mx, _ in cells:
    print(f"  {name}  mean_L={mean:6.1f}  max_L={mx:3.0f}")

w, h = 480, 270
cols = 3
rows = (len(cells) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows), (30, 30, 34))
for i, (_, _, _, im) in enumerate(cells):
    sheet.paste(im.resize((w, h), Image.LANCZOS), ((i % cols) * w, (i // cols) * h))
out = OUT / f"qc_endsel_{mp4.stem}.png"
sheet.save(out)
print("bang chung:", out)
