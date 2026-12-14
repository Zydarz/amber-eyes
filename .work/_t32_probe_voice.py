#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm chứng độ dài câu: so TỔNG thời gian có giọng (đo bằng envelope dải giọng)
với tổng thời lượng câu theo timeline cũ và theo ASR."""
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


def decode(path):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "en"
    suf = SUF[lang]
    mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
    x = decode(mp3)
    sos = butter(4, [300, 3400], btype="bandpass", fs=SR, output="sos")
    y = sosfiltfilt(sos, x)
    e = np.abs(hilbert(y))
    k = int(SR * 0.02)
    e = np.convolve(e, np.ones(k) / k, mode="same")
    per = int(SR * 0.02)
    m = len(e) // per
    env = e[: m * per].reshape(m, per).mean(axis=1)
    db = 20 * np.log10(np.maximum(env, 1e-9))
    # ngưỡng: giọng nằm cao hơn nền rất nhiều
    thr = np.percentile(db, 10) + 0.45 * (np.percentile(db, 99.5) - np.percentile(db, 10))
    voice = db > thr
    # bỏ các đoạn ngắn < 0,25 s (tiếng vọng/nhiễu)
    t_voice = 0.0
    i = 0
    while i < len(voice):
        if voice[i]:
            j = i
            while j < len(voice) and voice[j]:
                j += 1
            if (j - i) * 0.02 >= 0.25:
                t_voice += (j - i) * 0.02
            i = j
        else:
            i += 1
    tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8"))
    s_old = sum(i["end"] - i["start"] for i in tl["items"])
    al = json.loads((ROOT / f".work/_t32_align_{lang}.json").read_text(encoding="utf-8"))
    ok = [r for r in al if r.get("ok")]
    s_asr = sum(r["asr_dur"] for r in ok)
    print(f"[{lang}] file {len(x)/SR:.1f}s")
    print(f"  tổng thời gian CÓ GIỌNG (đo envelope) : {t_voice:8.1f}s")
    print(f"  tổng thời lượng câu theo timeline cũ     : {s_old:8.1f}s")
    print(f"  tổng thời lượng câu theo ASR            : {s_asr:8.1f}s")
    print(f"  chênh ASR − cũ: {s_asr - s_old:+.1f}s ({(s_asr-s_old)/s_old*100:+.2f}%)")


if __name__ == "__main__":
    main()
