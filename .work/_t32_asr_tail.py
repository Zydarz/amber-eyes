#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ASR đuôi audio master Tập 32 để xác định nội dung thực tế ở cuối file."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SEG = {"vi": (2030, 2121.7, "VI"), "en": (1895, 1962.1, "EN"), "ja": (2260, 2360.1, "JA")}


def _wav_array(path):
    import wave
    import numpy as np
    with wave.open(str(path)) as w:
        n = w.getnframes()
        raw = w.readframes(n)
        sr = w.getframerate()
        assert w.getsampwidth() == 2 and w.getnchannels() == 1, (w.getsampwidth(), w.getnchannels())
        return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def main():
    from faster_whisper import WhisperModel
    model = WhisperModel(sys.argv[1] if len(sys.argv) > 1 else "base", device="cpu", compute_type="int8")
    for key, (ss, to, lab) in SEG.items():
        suf = {"vi": "", "en": "_EN", "ja": "_JA"}[key]
        mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
        out = ROOT / f".work/_t32_asr_{key}.wav"
        subprocess.run([str(FF), "-y", "-v", "error", "-ss", str(ss), "-to", str(to), "-i", str(mp3),
                        "-ac", "1", "-ar", "16000", str(out)], check=True)
        segs, info = model.transcribe(_wav_array(out),
                                      language={"vi": "vi", "en": "en", "ja": "ja"}[key],
                                      beam_size=5, vad_filter=False)
        print(f"===== {lab} · {ss}–{to}s")
        for s in segs:
            print(f"   [{s.start + ss:8.2f} → {s.end + ss:8.2f}]  {s.text.strip()}")
        print()


if __name__ == "__main__":
    main()
