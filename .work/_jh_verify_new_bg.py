#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xac minh 5 nen moi da duoc dua vao video TK2/TK3/TK4/TK6 x VI/EN/JA.

So pixel: trich nhieu khung trong video, tinh MAE voi (a) nen MOI va (b) nen CU
(ban trong .work/_cu/jhtk_h26_20261207_1212/). Nen nao khop hon => nen do
moi la nen dang co trong video.
"""
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang")
BG = ROOT / "assets" / "bg"
BAK = ROOT / ".work" / "_cu" / "jhtk_h26_20261207_1212"
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
TMP = ROOT / ".work" / "_jh_text_zoom"
W, H, PAD = 1080, 1920, 1.12


def ref(name, folder):
    p = folder / (name + ".png")
    if not p.exists():
        return None
    with Image.open(p) as im:
        im = im.convert("RGB").resize((int(W * PAD), int(H * PAD)), Image.LANCZOS)
    return np.asarray(im.resize((W, H), Image.BILINEAR)).astype(np.int16)


def frames(video, times):
    out = []
    for t in times:
        p = TMP / ("_vf_%s_%s_%s.png" % (video.parent.name, video.stem, str(t).replace(".", "_")))
        subprocess.run([FF, "-v", "error", "-ss", "%.2f" % t, "-i", str(video),
                        "-vframes", "1", "-y", str(p)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        if p.exists():
            with Image.open(p) as im:
                out.append(np.asarray(im.convert("RGB")).astype(np.int16))
    return out


# (clip, ten nen moi, [thoi diem mau)]
CASES = [
    ("TK2", "jhtk_tk2_01_penthouse_window", [1.0, 3.0, 5.0, 7.0, 8.5]),
    ("TK3", "jhtk_tk3_01_three_boxes", [1.0, 3.0, 5.0, 7.0, 9.0]),
    ("TK4", "jhtk_tk4_02_singapore_datacenter", [12.0, 16.0, 20.0, 22.0]),
    ("TK6", "jhtk_tk6_02_hourglass", [6.0, 9.0, 12.0, 14.0]),
    ("TK6", "jhtk_tk6_06_founders_workshop", [38.0, 42.0, 46.0, 50.0]),
]

print("%-8s %-36s %10s %10s %8s" % ("clip", "nen", "MAE moi", "MAE cu", "verdict"))
allok = True
for clip, bgname, times in CASES:
    new = ref(bgname, BG)
    old = ref(bgname, BAK)
    for lang in ("vi", "en", "ja"):
        v = OUT / lang / f"{clip}_video.mp4"
        if not v.exists():
            print("%-8s %-36s %10s %10s %8s" % (f"{clip}/{lang}", bgname, "-", "-", "THIEU"))
            allok = False
            continue
        fr = frames(v, times)
        if not fr:
            print("%-8s %-36s %10s %10s %8s" % (f"{clip}/{lang}", bgname, "-", "-", "LOI"))
            allok = False
            continue
        mn = min(float(np.abs(f - new).mean()) for f in fr)
        mo = min(float(np.abs(f - old).mean()) for f in fr) if old is not None else float("inf")
        ok = mn < mo
        allok = allok and ok
        print("%-8s %-36s %10.2f %10.2f %8s"
              % (f"{clip}/{lang}", bgname, mn, mo, "MOI" if ok else "CU?!"))
print("\nket qua:", "15/15 dung nen moi" if allok else "CO VIDEO KHONG DUNG NEN MOI")
