#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — QUÉT SEED cho vai N1 (cư dân chung cư G4, NAM TRẺ).

BỐI CẢNH (đo thật 26/11/2026):
  Tập 30 khác Tập 26–29: CẢ N1 (1.04→1.05, 5.04→5.05) lẫn N2 (4.04→4.05) đều đứng
  LIỀN KỀ Chuyên gia C ⇒ G9 (≥ 4,0 nc) + dải an toàn của giọng NAM vai phụ liền kề C
  (check_vai_phu_gioi.py: MALE_BAND_NEXT_C = 143,0–153,8 Hz trên BẢN ĐỌC).
  Clip cũ W_MALE_YOUNG (F0 mẫu 179,9 Hz) đọc ra 170,2 Hz ⇒ chỉ cách C (205,1 Hz)
  3,23 nc ⇒ TRƯỢT G9. Cần mẫu mới đọc được vào khoảng 145–152 Hz.

PHƯƠNG PHÁP (đúng bài học bộ "unified" 26/11/2026):
  GIỮ NGUYÊN prompt Voice Design của W_MALE_YOUNG ("A young man in his early to mid
  twenties, medium-pitched and clear with a light youthful timbre…") + văn bản gốc,
  chỉ đổi mã ngôn ngữ. Seed quyết định F0 ⇒ quét seed, chọn take có F0 gần đích.
  ƯU TIÊN 1 take/seed dùng chung cho cả 3 ngôn ngữ (cùng seed = cùng một người,
  G14b) — chỉ dùng bộ 3 lệch nhau khi không seed nào khớp cả 3.

  Mục tiêu F0 MẪU (clip tham chiếu): 146–160 Hz ⇒ bản đọc ≈ 139–155 Hz
  (Higgs đọc thấp hơn mẫu ~3–5 %).

Chạy:
  /Users/duonganhhai/ai/.venv/bin/python .work/sweep_n1_t30.py --seeds 42,101,777,999,2024,8080,1234,1357
Xuất: .work/voxcpm_raw/N1_T30/<lang>_s<seed>.wav  +  .work/n1_t30_sweep.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import time

import numpy as np
import soundfile as sf
import torch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from generate_unified_voice import (  # noqa: E402
    CANON, LANG_TAG, norm_24k_mono, trim_silence, measure_f0,
)

RAW_DIR = HERE / "voxcpm_raw" / "N1_T30"
REPORT = HERE / "n1_t30_sweep.json"

# Ngưỡng F0 MẪU (clip tham chiếu) — bản đọc = mẫu × ~0,95–0,97
TARGET_LO, TARGET_HI = 146.0, 160.0
TARGET_MID = 153.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="42,101,777,999,2024,8080,1234,1357,2468,5555")
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"], choices=["vi", "en", "ja"])
    ap.add_argument("--reuse", action="store_true", help="dùng lại take raw đã có (không sinh lại)")
    args = ap.parse_args()

    seeds = [int(s) for s in args.seeds.split(",") if s.strip()]
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    cfg = CANON["N2"]          # vai N2 trong script unified = giọng NAM TRẺ W_MALE_YOUNG
    prompt_tpl = cfg["prompt"]
    texts = cfg["texts"]

    rep = {}
    if REPORT.exists():
        rep = json.loads(REPORT.read_text(encoding="utf-8"))

    from voxcpm import VoxCPM

    print(f"[{time.strftime('%H:%M:%S')}] Nạp VoxCPM2 (MPS, local_files_only=True)…", flush=True)
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                   local_files_only=True, load_denoiser=False)
    print(f"[{time.strftime('%H:%M:%S')}] Xong nạp mô hình.", flush=True)

    for lang in args.langs:
        prompt = prompt_tpl.format(lang=LANG_TAG[lang])
        text = texts[lang]
        for seed in seeds:
            raw = RAW_DIR / f"{lang}_s{seed}.wav"
            if raw.exists() and args.reuse:
                print(f"  {lang} seed {seed}: đã có raw — bỏ qua", flush=True)
                continue
            torch.manual_seed(seed)
            if torch.backends.mps.is_available():
                torch.mps.manual_seed(seed)
            t0 = time.time()
            final_text = f"({re.sub(r'[()（）]', '', prompt).strip()}){text}"
            audio = model.generate(text=final_text, cfg_value=2.0, inference_timesteps=10,
                                   normalize=False)
            x24 = norm_24k_mono(np.asarray(audio, np.float32), 48000)
            x24 = trim_silence(x24, 24000)
            dur = len(x24) / 24000
            f0 = measure_f0(x24, 24000)
            sf.write(str(raw), x24, 24000, subtype="PCM_16")
            (RAW_DIR / f"{lang}_s{seed}.txt").write_text(text, encoding="utf-8")
            hit = "  <== TRONG DẢI" if TARGET_LO <= f0 <= TARGET_HI else ""
            print(f"  {lang} seed {seed:>6}: {dur:5.2f}s · F0 {f0:6.1f} Hz "
                  f"(lệch {f0 - TARGET_MID:+.1f} so với {TARGET_MID}) · {time.time()-t0:.0f}s{hit}",
                  flush=True)
            rep.setdefault(lang, {})[str(seed)] = {"f0": round(f0, 1), "dur": round(dur, 2),
                                                    "raw": str(raw.relative_to(ROOT))}
            REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------------------------------------------------------------- chọn
    print("\n===== CHỌN TAKE =====", flush=True)
    choice = {}
    # 1) ưu tiên seed dùng chung cho cả 3 ngôn ngữ
    common = set.intersection(*[set(rep.get(l, {}).keys()) for l in args.langs]) if rep else set()
    best_common = None
    for s in sorted(common, key=lambda x: int(x)):
        f = [rep[l][s]["f0"] for l in args.langs]
        if all(TARGET_LO <= v <= TARGET_HI for v in f):
            spread = max(f) - min(f)
            score = abs(sum(f) / len(f) - TARGET_MID) + spread * 0.5
            if best_common is None or score < best_common[0]:
                best_common = (score, s, f)
    if best_common:
        _, s, f = best_common
        print(f"  ► DÙNG CHUNG seed {s} cho cả 3 ngôn ngữ: "
              + " · ".join(f"{l} {rep[l][s]['f0']:.1f} Hz" for l in args.langs)
              + f"  (lệch max {max(f)-min(f):.1f} Hz)", flush=True)
        for l in args.langs:
            choice[l] = int(s)

    # 2) nếu không có seed chung: chọn take tốt nhất RIÊNG từng ngôn ngữ
    for l in args.langs:
        if l in choice:
            continue
        cands = [(v["f0"], int(s)) for s, v in rep.get(l, {}).items() if v["f0"] > 0]
        if not cands:
            continue
        inr = [c for c in cands if TARGET_LO <= c[0] <= TARGET_HI]
        pick = min(inr or cands, key=lambda c: abs(c[0] - TARGET_MID))
        choice[l] = pick[1]
        print(f"  ► {l.upper()}: seed {pick[1]} (F0 {pick[0]:.1f} Hz"
              f"{'' if inr else ' — NGOÀI DẢI, cần quét thêm'})", flush=True)

    rep["_choice"] = choice
    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nGhi: {REPORT.relative_to(ROOT)}")
    print("Tiếp: /Users/duonganhhai/ai/.venv/bin/python .work/pack_n1_t30.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
