# -*- coding: utf-8 -*-
"""Quet cac bien the katakana/Latin Whisper dung cho "Amber Eyes" trong report da cong bo."""
import json
import pathlib
import re
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

KANA = re.compile(r"[ァ-ヴー]{3,}")

for ep in (13, 14, 15, 16, 17, 18):
    p = TK / ("ep%d/out/out/report.json" % ep)
    if not p.exists():
        continue
    rep = json.loads(p.read_text(encoding="utf-8"))
    cnt = Counter()
    for r in rep:
        if r.get("lang") != "ja":
            continue
        ch = r.get("chosen") or {}
        asr = ch.get("asr", "") or ""
        if "amb" in asr.lower() or "ア" in asr:
            for m in KANA.findall(asr):
                cnt[m] += 1
    print(f"TK{ep} JA — bien the katakana trong ASR:")
    for k, v in cnt.most_common(20):
        mark = "" if k in ("アンベライズ",) else "  <-- CHUA CO trong KANA_VARIANTS"
        print(f"    {k!r}: {v}{mark}")
