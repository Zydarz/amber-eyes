# -*- coding: utf-8 -*-
"""Liệt kê câu EN có số trong payload TK17/TK18 (đã chuẩn hoá) — dự báo rủi ro CER."""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NUM = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|"
                 r"fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|"
                 r"sixty|seventy|eighty|ninety|hundred|thousand|first|second|third|fourth|fifth|sixth|"
                 r"seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|"
                 r"seventeenth|eighteenth|nineteenth|twentieth)\b", re.I)

for ep in (17, 18):
    f = TK / ("ep%d/payload/higgs_payload_EN_tk%d.json" % (ep, ep))
    if not f.exists():
        print("thieu", f)
        continue
    data = json.loads(f.read_text(encoding="utf-8"))
    tasks = data["items"] if isinstance(data, dict) else data
    print("=" * 78)
    print("TK%d EN: %d cau" % (ep, len(tasks)))
    for t in tasks:
        txt = t.get("text", "")
        if NUM.search(txt):
            print("  %-12s %-4s %s" % (t.get("id"), t.get("role"), txt))
