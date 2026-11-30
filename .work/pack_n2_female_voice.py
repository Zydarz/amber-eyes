#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn take giọng nữ trẻ tốt nhất + nâng cao độ TD-PSOLA về đúng F0 bản VI + đóng gói.

    /Users/duonganhhai/ai/.venv/bin/python .work/pack_n2_female_voice.py

BỐI CẢNH (Tập 30, vai N2 = Hoàng Thị Yến — "nữ trẻ"):
  N2 đứng liền kề Chuyên gia C ⇒ G9 đòi ≥ 4 nửa cung. F0 đo trên bản đọc:
  C_VI ≈ 207 Hz · C_EN ≈ 186 Hz · C_JA ≈ 228,6 Hz ⇒ N2 phải ≥ 261 / ≥ 234 / ≥ 288 Hz.
  Bản VI = W5_HIGH.wav (F0 289,2 Hz, đã qua V1–V8). Bản EN/JA sinh bằng VoxCPM2 từ
  CÙNG prompt với W5_HIGH nhưng F0 tự nhiên thấp hơn (EN ~170–225 Hz, JA ~235–264 Hz)
  ⇒ chọn take CAO NHẤT rồi TD-PSOLA nâng về đúng F0 bản VI ⇒
     · G14b: lệch 0 nc so với VI ⇒ đúng "cùng một người" ở cả 3 ngôn ngữ;
     · G9: JA đạt 12·log2(289,2/228,6) = 4,08 nc ✅ · EN 7,65 nc ✅ · VI 6,2 nc ✅.

CÔNG CỤ: dùng lại đúng hàm TD-PSOLA của `.work/g9_psola_shift.py` (giữ nguyên đoạn
waveform, không cắt im lặng) — file đó KHÔNG bị sửa: script này chỉ nạp phần ĐỊNH
NGHĨA HÀM của nó (cắt tại mốc "# chạy") rồi exec.

Xuất:
  assets/voice_ref_voxcpm2_en/W5_HIGH_EN.wav (+ .txt) + .work/kaggle_higgs/dataset_voxcpm2_en/
  assets/voice_ref_voxcpm2_ja/W5_HIGH_JA.wav (+ .txt) + .work/kaggle_higgs/dataset_voxcpm2_ja/
  .work/female_young_voice_report.json (F0, LUFS, TP, CER, số nửa cung lệch VI)
