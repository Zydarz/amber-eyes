#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo F0 (median) cho TOÀN BỘ clip giọng mẫu VoxCPM2 — phục vụ chọn cast G9 cho Tập 36.

Đo tất định bằng autocorrelation, CÙNG thuật toán với estimate_f0() trong
generate_higgs_prod_t*.py ⇒ số liệu dùng để dự đoán F0 trên bản đọc (G9).

    /Users/duonganhhai/ai/.venv/bin/python .work/_f0_scan_refs_t36.py
"""
import json
import pathlib
import sys
import wave

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
WORK = ROOT / ".work"


def estimate_f0(wav_path):
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    fl, hop = int(sr * 0.04), int(sr * 0.01)
    mn, mx = int(sr / 450), int(sr / 60)
    out = []
    for i in range(0, len(data) - fl, hop):
        f = data[i:i + fl]
        if np.std(f) < 0.01:
            continue
        c = np.correlate(f, f, mode='full')[fl - 1:]
        if len(c) <= mx:
            continue
        pk = np.argmax(c[mn:mx]) + mn
        if c[0] > 0 and c[pk] / c[0] > 0.4:
            out.append(sr / pk)
    return float(np.median(out)) if out else 0.0


GROUPS = {
    "VI": [ASSETS / "voice_ref_voxcpm2", ASSETS / "voice_ref_voxcpm2_dc",
           ASSETS / "voice_ref_voxcpm2_dc2", ASSETS / "voice_ref_voxcpm2_dc3",
           ASSETS / "voice_ref_voxcpm2_g9", ASSETS / "voice_ref_voxcpm2_extra"],
    "EN": [ASSETS / "voice_ref_voxcpm2_en", ASSETS / "voice_ref_voxcpm2_en2",
           WORK / "kaggle_higgs" / "dataset_voxcpm2_en"],
    "JA": [ASSETS / "voice_ref_voxcpm2_ja", ASSETS / "voice_ref_voxcpm2_ja2",
           ASSETS / "voice_ref_voxcpm2_ja3",
           WORK / "kaggle_higgs" / "dataset_voxcpm2_ja"],
}

rows = {}
for lang, dirs in GROUPS.items():
    rows[lang] = {}
    for d in dirs:
        if not d.exists():
            continue
        for w in sorted(d.glob("*.wav")):
            if w.stem in ("W6_LOW_S20", "W6_LOW_S25", "W6_LOW_S30", "W6_LOW_S35", "W6_LOW_S40",
                          "W6_LOW_PS15", "W6_LOW_PS20", "W6_LOW_PS25", "W6_LOW_PS30"):
                continue  # biến thể phase vocoder / PSOLA — G9 cấm dùng
            try:
                f0 = estimate_f0(w)
            except Exception as e:
                print(f"  !! {w}: {e}")
                continue
            key = w.stem
            if key in rows[lang] and rows[lang][key] > f0:
                continue
            rows[lang][key] = f0

out = WORK / "_f0_refs_scan_t36.json"
out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Saved: {out}\n")

for lang in ("VI", "EN", "JA"):
    print(f"=== {lang} — F0 median (Hz), sắp xếp tăng dần ===")
    items = sorted(rows[lang].items(), key=lambda kv: kv[1])
    for k, v in items:
        if v <= 0:
            continue
        print(f"  {v:7.1f}  {k}")
    print()
