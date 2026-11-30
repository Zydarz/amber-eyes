#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — ĐÓNG GÓI giọng mẫu N1 (nam trẻ) mới cho VI/EN/JA.

Đọc .work/n1_t30_sweep.json (do .work/sweep_n1_t30.py sinh) → chọn take → chuẩn hoá
loudnorm −18 LUFS (TP −1,5) → đo F0/LUFS/TP/CER → ghi vào assets/ + dataset EN/JA.

TÊN FILE (check_ref_lang của .work/higgs_paths.py):
  VI: W_MALE_YOUNG_T30.wav        (KHÔNG hậu tố ngôn ngữ)
  EN: W_MALE_YOUNG_T30_EN.wav
  JA: W_MALE_YOUNG_T30_JA.wav

VX9: KHÔNG ghi đè clip đã duyệt (W_MALE_YOUNG*.wav cũ) — tạo file MỚI có hậu tố T30.

Chạy:
  /Users/duonganhhai/ai/.venv/bin/python .work/pack_n1_t30.py
"""
from __future__ import annotations

import json
import pathlib
import shutil
import sys

import numpy as np
import soundfile as sf

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from generate_unified_voice import loudnorm_18lufs, lufs_tp, asr_cer  # noqa: E402

SWEEP = HERE / "n1_t30_sweep.json"
REPORT = HERE / "n1_voice_t30_report.json"
RAW_DIR = HERE / "voxcpm_raw" / "N1_T30"

ASSETS = {
    "vi": ROOT / "assets" / "voice_ref_voxcpm2_extra",
    "en": ROOT / "assets" / "voice_ref_voxcpm2_en",
    "ja": ROOT / "assets" / "voice_ref_voxcpm2_ja",
}
NAME = {"vi": "W_MALE_YOUNG_T30.wav", "en": "W_MALE_YOUNG_T30_EN.wav", "ja": "W_MALE_YOUNG_T30_JA.wav"}
DATASET = {"en": HERE / "kaggle_higgs" / "dataset_voxcpm2_en",
           "ja": HERE / "kaggle_higgs" / "dataset_voxcpm2_ja"}


def f0_wide(path, lo=70.0, hi=500.0):
    """F0 trung vị dải rộng (đo được cả giọng nữ cao — lesson: measure_f0 trần 343 Hz)."""
    x, sr = sf.read(str(path))
    if x.ndim > 1:
        x = x.mean(axis=1)
    wins = []
    fl, hop = int(0.04 * sr), int(0.02 * sr)
    lo_lag, hi_lag = int(sr / hi), int(sr / lo)
    for i in range(0, len(x) - fl, hop):
        fr = x[i:i + fl]
        if np.sqrt(np.mean(fr ** 2)) < 0.005:
            continue
        fr = fr - fr.mean()
        c = np.correlate(fr, fr, "full")[fl - 1:]
        if c[0] <= 0:
            continue
        seg = c[lo_lag:hi_lag]
        if len(seg) == 0:
            continue
        k = int(np.argmax(seg)) + lo_lag
        if 0 < k < len(c) - 1:
            a, b, cc = c[k - 1], c[k], c[k + 1]
            den = (a - 2 * b + cc)
            if den != 0:
                k = k + 0.5 * (a - cc) / den
        wins.append(sr / k)
    return float(np.median(wins)) if wins else 0.0


def main() -> int:
    if not SWEEP.exists():
        print("Chưa có .work/n1_t30_sweep.json — chạy .work/sweep_n1_t30.py trước.")
        return 1
    sweep = json.loads(SWEEP.read_text(encoding="utf-8"))
    choice = sweep.get("_choice") or {}
    if not choice:
        print("Sweep chưa có lựa chọn take — chạy lại sweep.")
        return 1

    out = {}
    for lang in ("vi", "en", "ja"):
        seed = choice.get(lang)
        if seed is None:
            print(f"[{lang}] không có take được chọn — bỏ qua.")
            continue
        raw = RAW_DIR / f"{lang}_s{seed}.wav"
        if not raw.exists():
            print(f"[{lang}] thiếu raw {raw}")
            continue
        text = (RAW_DIR / f"{lang}_s{seed}.txt").read_text(encoding="utf-8")
        dst = ASSETS[lang] / NAME[lang]
        x, sr = sf.read(str(raw), dtype="float32")
        loudnorm_18lufs(x, sr, dst, tag=f"n1t30_{lang}")
        (dst.with_suffix(".txt")).write_text(text, encoding="utf-8")

        f0 = f0_wide(dst)
        y, sr2 = sf.read(str(dst), dtype="float32")
        i_lufs, tp = lufs_tp(dst)
        dur = len(y) / sr2
        hyp, cer = asr_cer(dst, text, lang)

        if lang in DATASET:
            DATASET[lang].mkdir(parents=True, exist_ok=True)
            shutil.copy2(dst, DATASET[lang] / NAME[lang])
            shutil.copy2(dst.with_suffix(".txt"), DATASET[lang] / NAME[lang].replace(".wav", ".txt"))
            print(f"  → chép dataset_voxcpm2_{lang}/{NAME[lang]}")

        out[lang] = {"seed": seed, "file": str(dst.relative_to(ROOT)), "f0": round(f0, 1),
                     "seconds": round(dur, 2), "lufs": i_lufs, "tp_dbfs": tp,
                     "cer_pct": cer, "asr": hyp, "text": text}
        print(f"[{lang.upper()}] seed {seed} → {dst.name} · F0 {f0:.1f} Hz · {dur:.2f}s · "
              f"I {i_lufs} LUFS · TP {tp} dBFS · CER {cer}%")
        print(f"    ASR: {hyp[:160]}")

    REPORT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nGhi: {REPORT.relative_to(ROOT)}")
    print("Tiếp: cập nhật bảng gán vai T30 (N1) rồi sinh lại 10 câu N1.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
