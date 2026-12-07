#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A14-style kiem tra khong mat giong tren 24 master audio TikTok JH.
- moi cau trong timeline: RMS trong cua so do > -45 dBFS => co giong
- phu duoi: timeline_end cach speech_end (RMS > -45 dBFS) <= 1.5 s
Doc file, khong sua file nao.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
B = ROOT / "02_SAN_XUAT" / "BayTamLyVaHanhVi" / "TikTok" / "TinNong_JensenHuang"
SR = 48000
THR = -45.0


def read_audio(path, sr=SR):
    p = subprocess.run([FF, "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def rms_db(x):
    if len(x) == 0:
        return -120.0
    r = float(np.sqrt(np.mean(np.square(x))))
    return 20 * np.log10(max(r, 1e-12))


bad = 0
print(f"{'lang/clip':<10} {'cau':>4} {'cau_im':>8} {'minRMS':>8} {'duoi(s)':>9} {'nen(dB)':>8}  ket")
for lang in ("vi", "en", "ja"):
    for k in range(1, 9):
        mp3 = B / lang / f"TK{k}_master_audio.mp3"
        tl = json.loads((B / lang / f"TK{k}_timeline.json").read_text(encoding="utf-8"))
        a = read_audio(mp3)
        n = len(a)
        quiet = []
        worst = 99.0
        for s in tl["sentences"]:
            a0 = int(s["start"] * SR)
            a1 = min(n, int(s["end"] * SR))
            seg = a[a0:a1]
            d = rms_db(seg)
            worst = min(worst, d)
            if d < THR:
                quiet.append((s["idx"], round(d, 1)))
        # phu duoi: speech_end = mau cuoi co RMS > -45 trong hop 50 ms
        hop = int(0.05 * SR)
        speech_end = 0.0
        for i in range(n - hop, 0, -hop):
            if rms_db(a[i:i + hop]) > THR:
                speech_end = i / SR
                break
        tail = float(tl["total"]) - speech_end
        # nen im lang: do RMS cua 200 ms im lang giua cac cau (neu co)
        gaps = [(tl["sentences"][i + 1]["start"] - tl["sentences"][i]["end"]) for i in range(len(tl["sentences"]) - 1)]
        gmax = max(gaps) if gaps else 0.0
        bg = 0.0
        if gmax > 0.25:
            i = int(np.argmax(gaps))
            a0 = int((tl["sentences"][i]["end"] + 0.05) * SR)
            a1 = min(n, int((tl["sentences"][i + 1]["start"] - 0.05) * SR))
            if a1 > a0:
                bg = rms_db(a[a0:a1])
        ok = (not quiet) and tail <= 1.5
        bad += not ok
        print(f"{lang+'/TK'+str(k):<10} {len(tl['sentences']):>4} {len(quiet):>8} {worst:>8.1f} "
              f"{tail:>9.2f} {bg:>8.1f}  {'OK' if ok else 'TRUOT ' + str(quiet[:4])}")
print("TRUOT:", bad)
