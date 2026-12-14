#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo ĐỘ LỆCH timeline → audio master bằng tương quan chéo mặt nạ giọng nói."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
SR = 16000
HOP = 0.01                      # 100 Hz lưới thời gian
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def decode(path):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def speech_env_hz(x):
    """Năng lượng dải giọng 1,2–4 kHz, làm mượt 50 ms, rồi lấy mẫu ở 100 Hz."""
    sos = butter(4, [1200, 4000], btype="bandpass", fs=SR, output="sos")
    y = sosfiltfilt(sos, x)
    e = np.abs(hilbert(y))
    k = int(SR * 0.05)
    e = np.convolve(e, np.ones(k) / k, mode="same")
    per = int(SR * HOP)
    m = len(e) // per
    return e[: m * per].reshape(m, per).mean(axis=1).astype(np.float32)


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "vi"
    win = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0
    suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
    tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8"))
    mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
    x = decode(mp3)
    dur = len(x) / SR
    A = speech_env_hz(x)
    lo, hi = np.percentile(A, 10), np.percentile(A, 99.5)
    A = np.clip((A - lo) / max(hi - lo, 1e-9), 0, 1).astype(np.float32)

    n = int((tl["total"] + 300) / HOP)
    E = np.zeros(n, np.float32)
    for it in tl["items"]:
        a, b = int(it["start"] / HOP), int(it["end"] / HOP)
        E[a:b] = 1.0

    lags = np.arange(-120, 121, 1)
    rows = []
    half = win / 2
    t0 = half + 5
    while t0 < min(dur, tl["total"]) - half - 5:
        i0, i1 = int((t0 - half) / HOP), int((t0 + half) / HOP)
        seg = A[i0:i1]
        best = None
        for L in lags:
            j = int((t0 - half + L) / HOP)
            e = E[j:j + len(seg)]
            if len(e) != len(seg):
                continue
            s = float(np.dot(seg, e))
            if best is None or s > best[1]:
                best = (int(L), s)
        if best:
            rows.append((t0, best[0], best[1]))
        t0 += win / 2
    print(f"[{lang}] mp3 {dur:.1f}s · timeline {tl['total']}s · {len(rows)} cửa sổ · lag={lags[0]}..{lags[-1]}s")
    for t, L, s in rows:
        print(f"    t={t:8.1f}  lệch={L:+7.1f}s  (điểm tương quan {s:8.1f})")
    if rows:
        Ls = np.array([r[1] for r in rows])
        print(f"    lệch: đầu {Ls[0]:+.1f} · 1/4 {Ls[len(Ls)//4]:+.1f} · giữa {Ls[len(Ls)//2]:+.1f} · cuối {Ls[-1]:+.1f}")


if __name__ == "__main__":
    main()
