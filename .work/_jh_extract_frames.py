#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích khung mẫu từ 5 clip vừa dựng lại — để người dùng soi ảnh nền mới trong khung thật."""
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang")
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
DST = ROOT / ".work" / "_jh_text_zoom" / "frames"
DST.mkdir(parents=True, exist_ok=True)

SHOTS = [
    ("vi", "TK2", 3.0, "tk2_01_penthouse_window"),
    ("vi", "TK3", 3.0, "tk3_01_three_boxes"),
    ("vi", "TK4", 16.0, "tk4_02_singapore_datacenter"),
    ("vi", "TK6", 9.0, "tk6_02_hourglass"),
    ("vi", "TK6", 42.0, "tk6_06_founders_workshop"),
]

for lang, clip, t, bg in SHOTS:
    src = OUT / lang / f"{clip}_video.mp4"
    dst = DST / f"{clip}_{bg}_t{int(t)}.png"
    subprocess.run([FF, "-v", "error", "-ss", "%.2f" % t, "-i", str(src),
                    "-vframes", "1", "-y", str(dst)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    print(dst.name, dst.stat().st_size // 1024 if dst.exists() else "LOI", "KB")
print("xong")
