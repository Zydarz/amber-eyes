# -*- coding: utf-8 -*-
"""Đo đặc tính 11 track BGM có sẵn (assets/bgm) để map 'theo cảm xúc' cho Tap17/Tap18.

Đo: thời lượng · RMS dBFS · centroid phổ (Hz) · tỉ lệ năng lượng dưới 200 Hz (bass).
"""
import pathlib
import subprocess
import sys

import numpy as np
import soundfile as sf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
BGM = ROOT / "assets" / "bgm"

try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
except Exception:
    FF = "ffmpeg"


def read48k(p):
    cmd = [FF, "-y", "-i", str(p), "-ar", "48000", "-ac", "1", "-f", "f32le", "-"]
    out = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True)
    return np.frombuffer(out.stdout, dtype=np.float32).copy()


def stats(p):
    x = read48k(p)
    dur = len(x) / 48000.0
    rms = 20 * np.log10(float(np.sqrt(np.mean(x ** 2))) + 1e-9)
    n = min(len(x), 48000 * 30)
    seg = x[:n] * np.hanning(n)
    X = np.abs(np.fft.rfft(seg))
    f = np.fft.rfftfreq(n, 1 / 48000)
    cen = float((f * X).sum() / (X.sum() + 1e-9))
    low = float(X[f < 200].sum() / (X.sum() + 1e-9))
    peak = 20 * np.log10(float(np.max(np.abs(x))) + 1e-9)
    return dur, rms, cen, low, peak


print("%-28s %7s %8s %9s %8s %8s" % ("file", "dur_s", "rms_dB", "centroid", "low200", "peak_dB"))
for f in sorted(BGM.glob("*.mp3")):
    try:
        d, r, c, lo, pk = stats(f)
        print("%-28s %7.1f %8.1f %9.0f %8.2f %8.1f" % (f.name, d, r, c, lo, pk))
    except Exception as e:  # noqa: BLE001
        print(f.name, "LOI", e)
