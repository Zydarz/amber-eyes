#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo DẢI SÓNG BADGE (H24) trên video thành phẩm — trích 3 khung liên tiếp,
tách đúng dải sóng (dòng các cột sóng) rồi so profile chiều cao cột giữa
các khung. Sóng phải LÊN/XUỐNG theo giọng ⇒ profile phải khác nhau.

  py -3 .work/_qc_wave_badge.py Tap35_master.mp4 1987.99
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FF = subprocess.run(["py", "-3", "-c", "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"],
                    capture_output=True, text=True).stdout.strip()
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# vùng badge vai (trên góc trái khung hình 1920x1080): dải sóng nằm ở khoảng y=125..165
WAVE_BOX = (60, 118, 500, 52)      # x, y, w, h  (cắt riêng dải sóng)
OUT = ROOT / ".work" / "_t35"
OUT.mkdir(exist_ok=True)


def grab(mp4, t):
    p = OUT / f"_wf_{t:.2f}.png"
    subprocess.run([FF, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4),
                    "-frames:v", "1", "-vf", "scale=1920:1080", str(p)], check=True)
    return Image.open(p).convert("RGB")


def profile(im):
    x, y, w, h = WAVE_BOX
    g = np.asarray(im.crop((x, y, x + w, y + h)).convert("L"), dtype=np.float32)
    # nền tối ~ <70; sóng sáng ~ >140
    m = g > 140
    col = m.sum(axis=0).astype(np.float32)
    return col


def main():
    mp4 = Path(sys.argv[1])
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0
    ts = [t0 + i * 0.12 for i in range(3)]
    ims = [grab(mp4, t) for t in ts]
    profs = [profile(im) for im in ims]
    nz = [int((p > 0).sum()) for p in profs]
    print(f"{mp4.name}  t = {ts}")
    print(f"   cot sang tren nguong: {nz}")
    diffs = []
    for i in range(2):
        d = np.abs(profs[i + 1] - profs[i])
        diffs.append(d)
        chg = int((d > 0).sum())
        print(f"   khung {i+1} -> {i+2}: {chg} cot thay doi · tong chenh lech = {d.sum():.0f} px")
    # tong phong to bien doi giua 3 khung
    spread = profs[0].copy()
    for p in profs[1:]:
        spread = np.maximum(spread, p)
    base = profs[0].copy()
    for p in profs[1:]:
        base = np.minimum(base, p)
    vary = int((spread - base > 0).sum())
    ok = all(d.sum() > 0 for d in diffs) and vary > 0
    print(f"   cot co bien do khac nhau giua 3 khung: {vary}")
    print(f"   KET LUAN: {'DA - song len/xuong theo giong' if ok else 'TRUOT - song phang'}")
    # luu bang chung
    W = ims[0].crop((WAVE_BOX[0], WAVE_BOX[1], WAVE_BOX[0] + WAVE_BOX[2], WAVE_BOX[1] + WAVE_BOX[3]))
    sheet = Image.new("RGB", (W.width, W.height * 3 + 16), (12, 12, 16))
    for i, im in enumerate(ims):
        sheet.paste(W, (0, i * (W.height + 8)))
    out = OUT / f"qc_waveonly_{mp4.stem}.png"
    sheet.save(out)
    print(f"   bang chung: {out}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
