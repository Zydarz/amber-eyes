# -*- coding: utf-8 -*-
"""Kiểm tra lời đọc sau khi đổi số (VI/EN/JA) cho Tap17/Tap18 — in câu có số gốc."""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
TK = ROOT / "02_SAN_XUAT" / "TIKTOK"

for ep in ["17", "18"]:
    print("=" * 76)
    print("TAP", ep)
    spec = json.loads((TK / ("Tap" + ep) / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")).read_text(encoding="utf-8"))
    orig = {}
    for cid in spec["clips"]:
        for ln in spec["clips"][cid]["lines"]:
            orig[(ln.get("id") or ln.get("code"))] = ln["text"]
    for lg, suf in [("vi", ""), ("en", "_EN"), ("ja", "_JA")]:
        pl = json.loads((ROOT / ".work/kaggle_voxcpm/tk" / ("ep" + ep) / "payload" /
                         ("higgs_payload%s_tk%s.json" % (suf, ep))).read_text(encoding="utf-8"))
        print("---", lg.upper())
        for it in pl["items"]:
            src = orig.get(it["id"], "")
            if re.search(r"\d", src):
                print("  %-11s %s" % (it["id"], it["text"][:130]))
        # con so con sot trong lời đọc?
        left = [(it["id"], re.findall(r"\d+", it["text"])) for it in pl["items"]
                if re.search(r"\d", it["text"])]
        if left:
            print("  !! CON SO TRONG LOI DOC:", left)
        else:
            print("  (khong con so nao trong loi doc)")
