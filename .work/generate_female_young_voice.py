#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh bộ giọng nữ TRẺ đồng nhất VI/EN/JA cho vai phụ N2 (Tập 30).

Bối cảnh (Tập 30 — G14 + G9):
  N2 = Hoàng Thị Yến. Kịch bản (cả VI/EN/JA) ghi rõ "nữ trẻ".
  Trong Tập 30, N2 (element 4.04) đứng LIỀN KỀ Chuyên gia C (element 4.05)
  ⇒ bắt buộc cách C ≥ 4 nửa cung (G9). F0 đo trên bản đọc:
      C_VI ≈ 207 Hz · C_EN ≈ 186 Hz · C_JA ≈ 228,6 Hz
  ⇒ N2 phải ≤ 164 Hz (VI) / ≤ 148 Hz (EN) / ≤ 183 Hz (JA), HOẶC
     ≥ 261 Hz (VI) / ≥ 234 Hz (EN) / ≥ 288 Hz (JA).
  Không có clip nữ trẻ nào sẵn trong kho đạt được 3 mốc này:
      W5_HIGH (VI) 289 Hz đạt VI nhưng KHÔNG có bản EN/JA;
      N2_EN đọc 229,7 Hz → 3,63 nc (trượt);  N2_JA đọc 274,3 Hz → 3,34 nc (trượt).

CÁCH LÀM (đúng G14b — "cùng nhân vật phải là cùng một người"):
  1. Giữ NGUYÊN prompt Voice Design của W5_HIGH (mô tả chất giọng), chỉ đổi mã
     ngôn ngữ trong prompt ("Vietnamese Standard" → "English Standard" /
     "Japanese Standard") + đọc bằng văn bản của ngôn ngữ đó.
  2. Quét NHIỀU SEED mỗi ngôn ngữ (VoxCPM2 không tất định giữa các lần chạy).
  3. Chọn take có F0 gần mục tiêu ~300 Hz (VI), rồi EN/JA chọn take có F0 gần
     bản VI nhất trong ±1,5 nửa cung (đồng nhất danh tính) — ưu tiên take ≥ 290 Hz
     để giữ biên an toàn G9 ở JA (cần ≥ 288 Hz).
  4. Chuẩn hoá 24 kHz mono, −18 LUFS, TP ≤ −1,5 dBFS; đo CER bằng Whisper.

Xuất:
  assets/voice_ref_voxcpm2/W_YOUNG_F.wav          (+ .txt)
  assets/voice_ref_voxcpm2_en/W_YOUNG_F_EN.wav    (+ .txt)
  assets/voice_ref_voxcpm2_ja/W_YOUNG_F_JA.wav    (+ .txt)
  .work/kaggle_higgs/dataset_voxcpm2_{en,ja}/…    (bản sao cho pipeline EN/JA)
  .work/female_young_voice_report.json

Chạy:
  /Users/duonganhhai/ai/.venv/bin/python .work/generate_female_young_voice.py
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

import numpy as np
import soundfile as sf
import torch

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))
from generate_unified_voice import (  # noqa: E402
    norm_24k_mono, trim_silence, measure_f0, loudnorm_18lufs, lufs_tp, asr_cer,
)

RAW_DIR = WORK / "voxcpm_raw" / "FEMALE_YOUNG"
REPORT = WORK / "female_young_voice_report.json"

LANG_TAG = {"en": "English", "ja": "Japanese", "vi": "Vietnamese"}
LANG_DIR = {"vi": "voice_ref_voxcpm2", "en": "voice_ref_voxcpm2_en", "ja": "voice_ref_voxcpm2_ja"}
BASE_NAME = "W_YOUNG_F"

# Prompt gốc của W5_HIGH (assets/voice_ref_voxcpm2_g9/refs.json) — giữ nguyên mô tả
# chất giọng, chỉ đổi mã ngôn ngữ.
PROMPT = ("A young woman in her early twenties, soprano and very high-pitched with a bright "
          "bell-like youthful timbre, conversational and slightly breathy, {lang} Standard, "
          "neutral and relaxed tone, natural everyday pace")

# Văn bản mẫu: cùng nội dung, cùng nhịp câu ở cả 3 ngôn ngữ (VX3: 6 thanh, có số âm tiết).
TEXTS = {
    "vi": ("Những năm tháng ở căn cứ Trenton, chúng tôi quen với những con đường ngay ngắn và "
           "những hành lang lặng lẽ. Mỗi sáng, mọi người đều dừng lại trước tấm biển đồng trên "
           "cổng chính, và chẳng ai nhắc đến những gì đã xảy ra sau đó. Tôi vẫn nhớ rõ vẻ mặt "
           "của người lính trực đêm đêm cuối cùng."),
    "en": ("Those years at Trenton base, we grew familiar with the straight roads and the silent "
           "corridors. Every morning everyone paused at the brass plaque above the main gate, and "
           "nobody ever mentioned what had happened afterwards. I still remember the face of the "
           "night watchman on that final night."),
    "ja": ("トレントン基地で過ごした年月、私たちはまっすぐな道筋と静かな廊下には慣れていました。"
           "毎朝、全員が正面玄関の真鍮の銘板の前で立ち止まり、そのあとに何が起きたかについて、"
           "誰も口を利しませんでした。私は最後の夜の夜勤兵の顔を、いまでも鮮明に覚えています。"),
}

