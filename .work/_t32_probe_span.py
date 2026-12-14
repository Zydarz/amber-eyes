#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo trực tiếp đầu/cuối lời của vài câu trong audio master (ngưỡng THÍCH ỨNG cục bộ),
để biết thời lượng thật của câu là bao nhiêu."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SR = 16000
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def decode(path, ss, to):
    r = subprocess.run([str(FF), "-v", "error", "-ss", f"{ss:.3f}", "-to", f"{to:.3f}", "-i", str(path),
                        "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def voice_span(x, ss):
    """Trả về (onset, offset) tuyệt đối của lời trong x, dùng ngưỡng thích ứng cục bộ."""
    sos = butter(4, [250, 3800], btype="bandpass", fs=SR, output="sos")
    y = sosfiltfilt(sos, x)
    e = np.abs(hilbert(y))
    k = int(SR * 0.03)
    e = np.convolve(e, np.ones(k) / k, mode="same")
    per = int(SR * 0.02)
    m = len(e) // per
    env = e[: m * per].reshape(m, per).mean(axis=1)
    db = 20 * np.log10(np.maximum(env, 1e-9))
    # sàn cục bộ = trung vị cửa sổ 5 s
    w = 250
    floor = np.array([np.percentile(db[max(0, i - w):i + w], 25) for i in range(len(db))])
    thr = floor + 9.0
    on = db > thr
    idx = np.where(on)[0]
    if len(idx) == 0:
        return None
    return ss + idx[0] * 0.02, ss + idx[-1] * 0.02


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "en"
    suf = SUF[lang]
    mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
    al = [r for r in json.loads((ROOT / f".work/_t32_align_{lang}.json").read_text(encoding="utf-8")) if r.get("ok")]
    pick = [1, 5, 30, 60, 90, 120, 150, 180, 210, 235]
    print(f"[{lang}] đo trực tiếp {len(pick)} câu")
    for k in pick:
        r = al[k]
        a = r["asr_start"]
        b = r["asr_end"]
        old_end = r["start"] + r["dur_old"]
        ss = max(0, a - 2.0)
        to = min(a + r["dur_old"] + 4.0, b + 4.0)
        x = decode(mp3, ss, to)
        sp = voice_span(x, ss)
        if not sp:
            print(f"  {r['id']:<9} không đo được")
            continue
        on, off = sp
        print(f"  {r['id']:<9} asr {a:8.2f}→{b:8.2f} | ĐO {on:8.2f}→{off:8.2f} "
              f"(thời lượng đo {off-on:5.2f}s) | cũ {r['dur_old']:5.2f}s | "
              f"Δ đầu {on-a:+.2f} Δ cuối(đo−asr) {off-b:+.2f} Δ cuối(đo−cũ) {off-old_end:+.2f}")


if __name__ == "__main__":
    main()
