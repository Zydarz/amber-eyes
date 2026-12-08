#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zoom vung ky tu nghi nghi trong khung video EN TK4 + anh nen tuong ung."""
import pathlib
import subprocess
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
OUT = ROOT / ".work" / "_jh_text_zoom"

# trich frame 10s cua EN TK4 (rawvideo de khong scale)
W, H = 1080, 1920
raw = subprocess.run([FF, "-v", "error", "-ss", "10", "-i",
                      str(ROOT / "02_SAN_XUAT/TIKTOK/TinNong_JensenHuang/en/TK4_video.mp4"),
                      "-vframes", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
im = Image.frombytes("RGB", (W, H), raw)
crop = im.crop((940, 1330, 1080, 1600)).resize((560, 1080), Image.LANCZOS)
crop.save(OUT / "DEEP_frame_enTK4_bottomright.png")
print("frame crop:", OUT / "DEEP_frame_enTK4_bottomright.png")

# anh nen dung shot do
p = ROOT / "assets/bg/jhtk_tk4_02_singapore_datacenter.png"
im2 = Image.open(p).convert("RGB")
w, h = im2.size
c2 = im2.crop((int(w * 0.85), int(h * 0.66), w, int(h * 0.85))).resize((560, 1080), Image.LANCZOS)
c2.save(OUT / "DEEP_bg_tk4_02_bottomright.png")
print("bg crop:", OUT / "DEEP_bg_tk4_02_bottomright.png")
