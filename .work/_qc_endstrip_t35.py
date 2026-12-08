#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích dải khung cuối video Tap 35 để soi thẻ kết (H12 / A11 #55)."""
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FF = subprocess.run(["py", "-3", "-c", "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"],
                    capture_output=True, text=True).stdout.strip()
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = ROOT / ".work" / "_t35"
OUT.mkdir(exist_ok=True)

mp4 = Path(sys.argv[1])
total = float(sys.argv[2])
ts = [total - 0.5, total - 1.5, total - 2.0, total - 3.0, total - 5.0, total - 9.0, total - 12.0, total - 20.0]
ims = []
for t in ts:
    p = OUT / f"_end_{t:.2f}.png"
    subprocess.run([FF, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4),
                    "-frames:v", "1", "-vf", "scale=640:360", str(p)], check=True)
    ims.append((t, Image.open(p).convert("RGB")))

w, h = 640, 360
sheet = Image.new("RGB", (w * 2, h * 4), (20, 20, 24))
for i, (t, im) in enumerate(ims):
    sheet.paste(im, ((i % 2) * w, (i // 2) * h))
out = OUT / f"qc_endstrip_{mp4.stem}.png"
sheet.save(out)
for t, _ in ims:
    print(f"  t = {t:.2f}")
print("bang chung:", out)
