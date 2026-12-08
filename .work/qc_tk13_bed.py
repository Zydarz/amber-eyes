#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo mức NHẠC NỀN thật trong master TikTok Tập 13 (dùng stem để biết chỗ nào không có lời).

Mục đích: cổng T6 (silencedetect −60 dB) chỉ chứng minh "không câm tuyệt đối"; nó KHÔNG
chứng minh nhạc nền không lấn lời. Ở đây đo:
  · mức lời  = trung vị dBFS các cửa sổ 50 ms CÓ lời (theo stem)
  · mức nền  = trung vị dBFS các cửa sổ 50 ms KHÔNG có lời (theo stem)
  · chênh lệch (dB). Mục tiêu 20–40 dB (nền nghe rõ nhưng không lấn).

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk13_bed.py
"""
import json
import pathlib
import subprocess

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 48000
LANG = {"vi": "Tap13", "en": "Tap13_EN", "ja": "Tap13_JA"}
HOP = int(0.05 * SR)


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ar", str(SR), "-ac", "1",
                        "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def win_db(x):
    n = len(x) // HOP
    x = x[:n * HOP].reshape(n, HOP)
    rms = np.sqrt(np.mean(x ** 2, axis=1) + 1e-12)
    return 20 * np.log10(rms + 1e-12)


out = {}
for lang, folder in LANG.items():
    print(f"\n=== {lang.upper()}")
    rows = []
    for tk in range(1, 7):
        cid = f"TK{tk}"
        base = ROOT / "02_SAN_XUAT/TIKTOK" / folder
        m = win_db(load(base / f"master_audio_{cid}.mp3"))
        s = win_db(load(base / f"{cid}_voice_stem.mp3"))
        n = min(len(m), len(s))
        m, s = m[:n], s[:n]
        voiced = s > -45
        # biên: bỏ 0,3 s đầu/cuối mỗi đoạn để không dính fade
        speech = float(np.median(m[voiced]))
        bed = float(np.median(m[~voiced]))
        diff = speech - bed
        ok = 20.0 <= diff <= 42.0
        print(f"  {cid}: lời {speech:6.1f} dB · nền {bed:6.1f} dB · chênh {diff:5.1f} dB  {'OK' if ok else 'XEM LẠI'}")
        rows.append({"clip": cid, "speech_db": round(speech, 1), "bed_db": round(bed, 1),
                     "diff_db": round(diff, 1), "ok": ok})
    out[lang] = rows

(HERE / "qc_bed_tk13.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
