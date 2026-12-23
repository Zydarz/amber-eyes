# -*- coding: utf-8 -*-
"""Tóm tắt G9/G14 đo được ở TK15/TK16 (để dự đoán rủi ro cho TK17/TK18)."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
TIK = pathlib.Path(__file__).resolve().parents[1] / "02_SAN_XUAT" / "TIKTOK"

for ep in ["15", "16"]:
    p = TIK / ("BaoCao_QC_TK%s_3NN.json" % ep)
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    print("=" * 70)
    print("TK", ep)
    for lg in ["vi", "en", "ja"]:
        L = d["langs"][lg]
        print(" ", lg.upper(), "F0", L["f0_median"])
        for g in L["g9"]:
            print("    G9  %-8s %5.2f nc  %s" % (g["pair"], g["nc"], "OK" if g["pass"] else "TRUOT"))
        bad = [g for g in L["g14"] if not g["pass"]]
        print("    G14 truot:", bad if bad else "khong co")
