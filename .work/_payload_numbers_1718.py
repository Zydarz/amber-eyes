# -*- coding: utf-8 -*-
"""Kiem tra phan SO con lai trong payload TK17/TK18 (3 ngon ngu) sau khi chuan hoa."""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

for ep in (17, 18):
    for f in sorted((TK / ("ep%d/payload" % ep)).glob("*.json")):
        lg = "vi" if "EN" not in f.name and "JA" not in f.name else ("en" if "_EN" in f.name else "ja")
        data = json.loads(f.read_text(encoding="utf-8"))
        items = data["items"] if isinstance(data, dict) else data
        arabic = []
        kanji = []
        for it in items:
            txt = it.get("text", "")
            if re.search(r"\d", txt):
                arabic.append((it.get("id"), txt))
            if re.search(r"[〇零一二三四五六七八九十百千万億]", txt):
                kanji.append((it.get("id"), txt))
        print(f"TK{ep} {lg}: {len(items)} cau | co chu so arabic: {len(arabic)} | co han so kanji: {len(kanji)}")
        for i, t in arabic:
            print(f"    ARABIC {i}: {t[:110]}")
        for i, t in kanji:
            print(f"    KANJI  {i}: {t[:110]}")
