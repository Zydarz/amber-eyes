#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ASR toàn bộ audio master Tập 32 (VI/EN/JA) — lấy mốc từ theo từ để canh timeline.

Dùng: py -3 .work/_t32_asr_full.py vi en ja
Kết quả: .work/_t32_asr_words_<lang>.json  = [{"w":..., "s":..., "e":...}, ...]
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
LANG = {"vi": "vi", "en": "en", "ja": "ja"}


def decode(path):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000",
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main():
    import os
    model_name = sys.argv[1] if sys.argv[1] not in ("vi", "en", "ja") else "small"
    langs = [a for a in sys.argv[1:] if a in SUF] or ["vi", "en", "ja"]
    tag = os.environ.get("AE_ASR_TAG", "")
    from faster_whisper import WhisperModel
    model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=4)
    for lang in langs:
        suf = SUF[lang]
        mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
        dst = ROOT / f".work/_t32_asr_words{tag}_{lang}.json"
        if dst.exists():
            print(f"[{lang}] đã có {dst.name} · bỏ qua")
            continue
        x = decode(mp3)
        t0 = time.time()
        segs, info = model.transcribe(x, language=LANG[lang], beam_size=1, vad_filter=False,
                                      word_timestamps=True, condition_on_previous_text=False)
        words = []
        for s in segs:
            for w in (s.words or []):
                txt = (w.word or "").strip()
                if txt:
                    words.append({"w": txt, "s": round(float(w.start), 3), "e": round(float(w.end), 3)})
        dst.write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
        print(f"[{lang}] {len(x)/16000:.1f}s audio → {len(words)} từ · {time.time()-t0:.0f}s · {dst.name}")


if __name__ == "__main__":
    main()
