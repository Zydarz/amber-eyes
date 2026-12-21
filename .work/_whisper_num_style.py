# -*- coding: utf-8 -*-
"""Whisper ghi năm/cuỡ số ra chữ hay số? — xem trong QC đã công bố TK15/TK16 (EN)."""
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
    for lg in ("en", "ja", "vi"):
        rows = d["langs"][lg]["rows"]
        print("--", lg.upper())
        shown = 0
        for r in rows:
            t = (r.get("text") or "")
            a = (r.get("asr") or "")
            if any(w in t.lower() for w in ("thousand", "nineteen", "twenty")) or "年" in t:
                print("   ref :", t[:95])
                print("   asr :", a[:95])
                print("   cer :", r.get("cer"))
                shown += 1
                if shown >= 3:
                    break
