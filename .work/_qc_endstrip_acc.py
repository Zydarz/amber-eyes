#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi chính xác 8 khung cuối video (output seek = giải mã tới đúng frame)."""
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
ts = [total - 0.05, total - 0.5, total - 1.0, total - 2.0, total - 3.0, total - 4.0, total - 6.0, total - 9.0]
ims = []
for t in ts:
    p = OUT / f"_acc_{t:.2f}.png"
    # -i truoc, -ss sau => output seek, giai ma toi dung frame
    subprocess.run([FF, "-y", "-v", "error", "-i", str(mp4), "-ss", f"{t:.2f}",
                    "-frames:v", "1", "-vf", "scale=640:360", str(p)], check=True)
    ims.append((t, Image.open(p).convert("RGB")))

w, h = 640, 360
sheet = Image.new("RGB", (w * 2, h * 4), (30, 30, 34))
for i, (t, im) in enumerate(ims):
    sheet.paste(im, ((i % 2) * w, (i // 2) * h))
out = OUT / f"qc_endstrip_acc_{mp4.stem}.png"
sheet.save(out)
for i, (t, im) in enumerate(ims):
    # do do sang trung binh de phat hien khung den
    import numpy as np
    a = np.asarray(im.convert("L"), dtype=np.float32)
    pos = (i % 2, i // 2)
    print(f"  cell{pos} t={t:.2f}  mean_L={a.mean():.1f}  max_L={a.max():.0f}")
print("bang chung:", out)
