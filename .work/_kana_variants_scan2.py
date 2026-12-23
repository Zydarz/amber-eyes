# -*- coding: utf-8 -*-
"""Quet moi bien the Whisper viet cho "Amber Eyes" (ke ca kana nho) trong report da cong bo."""
import json
import pathlib
import re
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# kana (ke ca kana nho) + dakuten
KANA = re.compile(r"[ァ-ヿ]{3,}")

for ep in (13, 14, 15, 16, 17, 18):
    p = TK / ("ep%d/out/out/report.json" % ep)
    if not p.exists():
        continue
    rep = json.loads(p.read_text(encoding="utf-8"))
    cnt = Counter()
    for r in rep:
        if r.get("lang") != "ja":
            continue
        asr = (r.get("chosen") or {}).get("asr", "") or ""
        for m in KANA.findall(asr):
            # chi lay token co the la "Amber Eyes"
            if re.search(r"[ァ-ヿ]?(ン|ム|ベ|ボ|パ|バ|マ|ル|ラ)?[ァ-ヿ]?ベ|ライ|ラア|レアイ|あいず|アィズ|アイズ|ライズ|バーズ|ベラーズ", m):
                if re.search(r"ア|ベ|バ|パ|ヤ|マ|ル|ラ" + "|" + "イ|レ|ラ" + "|" + "ズ|ス|ハ|ラ|ザ", m):
                    cnt[m] += 1
    print(f"TK{ep} JA:")
    for k, v in cnt.most_common(30):
        print(f"    {k!r}: {v}")
