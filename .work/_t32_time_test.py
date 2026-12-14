#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo tốc độ ASR cửa sổ ngắn (chẩn đoán vì sao log không có dòng)."""
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path("D:/TEST/Gax/amber-eyes")
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from faster_whisper import WhisperModel  # noqa: E402

m = WhisperModel(sys.argv[1] if len(sys.argv) > 1 else "base", device="cpu", compute_type="int8", cpu_threads=4)
mp3 = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap32/xuat_ban/Tap32_master.mp3"
t0 = time.time()
for i in range(4):
    ss = i * 16.5
    to = ss + 20.5
    r = subprocess.run([str(FF), "-v", "error", "-ss", f"{ss:.3f}", "-to", f"{to:.3f}", "-i", str(mp3),
                        "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    ts = time.time()
    segs, _ = m.transcribe(x, language="vi", beam_size=1, vad_filter=False,
                            word_timestamps=True, condition_on_previous_text=False)
    segs = list(segs)
    nw = sum(len(s.words or []) for s in segs)
    print(f"win {i}: audio {len(x)/16000:.1f}s -> asr {time.time()-ts:.1f}s · {len(segs)} seg · {nw} từ", flush=True)
print(f"tổng {time.time()-t0:.1f}s")
