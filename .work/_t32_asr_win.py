#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ASR CỬA SỔ NGẮN trên master mp3 (H30) — dựng timeline từ audio thật.

H30: ASR trên cả file dài (> 55 s) có thể IM LẶNG bỏ mất đuôi ⇒ phải chạy theo
cửa sổ 20,5 s, overlap 4 s, cửa sổ cuối neo vào cuối file, khử trùng theo
(text, mốc) < 0,6 s. Giải mã bằng f32le.

Dùng: py -3 .work/_t32_asr_win.py vi en ja
Ra: .work/_t32_asr_win_<lang>.json = [{"w":..., "s":..., "e":...}, ...]
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
FP = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
LANG = {"vi": "vi", "en": "en", "ja": "ja"}
WIN, OVER, SR = 20.5, 4.0, 16000


def decode(path, ss=None, to=None):
    cmd = [str(FF), "-v", "error"]
    if ss is not None:
        cmd += ["-ss", f"{ss:.3f}"]
    if to is not None:
        cmd += ["-to", f"{to:.3f}"]
    cmd += ["-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def dur_of(path):
    return float(subprocess.run([str(FP), "-v", "error", "-show_entries", "format=duration",
                                 "-of", "default=nw=1:nk=1", str(path)],
                                capture_output=True, text=True).stdout.strip())


def main():
    model_name = sys.argv[1] if sys.argv[1] not in SUF else "small"
    langs = [a for a in sys.argv[1:] if a in SUF] or ["vi", "en", "ja"]
    from faster_whisper import WhisperModel
    model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=4)
    for lang in langs:
        suf = SUF[lang]
        mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
        dst = ROOT / f".work/_t32_asr_win_{lang}.json"
        D = dur_of(mp3)
        # cửa sổ: bước WIN-OVER, cửa sổ cuối neo vào cuối file
        starts = []
        t = 0.0
        while t < D - 1.0:
            starts.append(t)
            t += WIN - OVER
        last = max(0.0, D - WIN)
        if not starts or abs(starts[-1] - last) > 0.05:
            starts.append(last)
        t0 = time.time()
        allw = []
        for i, s in enumerate(starts):
            e = min(D, s + WIN)
            x = decode(mp3, s, e)
            if len(x) < SR * 0.3:
                continue
            segs, _ = model.transcribe(x, language=LANG[lang], beam_size=1, vad_filter=False,
                                       word_timestamps=True, condition_on_previous_text=False)
            for sg in segs:
                for w in (sg.words or []):
                    t_ = (w.word or "").strip()
                    if not t_:
                        continue
                    allw.append({"w": t_, "s": round(s + float(w.start), 3), "e": round(s + float(w.end), 3),
                                 "_win": i})
            if (i + 1) % 20 == 0:
                print(f"  [{lang}] cửa sổ {i+1}/{len(starts)} · {time.time()-t0:.0f}s", flush=True)
        # khử trùng: cùng text + mốc gần nhau (< 0,6 s) ⇒ giữ 1
        allw.sort(key=lambda w: w["s"])
        out = []
        for w in allw:
            dup = False
            for p in out[-6:]:
                if p["w"] == w["w"] and abs(p["s"] - w["s"]) < 0.6:
                    dup = True
                    break
            if not dup:
                out.append(w)
        dst.write_text(json.dumps([{k: w[k] for k in ("w", "s", "e")} for w in out], ensure_ascii=False),
                       encoding="utf-8")
        last_word = max((w["e"] for w in out), default=0)
        print(f"[{lang}] {D:.1f}s · {len(starts)} cửa sổ · {len(out)} từ · "
              f"từ cuối {last_word:.1f}s (dư đuôi {D-last_word:.1f}s) · {time.time()-t0:.0f}s → {dst.name}",
              flush=True)


if __name__ == "__main__":
    main()
