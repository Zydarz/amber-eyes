#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn cast giọng cho N1/N2 của Tập 36 theo ràng buộc G9 (mọi cặp vai liền kề >= 4 nửa cung).

Chuỗi vai Tập 36 (đo từ script_tap36.json):
    H D N1 C | H D C | H D C | H N2 C D | H C H
=> N1 liền kề D và C ; N2 liền kề H và C.

Quy tắc chọn:
  - H/D/C GIỮ NGUYÊN (giọng series, không đổi).
  - Loại clip biến thể phase-vocoder/PSOLA (G9 cảnh báo trong g9_role_map.json).
  - Loại clip "cùng họ" với vai khác (H_*, D_*, C_*) để không nhầm vai.
  - N1/N2 phải khác nhau >= 4 nc (cặp cùng giới theo G9 gốc).
  - N1/N2 không được trùng clip với H/D/C.

    /Users/duonganhhai/ai/.venv/bin/python .work/_pick_cast_t36.py
"""
import json
import pathlib
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
ASSETS = ROOT / "assets"

F0 = json.loads((HERE / "_f0_refs_scan_t36.json").read_text(encoding="utf-8"))

# Vai cố định của series (giữ nguyên — không đổi giọng nhân vật chính)
FIXED = {
    "vi": {"H": "H", "D": "D_NEW_subbass-husky_t02", "C": "C_NEW_alto-brisk_t03"},
    "en": {"H": "H_EN", "D": "D_EN", "C": "C_EN"},
    "ja": {"H": "H_JA", "D": "D_JA", "C": "C_JA"},
}
# Thư mục chứa clip ứng viên cho từng ngôn ngữ
POOL = {
    "vi": ["voice_ref_voxcpm2", "voice_ref_voxcpm2_dc", "voice_ref_voxcpm2_dc2",
           "voice_ref_voxcpm2_dc3", "voice_ref_voxcpm2_g9", "voice_ref_voxcpm2_extra"],
    "en": ["voice_ref_voxcpm2_en", "voice_ref_voxcpm2_en2"],
    "ja": ["voice_ref_voxcpm2_ja", "voice_ref_voxcpm2_ja2", "voice_ref_voxcpm2_ja3"],
}
BANNED_EXACT = {"W6_LOW_S20", "W6_LOW_S25", "W6_LOW_S30", "W6_LOW_S35", "W6_LOW_S40",
                "W6_LOW_PS15", "W6_LOW_PS20", "W6_LOW_PS25", "W6_LOW_PS30", "W6_LOW_TRIM"}
# Clip "cùng họ" với H/D/C -> loại (tránh người nghe nhầm vai)
FAMILY_PREFIX = ("H_", "D_", "C_")

THRESH = 4.0
NC = lambda a, b: abs(12.0 * np.log2(b / a))

SEQ = [("H", 1.02), ("D", 1.06), ("N1", 1.07), ("C", 1.08), ("H", 2.02), ("D", 2.04),
       ("C", 2.06), ("H", 2.07), ("D", 3.04), ("C", 3.05), ("H", 4.02), ("N2", 4.04),
       ("C", 4.05), ("D", 4.06), ("H", 5.02), ("C", 5.03), ("H", 5.04)]


def candidates(lang):
    """{stem: f0} ứng viên N1/N2 trong ngôn ngữ này."""
    used = set(FIXED[lang].values())
    out = {}
    for sub in POOL[lang]:
        d = ASSETS / sub
        if not d.exists():
            continue
        for w in sorted(d.glob("*.wav")):
            stem = w.stem
            if stem in BANNED_EXACT or stem in used:
                continue
            if stem.startswith(FAMILY_PREFIX):
                continue
            f0 = F0[lang.upper()].get(stem, 0.0)
            if f0 <= 0:
                continue
            out[stem] = (f0, str(w))
    return out


def evaluate(lang, n1, n2):
    """Trả về (đạt?, biên nhỏ nhất, danh sách cặp)."""
    cand = candidates(lang)
    f = dict(FIXED[lang])
    f["N1"], f["N2"] = n1, n2
    vals = {r: F0[lang.upper()][FIXED[lang][r]] for r in ("H", "D", "C")}
    vals["N1"] = cand[n1][0]
    vals["N2"] = cand[n2][0]
    pairs, worst = [], 99.0
    for (r1, e1), (r2, e2) in zip(SEQ, SEQ[1:]):
        nc = NC(vals[r1], vals[r2])
        pairs.append((r1, r2, e1, e2, nc))
        worst = min(worst, nc)
    # N1 vs N2 (không liền kề, nhưng G9 gốc yêu cầu cặp cùng giới >= 4 nc)
    nc12 = NC(vals["N1"], vals["N2"])
    ok = worst >= THRESH and nc12 >= THRESH
    return ok, min(worst, nc12), pairs, nc12, vals


for lang in ("vi", "en", "ja"):
    cand = candidates(lang)
    print(f"\n{'='*78}\n{lang.upper()} — ứng viên N1/N2 ({len(cand)} clip) · "
          f"H={F0[lang.upper()][FIXED[lang]['H']]:.1f} D={F0[lang.upper()][FIXED[lang]['D']]:.1f} "
          f"C={F0[lang.upper()][FIXED[lang]['C']]:.1f}")
    # điều kiện riêng cho từng vai
    ok_n1, ok_n2 = [], []
    for stem, (f0, path) in cand.items():
        d, c = F0[lang.upper()][FIXED[lang]["D"]], F0[lang.upper()][FIXED[lang]["C"]]
        h = F0[lang.upper()][FIXED[lang]["H"]]
        if NC(d, f0) >= THRESH and NC(c, f0) >= THRESH:
            ok_n1.append(stem)
        if NC(h, f0) >= THRESH and NC(c, f0) >= THRESH:
            ok_n2.append(stem)
    print(f"  N1 hợp lệ (>=4 nc từ D và C): {ok_n1}")
    print(f"  N2 hợp lệ (>=4 nc từ H và C): {ok_n2}")

    best = []
    for a in ok_n1:
        for b in ok_n2:
            if a == b:
                continue
            ok, margin, pairs, nc12, vals = evaluate(lang, a, b)
            best.append((margin, ok, a, b, nc12, pairs))
    best.sort(reverse=True, key=lambda x: (x[0],))
    print("  --- 10 phương án biên G9 lớn nhất ---")
    for margin, ok, a, b, nc12, pairs in best[:10]:
        flag = "ĐẠT" if ok else "TRƯỢT"
        detail = " ".join(f"{r1}->{r2}:{nc:.1f}" for r1, r2, e1, e2, nc in pairs
                          if r1 in ("N1", "N2") or r2 in ("N1", "N2"))
        print(f"    {flag} biên {margin:5.2f} | N1={a} ({F0[lang.upper()][a]:.1f}) "
              f"N2={b} ({F0[lang.upper()][b]:.1f}) | N1-N2 {nc12:.2f} | {detail}")