SEEDS = [101, 202, 303, 404, 505, 606, 707, 808]
TARGET_F0 = 300.0        # Hz — giữ biên an toàn G9 ở JA (cần ≥ 288 Hz)
TOL_NC = 1.5             # dải ±1,5 nửa cung quanh F0 bản VI (G14b)
MIN_F0 = 290.0           # ngưỡng dưới để JA còn ≥ 4 nc với C_JA

# Bản VI ĐÃ CÓ SẴN & đã qua V1–V8: assets/voice_ref_voxcpm2_g9/W5_HIGH.wav
# (VoxCPM2 Voice Design, CÙNG prompt với bộ này, F0 289,2 Hz AC / 292,7 Hz YIN).
# Không sinh lại bản VI ⇒ tiết kiệm ~76 phút; bản EN/JA sinh từ CÙNG prompt +
# văn bản tương đương ⇒ vẫn là "cùng một người" (G14b).
VI_CLIP = ROOT / "assets" / "voice_ref_voxcpm2_g9" / "W5_HIGH.wav"
VI_NAME = "W5_HIGH"


def nc(f1: float, f2: float) -> float:
    return abs(12.0 * np.log2(f2 / f1))


def package(lang: str, name: str, wav_path: pathlib.Path, text: str) -> dict:
    """Chuẩn hoá 24 kHz mono −18 LUFS + đo lại F0/LUFS/TP/CER."""
    y, sr = sf.read(str(wav_path), dtype="float32")
    out_dir = ROOT / "assets" / LANG_DIR[lang]
    out_dir.mkdir(parents=True, exist_ok=True)
    out_wav = out_dir / f"{name}.wav"
    loudnorm_18lufs(y, sr, out_wav, tag=f"femyoung_{lang}")
    (out_dir / f"{name}.txt").write_text(text, encoding="utf-8")

    yy, ss = sf.read(str(out_wav), dtype="float32")
    f0 = measure_f0(yy, ss)
    peak = float(np.abs(yy).max())
    i_lufs, tp = lufs_tp(out_wav)
    hyp, cer = asr_cer(out_wav, text, lang)
    return {"file": str(out_wav.relative_to(ROOT)), "f0_hz": round(f0, 1),
            "seconds": round(len(yy) / ss, 2), "lufs": i_lufs, "tp_dbfs": tp,
            "peak": round(peak, 3), "cer_pct": cer, "asr": hyp}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="+", default=["en", "ja"], choices=["vi", "en", "ja"])
    ap.add_argument("--seeds", default=None, help="ghi đè danh sách seed, ví dụ 1,2,3")
    ap.add_argument("--n-seeds", type=int, default=4, help="số seed quét cho mỗi ngôn ngữ")
    args = ap.parse_args()
    seeds = [int(s) for s in args.seeds.split(",")] if args.seeds else SEEDS[:args.n_seeds]

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    from voxcpm import VoxCPM

    print(f"[{time.strftime('%H:%M:%S')}] Nạp VoxCPM2 (MPS, local_files_only=True)…", flush=True)
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                   local_files_only=True, load_denoiser=False)

    report = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else {}
    takes_by_lang: dict[str, list] = {}

    for lang in args.langs:
        prompt = PROMPT.format(lang=LANG_TAG[lang])
        text = TEXTS[lang]
        print(f"\n=== {lang.upper()} · quét seed {seeds} (mục tiêu F0 ≈ {TARGET_F0:.0f} Hz) ===",
              flush=True)
        print(f"  prompt: {prompt}", flush=True)
        takes = []
        for seed in seeds:
            torch.manual_seed(seed)
            if torch.backends.mps.is_available():
                torch.mps.manual_seed(seed)
            t0 = time.time()
            final_text = f"({re.sub(r'[()（）]', '', prompt).strip()}){text}"
            audio = model.generate(text=final_text, cfg_value=2.0, inference_timesteps=10,
                                   normalize=False)
            x24 = norm_24k_mono(np.asarray(audio, np.float32), 48000)
            x24 = trim_silence(x24, 24000)
            f0 = measure_f0(x24, 24000)
            dur = len(x24) / 24000
            raw = RAW_DIR / f"{lang}_s{seed}.wav"
            sf.write(str(raw), x24, 24000, subtype="PCM_16")
            (RAW_DIR / f"{lang}_s{seed}.txt").write_text(text, encoding="utf-8")
            print(f"  seed {seed}: {dur:.2f}s · F0 {f0:6.1f} Hz · {time.time()-t0:.0f}s", flush=True)
            takes.append({"seed": seed, "raw": raw, "f0": f0, "dur": dur})
        takes_by_lang[lang] = takes

    # ---- chọn take ----
    def pick(lang: str, target: float, require_min: float | None):
        ts = takes_by_lang.get(lang) or []
        if not ts:
            return None
        pool = ts
        if require_min is not None:
            ok = [t for t in ts if t["f0"] >= require_min]
            if ok:
                pool = ok
            else:
                print(f"  !! {lang.upper()}: không có take ≥ {require_min:.0f} Hz — "
                      f"chọn take CAO NHẤT (F0 max {max(t['f0'] for t in ts):.1f} Hz) "
                      f"⇒ có thể vi phạm G9 ở JA, cần đo lại trên bản đọc.", flush=True)
                return max(ts, key=lambda t: t["f0"])
        return min(pool, key=lambda t: abs(t["f0"] - target))

    # Bản VI: dùng clip có sẵn W5_HIGH (đã qua V1–V8) — chỉ đo lại F0 chuẩn hoá.
    y_vi, sr_vi = sf.read(str(VI_CLIP), dtype="float32")
    vi_f0 = measure_f0(y_vi, sr_vi)
    vi_take = {"seed": None, "raw": VI_CLIP, "f0": vi_f0, "dur": len(y_vi) / sr_vi}
    print(f"\n→ VI: dùng clip có sẵn {VI_CLIP.name} · F0 {vi_f0:.1f} Hz", flush=True)

    chosen = {"vi": vi_take}
    for lang in ("en", "ja"):
        t = pick(lang, vi_f0, MIN_F0)
        chosen[lang] = t
        if t:
            print(f"→ {lang.upper()}: seed {t['seed']} · F0 {t['f0']:.1f} Hz "
                  f"(lệch VI {12*np.log2(t['f0']/vi_f0):+.2f} nc)", flush=True)

    # ---- đóng gói + đo ----
    for lang, t in chosen.items():
        if not t:
            print(f"!! Không có take cho {lang} — bỏ qua.", flush=True)
            continue
        if lang == "vi":
            # VX9 — CẤM ghi đè clip đã duyệt: dùng nguyên W5_HIGH.wav, chỉ đo lại.
            y, sr = sf.read(str(VI_CLIP), dtype="float32")
            i_lufs, tp = lufs_tp(VI_CLIP)
            hyp, cer = asr_cer(VI_CLIP, TEXTS["vi"], "vi")
            meta = {"file": str(VI_CLIP.relative_to(ROOT)), "f0_hz": round(measure_f0(y, sr), 1),
                    "seconds": round(len(y) / sr, 2), "lufs": i_lufs, "tp_dbfs": tp,
                    "peak": round(float(np.abs(y).max()), 3), "cer_pct": cer, "asr": hyp}
        else:
            name = f"{VI_NAME}_{lang.upper()}"
            meta = package(lang, name, t["raw"], TEXTS[lang])
        report[f"{lang}"] = {
            "role": "N2 (nữ trẻ)", "lang": lang, "seed": t["seed"], "prompt": PROMPT.format(lang=LANG_TAG[lang]),
            "base_name": name, "f0_hz": meta["f0_hz"], "seconds": meta["seconds"],
            "lufs": meta["lufs"], "tp_dbfs": meta["tp_dbfs"], "cer_pct": meta["cer_pct"],
            "asr": meta["asr"], "file": meta["file"],
            "vi_ref_f0": round(vi_f0, 1),
            "delta_vs_vi_semitones": round(12 * np.log2(meta["f0_hz"] / vi_f0), 2),
            "sweep": [{"seed": x["seed"], "f0_hz": round(x["f0"], 1)} for x in takes_by_lang[lang]],
            "license": "Apache-2.0", "commercial_checked": True,
            "why": "Vai N2 Tập 30 (Hoàng Thị Yến — nữ trẻ theo kịch bản). N2 đứng liền kề "
                   "Chuyên gia C (4.04→4.05) ⇒ cần ≥4 nc với C (JA cần ≥288 Hz). "
                   "Sinh từ CÙNG prompt W5_HIGH, quét seed theo F0 (G14b).",
        }
        print(f"  [{lang.upper()}] {meta['file']} · {meta['seconds']}s · F0 {meta['f0_hz']} Hz · "
              f"I {meta['lufs']} LUFS · TP {meta['tp_dbfs']} dBFS · CER {meta['cer_pct']}%", flush=True)
        # chép sang dataset của pipeline EN/JA
        if lang != "vi":
            ds = WORK / "kaggle_higgs" / f"dataset_voxcpm2_{lang}"
            ds.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / meta["file"], ds / f"{name}.wav")
            shutil.copy2((ROOT / meta["file"]).with_suffix(".txt"), ds / f"{name}.txt")
            print(f"     → chép dataset_voxcpm2_{lang}/{name}.wav", flush=True)

    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nBáo cáo: {REPORT.relative_to(ROOT)}")
    print("\n===== TÓM TẮT =====")
    for lang in ("vi", "en", "ja"):
        r = report.get(lang)
        if r:
            print(f"  {lang.upper():3s} F0 {r['f0_hz']:6.1f} Hz (lệch VI {r['delta_vs_vi_semitones']:+.2f} nc) "
                  f"CER {r.get('cer_pct')}% · {r['seconds']}s · {r['file']}")


if __name__ == "__main__":
    main()