"""
from __future__ import annotations

import ast
import json
import pathlib
import shutil
import sys

import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))
from generate_unified_voice import (  # noqa: E402
    norm_24k_mono, trim_silence, measure_f0, loudnorm_18lufs, lufs_tp, asr_cer,
)

RAW_DIR = WORK / "voxcpm_raw" / "FEMALE_YOUNG"
REPORT = WORK / "female_young_voice_report.json"
VI_CLIP = ROOT / "assets" / "voice_ref_voxcpm2_g9" / "W5_HIGH.wav"
VI_NAME = "W5_HIGH"
LANG_DIR = {"en": "voice_ref_voxcpm2_en", "ja": "voice_ref_voxcpm2_ja"}
TARGET_F0 = 300.0   # Hz — mục tiêu cao độ cho EN/JA (biên cho trôi F0 khi Higgs clone)

TEXTS = {
    "en": ("Those years at Trenton base, we grew familiar with the straight roads and the silent "
           "corridors. Every morning everyone paused at the brass plaque above the main gate, and "
           "nobody ever mentioned what had happened afterwards. I still remember the face of the "
           "night watchman on that final night."),
    "ja": ("トレントン基地で過ごした年月、私たちはまっすぐな道筋と静かな廊下には慣れていました。"
           "毎朝、全員が正面玄関の真鍮の銘板の前で立ち止まり、そのあとに何が起きたかについて、"
           "誰も口を利しませんでした。私は最後の夜の夜勤兵の顔を、いまでも鮮明に覚えています。"),
}


def load_psola():
    """Nạp phần ĐỊNH NGHĨA HÀM của g9_psola_shift.py (không chạy phần 'chạy')."""
    src = (WORK / "g9_psola_shift.py").read_text(encoding="utf-8-sig")
    marker = "# ------------------------------------------------------------------ chay"
    if marker in src:
        src = src[:src.index(marker)]
    tree = ast.parse(src)
    ns = {"__name__": "g9_psola_lib", "__file__": str(WORK / "g9_psola_shift.py")}
    exec(compile(tree, "g9_psola_shift.py", "exec"), ns)
    return ns["psola_pitch_shift"], ns["read_wav"], ns["write_wav"], ns["f0_p2"]


def f0_wide(x, sr, fmin=70.0, fmax=500.0):
    """F0 trung vị theo autocorrelation, DẢI RỘNG (70–500 Hz).

    `measure_f0` của generate_unified_voice giới hạn trần 343 Hz ⇒ giọng nữ cao
    (>343 Hz) bị đo sai (báo ~192–308 Hz thay vì ~358 Hz) ⇒ phải dùng dải rộng
    khi chọn take và tính lệch cao độ.
    """
    win = int(sr * 0.045)
    hop = int(sr * 0.01)
    lo, hi = int(sr / fmax), int(sr / fmin)
    vals = []
    for s in range(0, len(x) - win, hop):
        f = x[s:s + win]
        if np.sqrt((f ** 2).mean()) < 0.02:
            continue
        f = f - f.mean()
        n = len(f)
        nfft = 1 << int(np.ceil(np.log2(2 * n)))
        F = np.fft.rfft(f, nfft)
        ac = np.fft.irfft(F * np.conj(F), nfft)[:n]
        if ac[0] <= 0:
            continue
        a = ac / ac[0]
        k = lo + int(np.argmax(a[lo:hi]))
        if a[k] < 0.30:
            continue
        vals.append(sr / k)
    return float(np.median(vals)) if vals else 0.0


def main():
    psola_pitch_shift, read_wav, write_wav, f0_p2 = load_psola()

    y_vi, sr_vi = sf.read(str(VI_CLIP), dtype="float32")
    vi_f0 = f0_wide(y_vi, sr_vi)
    print(f"Bản VI: {VI_CLIP.name} · F0 {vi_f0:.1f} Hz (đo dải rộng)\n")

    report = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else {}

    for lang in ("en", "ja"):
        raws = sorted(RAW_DIR.glob(f"{lang}_s*.wav"))
        if not raws:
            print(f"!! Không có take nào cho {lang.upper()} — bỏ qua.")
            continue
        scored = []
        for r in raws:
            x, sr = read_wav(r)
            scored.append((f0_wide(x, sr), r, x, sr))
        # Ưu tiên take KHÔNG cần dịch cao độ và gần F0 bản VI nhất (G14b ≤ 2 nc).
        # Nếu bắt buộc phải dịch ⇒ thử TD-PSOLA; nếu TD-PSOLA lỗi (không đủ pitch
        # marks) ⇒ thử take tiếp theo.
        scored.sort(key=lambda t: (0 if abs(t[0] - vi_f0) <= 0.5 else 1, abs(t[0] - vi_f0)))
        print(f"=== {lang.upper()} ===")
        print(f"  {len(scored)} take · mục tiêu F0 VI = {vi_f0:.1f} Hz")
        for ff, rr, _, _ in scored[:6]:
            print(f"     {rr.name:16s} F0 {ff:6.1f} Hz  (lệch VI {12*np.log2(ff/vi_f0):+.2f} nc)")

        chosen = None
        for f0, raw, x, sr in scored:
            semitones = 12.0 * np.log2(vi_f0 / f0) if f0 > 0 else 0.0
            if abs(semitones) < 0.05:
                print(f"\n  → chọn {raw.name} (F0 {f0:.1f} Hz) — đã trùng mục tiêu, không dịch.")
                chosen = (f0, raw, x, sr, 0.0, x)
                break
            try:
                print(f"\n  → thử {raw.name} (F0 {f0:.1f} Hz): TD-PSOLA {semitones:+.2f} nửa cung …")
                y = psola_pitch_shift(x, sr, semitones)
            except SystemExit as ex:
                print(f"     !! TD-PSOLA lỗi ({ex}) — thử take tiếp theo.")
                continue
            chosen = (f0, raw, x, sr, semitones, y)
            break
        if chosen is None:
            print(f"!! Không dùng được take nào cho {lang.upper()} — bỏ qua.")
            continue
        f0, raw, x, sr, semitones, y = chosen
        if y is not None:
            f0_new = f0_p2(y, sr) if len(y) else 0.0
            f0_new_wide = f0_wide(y, sr)
            print(f"     F0 sau nâng: PP2 {f0_new:.1f} Hz · dải rộng {f0_new_wide:.1f} Hz")
        else:
            f0_new_wide = f0

        # chuẩn hoá 24 kHz mono
        y24 = norm_24k_mono(y.astype(np.float32), sr)
        y24 = trim_silence(y24, 24000)
        out_dir = ROOT / "assets" / LANG_DIR[lang]
        out_dir.mkdir(parents=True, exist_ok=True)
        name = f"{VI_NAME}_{lang.upper()}"
        out_wav = out_dir / f"{name}.wav"
        loudnorm_18lufs(y24, 24000, out_wav, tag=f"n2f_{lang}")
        (out_dir / f"{name}.txt").write_text(TEXTS[lang], encoding="utf-8")

        yy, ss = sf.read(str(out_wav), dtype="float32")
        f0_fin = f0_wide(yy, ss)
        i_lufs, tp = lufs_tp(out_wav)
        hyp, cer = asr_cer(out_wav, TEXTS[lang], lang)
        d_nc = 12 * np.log2(f0_fin / vi_f0)
        print(f"  → {out_wav.relative_to(ROOT)}")
        print(f"     {len(yy)/ss:.2f}s · F0 {f0_fin:.1f} Hz (lệch VI {d_nc:+.2f} nc) · "
              f"I {i_lufs} LUFS · TP {tp} dBFS · CER {cer}%")
        print(f"     ASR: {str(hyp)[:150]}")

        ds = WORK / "kaggle_higgs" / f"dataset_voxcpm2_{lang}"
        ds.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_wav, ds / f"{name}.wav")
        shutil.copy2(out_dir / f"{name}.txt", ds / f"{name}.txt")

        report[lang] = {
            "role": "N2 (nữ trẻ)", "lang": lang, "name": name,
            "source_take": raw.name, "source_f0_hz": round(f0, 1),
            "psola_semitones": round(semitones, 2),
            "f0_hz": round(f0_fin, 1), "vi_ref_f0": round(vi_f0, 1),
            "delta_vs_vi_semitones": round(d_nc, 2), "delta_vs_target_semitones": round(12 * np.log2(f0_fin / TARGET_F0), 2),
            "seconds": round(len(yy) / ss, 2), "lufs": i_lufs, "tp_dbfs": tp,
            "cer_pct": cer, "asr": hyp, "file": str(out_wav.relative_to(ROOT)),
            "sweep": [{"file": rr.name, "f0_hz": round(ff, 1)} for ff, rr, _, _ in scored],
            "license": "Apache-2.0", "commercial_checked": True,
            "why": "Vai N2 Tập 30 (Hoàng Thị Yến — nữ trẻ theo kịch bản). N2 đứng liền kề "
                   "Chuyên gia C (4.04→4.05) ⇒ cần ≥4 nc với C (JA cần ≥288 Hz vì C_JA "
                   "đọc 228,6 Hz). Sinh từ CÙNG prompt W5_HIGH (VoxCPM2 Voice Design) + "
                   "quét seed; take cao nhất nâng TD-PSOLA về đúng F0 bản VI ⇒ G14b 0 nc.",
        }

    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nBáo cáo: {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
