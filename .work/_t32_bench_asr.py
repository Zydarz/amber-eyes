#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Benchmark ASR tốc độ trên 120 s audio để chọn model."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

model_name = sys.argv[1] if len(sys.argv) > 1 else "base"
beam = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mp3 = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap32/xuat_ban/Tap32_master.mp3"
out = ROOT / ".work/_t32_bench.wav"
subprocess.run([str(FF), "-y", "-v", "error", "-ss", "600", "-to", "720", "-i", str(mp3),
                "-ac", "1", "-ar", "16000", str(out)], check=True)

from faster_whisper import WhisperModel
import numpy as np
import wave

m = WhisperModel(model_name, device="cpu", compute_type="int8")
with wave.open(str(out)) as w:
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
t0 = time.time()
segs, info = m.transcribe(a, language="vi", beam_size=beam, vad_filter=False, word_timestamps=True)
segs = list(segs)
dt = time.time() - t0
print(f"model={model_name} beam={beam} · 120 s audio → {dt:.1f}s  ({120/dt:.1f}x realtime) · {len(segs)} đoạn")
for s in segs[:3]:
    print("   ", s.start, s.end, s.text.strip()[:70])
