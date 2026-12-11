#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — CHUẨN BỊ GIỌNG MẪU VoxCPM2 để đạt G9 ở EN và JA (sau khi người dùng chốt).

VAI N1 (nam trẻ) — EN (và JA nếu chọn đồng bộ):
  Bản VI đang dùng `M_BARITONE.wav` (VoxCPM2, prompt "A man in his late twenties,
  medium-pitched tenor-baritone …", seed 1010) — bản đọc 146,3 Hz ⇒ cách C_VI
  206,9 Hz = 5,99 nc ✅. Ở EN vai N1 đang dùng `W_MALE_YOUNG_EN.wav` (đọc 173,9 Hz)
  ⇒ cách C_EN 189,0 Hz chỉ 1,44 nc ⇒ TRƯỢT G9.
  ⇒ SINH `M_BARITONE_EN` / `M_BARITONE_JA` TỪ CÙNG prompt + CÙNG seed 1010
    (chỉ đổi mã ngôn ngữ trong prompt + đọc bằng văn bản của ngôn ngữ đó)
    ⇒ cùng một người ở VI/EN/JA (G14b), F0 mẫu ≈ 146–160 Hz ⇒ bản đọc ≈ 145–152 Hz.

VAI N2 (nữ trẻ) — JA:
  `W5_HIGH_JA.wav` (mẫu 296,3 Hz) đọc ra 282,4 Hz ⇒ cách C_JA 230,8 Hz chỉ 3,49 nc
  ⇒ TRƯỢT G9 (cần ≥ 288 Hz). Trong bộ sweep W5_HIGH của JA có take `ja_s606`
  (mẫu 315,8 Hz, CÙNG prompt, KHÔNG dịch cao độ) ⇒ bản đọc ≈ 301 Hz ⇒ ≈ 4,6 nc ✅
  và lệch VI (285,7 Hz) chỉ 0,9 nc (G14b).

KHÔNG dùng biến thể PSOLA/phase-vocoder trên clip tham chiếu — đã ghi nhận ở
g9_role_map.json: Higgs đọc sai nội dung (CER 8–12 %).

Cách chạy:
  /Users/duonganhhai/ai/.venv/bin/python .work/prepare_t30_voices.py --mode n1 --langs en ja
  /Users/duonganhhai/ai/.venv/bin/python .work/prepare_t30_voices.py --mode n2-ja

Xuất:
  assets/voice_ref_voxcpm2_en/M_BARITONE_EN.wav (+ .txt)   [và bản sao dataset_voxcpm2_en]
  assets/voice_ref_voxcpm2_ja/M_BARITONE_JA.wav (+ .txt)   [và bản sao dataset_voxcpm2_ja]
  assets/voice_ref_voxcpm2_ja/W5_HIGH_hi_JA.wav (+ .txt)   [và bản sao dataset_voxcpm2_ja]
  .work/t30_voice_prep_report.json
  (bảng gán vai riêng Tập 30 cập nhật N1/N2 — có sao lưu .work/_cu/)
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import shutil
import sys
import time

import numpy as np
import soundfile as sf

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from generate_unified_voice import (  # noqa: E402
    norm_24k_mono, trim_silence, loudnorm_18lufs, lufs_tp, asr_cer,
)

BACKUP = HERE / "_cu" / ("t30_giong_" + datetime.date.today().strftime("%Y%m%d"))
REPORT = HERE / "t30_voice_prep_report.json"

# ---- prompt gốc của M_BARITONE (giữ NGUYÊN, chỉ đổi mã ngôn ngữ) -------------
BARITONE_CONTROL = (
    "A man in his late twenties, medium-pitched tenor-baritone voice, clear and steady, "
    "conversational and natural, {lang} Standard, strictly neutral tone, steady everyday pace"
)
BARITONE_SEED = 1010           # seed của bản VI (m_baritone_take04_s1010 → 152,9 Hz)
LANG_TAG = {"en": "English", "ja": "Japanese", "vi": "Vietnamese"}

# Văn bản mẫu — dùng đúng các đoạn chuẩn của bộ giọng phụ (khớp .txt kèm theo clip)
TEXTS = {
    "en": ("The late-night bus runs pretty infrequently, so I usually have to walk quite a "
           "distance. The road is quiet at that hour, with only a few streetlights on, and I "
           "find myself wondering how far I will go. I usually listen to familiar songs to make "
           "the walk feel shorter. The night breeze rattles the iron fence, while occasional "
           "motorbikes speed past and disappear into the darkness."),
    "ja": ("最終バスの間隔はかなり長いため、いつも長い距離を歩くことになります。その時間帯の道は"
           "静まり返り、わずかな街灯だけが灯っています。普段は音楽を聴きながら夜道を歩くようにしています。"
           "夜風が鉄のフェンスをカタカタと揺らし、時折バイクが通り過ぎては闇の向こうへと消えていきます。"),
}

ASSETS_DIR = {"en": ROOT / "assets" / "voice_ref_voxcpm2_en",
              "ja": ROOT / "assets" / "voice_ref_voxcpm2_ja"}
DATASET_DIR = {"en": HERE / "kaggle_higgs" / "dataset_voxcpm2_en",
               "ja": HERE / "kaggle_higgs" / "dataset_voxcpm2_ja"}
ROLE_MAP = {"en": HERE / "g9_role_map_EN_t30.json",
            "ja": HERE / "g9_role_map_JA_t30.json"}
F0_LO, F0_HI = 146.0, 160.0          # dải F0 MẪU mong muốn cho vai N1 (nam trẻ liền kề C)


def f0_wide(x, sr, fmin=70.0, fmax=500.0):
    """F0 trung vị autocorrelation, dải rộng (bài học: trần 343 Hz đo sai giọng nữ cao)."""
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


def pack(raw_wav: pathlib.Path, out_name: str, lang: str, text: str, rep: dict):
    """Chuẩn hoá 24 kHz mono → trim im lặng → loudnorm −18 LUFS (TP ≤ −1,5) → ghi file."""
    x, sr = sf.read(str(raw_wav), dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    x = norm_24k_mono(x, sr)
    x = trim_silence(x, 24000)
    tmp_dir = HERE / "voxcpm_raw" / "_tmp_pack"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    tmp = tmp_dir / out_name
    loudnorm_18lufs(x, 24000, tmp, tag=out_name.replace(".wav", ""))
    x2, sr2 = sf.read(str(tmp), dtype="float32")
    out_wav = ASSETS_DIR[lang] / out_name
    sf.write(str(out_wav), x2, sr2, subtype="PCM_16")
    out_wav.with_suffix(".txt").write_text(text, encoding="utf-8")
    ds = DATASET_DIR[lang]
    ds.mkdir(parents=True, exist_ok=True)
    shutil.copy2(out_wav, ds / out_name)
    shutil.copy2(out_wav.with_suffix(".txt"), ds / out_name.replace(".wav", ".txt"))
    f0 = f0_wide(x2, sr2)
    lufs_i, tp = lufs_tp(out_wav)
    hyp, cer = asr_cer(str(out_wav), text, lang)
    rep.setdefault(lang, []).append({
        "name": out_name, "source": str(raw_wav), "f0_hz": round(f0, 1),
        "f0_in_range": bool(F0_LO <= f0 <= F0_HI),
        "lufs": round(lufs_i, 2) if lufs_i is not None else None,
        "tp_dbfs": round(tp, 2) if tp is not None else None,
        "cer_pct": round((cer or 0.0) * 100, 3), "asr": hyp,
        "file": str(out_wav.relative_to(ROOT)), "seconds": round(len(x2) / sr2, 2),
    })
    print(f"  → {out_name}: F0 {f0:.1f} Hz · {lufs_i} LUFS · TP {tp} dBFS · "
          f"CER {(cer or 0)*100:.2f}% · {len(x2)/sr2:.1f}s", flush=True)
    return f0


def gen_baritone(lang: str, rep: dict):
    """Sinh M_BARITONE_<LANG> bằng VoxCPM2 — CÙNG prompt + CÙNG seed 1010 của bản VI."""
    import torch
    from voxcpm import VoxCPM
    control = BARITONE_CONTROL.format(lang=LANG_TAG[lang])
    control_clean = re.sub(r"[()（）]", "", control).strip()
    final_text = f"({control_clean}){TEXTS[lang]}"
    raw_dir = HERE / "voxcpm_raw" / f"M_BARITONE_{lang.upper()}"
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_wav = raw_dir / f"m_baritone_s{BARITONE_SEED}.wav"

    if not raw_wav.exists():
        print(f"[{time.strftime('%H:%M:%S')}] Nạp VoxCPM2 (MPS)…", flush=True)
        model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                       local_files_only=True, load_denoiser=False)
        torch.manual_seed(BARITONE_SEED)
        if torch.backends.mps.is_available():
            torch.mps.manual_seed(BARITONE_SEED)
        t0 = time.time()
        audio = model.generate(text=final_text, cfg_value=2.0, inference_timesteps=10,
                               normalize=False)
        print(f"  sinh xong {len(audio)/48000:.1f}s trong {time.time()-t0:.0f}s", flush=True)
        sf.write(str(raw_wav), audio, 48000)
        raw_wav.with_suffix(".txt").write_text(TEXTS[lang], encoding="utf-8")
        del model
    else:
        print(f"  dùng lại raw {raw_wav.name}", flush=True)
    return pack(raw_wav, f"M_BARITONE_{lang.upper()}.wav", lang, TEXTS[lang], rep)


def n2_ja(rep: dict):
    """JA N2: take cao hơn trong CÙNG bộ W5_HIGH (ja_s606, 315,8 Hz) — không dịch cao độ."""
    raw = HERE / "voxcpm_raw" / "FEMALE_YOUNG" / "ja_s606.wav"
    if not raw.exists():
        raise SystemExit(f"Thiếu raw {raw} — chạy generate_female_young_voice.py trước.")
    text = raw.with_suffix(".txt").read_text(encoding="utf-8").strip()
    return pack(raw, "W5_HIGH_hi_JA.wav", "ja", text, rep)


def update_role_map(lang: str, role: str, clip: str):
    """Cập nhật bảng gán vai RIÊNG Tập 30 — có sao lưu (L5)."""
    p = ROLE_MAP[lang]
    BACKUP.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, BACKUP / (p.name + ".bak_" + datetime.datetime.now().strftime("%H%M%S")))
    d = json.loads(p.read_text(encoding="utf-8"))
    old = d.get(role)
    d[role] = clip
    note = ("Tập 30 — đổi giọng mẫu sau khi đo G9 trên bản đọc thật (08/12/2026): "
            f"{role} {old} → {clip}. Người dùng chốt trong lượt sản xuất 08/12/2026. "
            "Bản gốc: .work/_cu/" + BACKUP.name + "/")
    d["_t30_" + datetime.date.today().isoformat()] = note
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  bảng gán vai {p.name}: {role} {old} → {clip} (sao lưu: {BACKUP.relative_to(ROOT)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["n1", "n2-ja", "all"], default="all")
    ap.add_argument("--langs", nargs="+", default=["en", "ja"], choices=["en", "ja"])
    ap.add_argument("--no-map", action="store_true", help="không cập nhật bảng gán vai")
    a = ap.parse_args()

    rep = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else {}
    rep.setdefault("_note", "Chuẩn bị giọng mẫu Tập 30 để đạt G9 (EN/JA) — 08/12/2026")

    if a.mode in ("n1", "all"):
        print("=== VAI N1 (nam trẻ) — đồng bộ M_BARITONE 3 ngôn ngữ ===", flush=True)
        for lang in a.langs:
            f0 = gen_baritone(lang, rep)
            if not a.no_map:
                update_role_map(lang, "N1", f"M_BARITONE_{lang.upper()}.wav")
            if not (F0_LO <= f0 <= F0_HI):
                print(f"  !! F0 mẫu {f0:.1f} Hz NGOÀI dải [{F0_LO}, {F0_HI}] — cần người dùng xem", flush=True)

    if a.mode in ("n2-ja", "all"):
        print("=== VAI N2 (nữ trẻ) — JA: take cao hơn trong bộ W5_HIGH ===", flush=True)
        f0 = n2_ja(rep)
        if not a.no_map:
            update_role_map("ja", "N2", "W5_HIGH_hi_JA.wav")
        print(f"  F0 mẫu JA N2 mới: {f0:.1f} Hz (bản cũ 296,3 Hz → bản đọc 282,4 Hz, trượt G9)",
              flush=True)

    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nBáo cáo: {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
