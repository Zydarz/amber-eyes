#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""In các câu cuối của timeline + ASR phần đuôi audio master để so."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
FP = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def decode_seg(path, ss, to):
    r = subprocess.run([str(FF), "-v", "error", "-ss", str(ss), "-to", str(to), "-i", str(path),
                        "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main():
    for suf, lab in (("", "VI"), ("_EN", "EN"), ("_JA", "JA")):
        t = json.load(open(ROOT / f".work/timeline_s{suf}_t32.json", encoding="utf-8"))
        mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
        dur = subprocess.run([str(FP), "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", str(mp3)], capture_output=True, text=True).stdout.strip()
        print(f"===== {lab} · timeline total {t['total']} · mp3 {float(dur):.2f}")
        for it in t["items"][-8:]:
            print(f"   TL {it['id']:<9} {it['start']:8.2f}-{it['end']:8.2f}  {it['text'][:66]}")
        print("   acts:", {k: (round(v[0], 1), round(v[1], 1)) for k, v in t["acts"].items()})
        # đoán các đoạn có giọng ở 60 s cuối file
        x = decode_seg(mp3, float(dur) - 75, float(dur))
        n = int(16000 * 0.05)
        m = len(x) // n
        db = 20 * np.log10(np.maximum(np.sqrt((x[: m * n].reshape(m, n) ** 2).mean(axis=1)), 1e-6))
        thr = np.percentile(db, 10) + 0.45 * (np.percentile(db, 99) - np.percentile(db, 10))
        segs, t0 = [], None
        for i, v in enumerate(db):
            if v > thr and t0 is None:
                t0 = i
            elif v <= thr and t0 is not None:
                if (i - t0) * 0.05 > 0.4:
                    segs.append((float(dur) - 75 + t0 * 0.05, float(dur) - 75 + i * 0.05))
                t0 = None
        print(f"   đoạn có giọng ở 75 s cuối: {len(segs)}")
        for a, b in segs:
            print(f"      {a:8.2f}–{b:8.2f}  ({b-a:.2f}s)")


if __name__ == "__main__":
    main()
