#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi phần ĐUÔI của audio master: có lời/silence/nhạc, cắt cụt hay không."""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
SR = 16000


def decode(path):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main():
    for suf in ("", "_EN", "_JA"):
        p = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
        x = decode(p)
        dur = len(x) / SR
        n = int(SR * 0.05)
        m = len(x) // n
        env = np.sqrt((x[: m * n].reshape(m, n) ** 2).mean(axis=1))
        db = 20 * np.log10(np.maximum(env, 1e-6))
        floor = np.percentile(db, 10)
        thr = floor + 0.45 * (np.percentile(db, 99) - floor)
        sp = db > thr
        last_speech = np.max(np.where(sp)[0]) * 0.05 if sp.any() else -1
        # các đoạn 5 s gần cuối
        print(f"--- Tap32{suf or '_VI'}.mp3 · dài {dur:.2f}s")
        t = dur - 70
        while t < dur:
            a = int(t / 0.05)
            b = int(min(dur, t + 10) / 0.05)
            if a >= len(db):
                break
            seg = db[a:b]
            print(f"    {t:8.1f}–{min(dur, t+10):8.1f}s  max {seg.max():6.1f} dB · TB {seg.mean():6.1f} dB · "
                  f"{'CÓ GIỌNG' if (seg > thr).any() else 'im lặng/nhạc'}")
            t += 10
        print(f"    lời cuối cùng trong file: {last_speech:.2f}s · đuôi sau đó {dur - last_speech:.2f}s")
        # đo chính xác ngay trước khi file kết thúc
        tail5 = db[-100:]
        print(f"    5 s cuối: max {tail5.max():.1f} dB (ngưỡng giọng {thr:.1f} dB) → "
              f"{'đang có giọng ⇒ CẮT CỤT' if tail5.max() > thr else 'đã tắt dần ⇒ kết thúc sạch'}")


if __name__ == "__main__":
    main()
