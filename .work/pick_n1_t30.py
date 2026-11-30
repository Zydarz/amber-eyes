#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — CHỌN take giọng N1 từ kết quả quét seed.

Tiêu chí (suy ra từ số đo thật):
  · Bản ĐỌC của Higgs thấp hơn clip mẫu ~4–5 % (đo thật: mẫu 179,9 Hz → đọc 172,0 Hz).
  · check_vai_phu_gioi.py: giọng NAM vai phụ đứng liền kề Chuyên gia C phải nằm
    trong dải 143,0–153,8 Hz TRÊN BẢN ĐỌC ⇒ F0 mẫu cần ≈ 146–158 Hz (k = 0,95–1,02).
  · ƯU TIÊN 1 seed dùng chung cho cả VI/EN/JA (cùng seed = cùng một người, G14b)
    khi cả 3 ngôn ngữ đều rơi trong [142–162] Hz và lệch nhau ≤ 8 Hz.

Ghi kết quả vào .work/n1_t30_sweep.json (khoá "_choice") cho .work/pack_n1_t30.py đọc.
"""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SWEEP = HERE / "n1_t30_sweep.json"

BEST_LO, BEST_HI = 146.0, 158.0     # dải F0 MẪU mong muốn
COMMON_LO, COMMON_HI = 142.0, 162.0  # dải chấp nhận cho seed dùng chung
COMMON_SPREAD = 8.0                  # Hz — lệch tối đa giữa 3 ngôn ngữ
TARGET = 150.0


def main() -> int:
    if not SWEEP.exists():
        print("Chưa có .work/n1_t30_sweep.json")
        return 1
    rep = json.loads(SWEEP.read_text(encoding="utf-8"))
    langs = [l for l in ("vi", "en", "ja") if rep.get(l)]

    # ---- 1) seed dùng chung cả 3 ngôn ngữ
    choice = None
    if len(langs) == 3:
        common = set(rep["vi"]) & set(rep["en"]) & set(rep["ja"])
        best = None
        for s in sorted(common, key=int):
            f = [rep[l][s]["f0"] for l in langs]
            if not all(COMMON_LO <= v <= COMMON_HI for v in f):
                continue
            spread = max(f) - min(f)
            if spread > COMMON_SPREAD:
                continue
            score = abs(sum(f) / 3 - TARGET) + spread * 0.5
            if best is None or score < best[0]:
                best = (score, s, f)
        if best:
            _, s, f = best
            choice = {l: int(s) for l in langs}
            print(f"► DÙNG CHUNG seed {s}: " + " · ".join(f"{l.upper()} {rep[l][s]['f0']:.1f} Hz" for l in langs)
                  + f"  (lệch max {max(f)-min(f):.1f} Hz)")

    # ---- 2) nếu không có: chọn RIÊNG từng ngôn ngữ, ưu tiên gần TARGET
    if choice is None:
        choice = {}
        for l in langs:
            cands = [(v["f0"], int(s)) for s, v in rep[l].items() if v.get("f0", 0) > 0]
            if not cands:
                continue
            inr = [c for c in cands if BEST_LO <= c[0] <= BEST_HI]
            pick = min(inr or cands, key=lambda c: abs(c[0] - TARGET))
            choice[l] = pick[1]
            print(f"► {l.upper()}: seed {pick[1]} (F0 mẫu {pick[0]:.1f} Hz"
                  f"{'' if inr else ' — NGOÀI dải ' + str(BEST_LO) + '–' + str(BEST_HI) + ', cần quét thêm'})")

    print("\nDự kiến bản đọc (mẫu × 0,95–1,02) và khoảng cách tới C (206,9 Hz) / D (87,0 Hz):")
    import math
    for l in langs:
        f0 = rep[l][str(choice[l])]["f0"]
        lo_r, hi_r = f0 * 0.95, f0 * 1.02
        print(f"  {l.upper()}: mẫu {f0:6.1f} Hz ⇒ đọc {lo_r:6.1f}–{hi_r:6.1f} Hz · "
              f"cách C {12*math.log2(206.9/hi_r):4.1f}–{12*math.log2(206.9/lo_r):4.1f} nc · "
              f"cách D {12*math.log2(lo_r/87.0):4.1f}–{12*math.log2(hi_r/87.0):4.1f} nc")

    rep["_choice"] = choice
    SWEEP.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nGhi _choice = {choice} vào {SWEEP.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
