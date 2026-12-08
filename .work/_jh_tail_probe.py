#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phan tich duoi file master: RMS theo 100 ms trong 4 s cuoi + timeline."""
import json
import pathlib
import subprocess
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
B = ROOT / "02_SAN_XUAT" / "BayTamLyVaHanhVi" / "TikTok" / "TinNong_JensenHuang"
SR = 48000


def read_audio(path, sr=SR):
    p = subprocess.run([FF, "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def rms_db(x):
    if len(x) == 0:
        return -120.0
    r = float(np.sqrt(np.mean(np.square(x))))
    return 20 * np.log10(max(r, 1e-12))


for lang, k in (("vi", 1), ("ja", 1), ("vi", 2), ("vi", 8), ("en", 8)):
    mp3 = B / lang / f"TK{k}_master_audio.mp3"
    tl = json.loads((B / lang / f"TK{k}_timeline.json").read_text(encoding="utf-8"))
    a = read_audio(mp3)
    n = len(a)
    total = n / SR
    last = tl["sentences"][-1]
    print(f"--- {lang}/TK{k}  total={total:.2f}s  timeline.total={tl['total']:.2f}s  "
          f"voice_end={tl['voice_end']:.2f}s  cau_cuoi=[{last['start']:.2f}..{last['end']:.2f}]")
    step = 100
    row = []
    for t in np.arange(max(0, total - 4.0), total, 0.25):
        i0 = int(t * SR)
        i1 = min(n, int((t + 0.1) * SR))
        row.append(f"{t:6.2f}s={rms_db(a[i0:i1]):6.1f}")
    print("   " + " | ".join(row))
    # max abs trong 0.1 s cuoi
    i0 = int((total - 0.1) * SR)
    print(f"   peak 0.1s cuoi = {20*np.log10(max(float(np.max(np.abs(a[i0:]))),1e-12)):.1f} dBFS")
    # diem muc toi thieu trong 1.5 s cuoi
    i0 = int((total - 1.5) * SR)
    seg = a[i0:]
    print(f"   max abs 1.5s cuoi = {20*np.log10(max(float(np.max(np.abs(seg))),1e-12)):.1f} dBFS")
