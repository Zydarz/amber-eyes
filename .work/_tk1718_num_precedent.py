# -*- coding: utf-8 -*-
"""Đối chiếu: 911 trong kịch bản JA gốc (Tap17) + năm trong EN spec TK15/16."""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]

print("=== 911 trong script JA gốc ===")
for f in [".work/script_tap17_JA.json", ".work/script_tap18_JA.json"]:
    p = ROOT / f
    if not p.exists():
        print(f, "KHONG CO")
        continue
    s = p.read_text(encoding="utf-8")
    for m in re.finditer(r".{0,45}(?:911|九百十一|九一一|九百十一).{0,45}", s):
        print(" ", f, "::", m.group(0).replace("\n", " "))

print()
print("=== EN spec Tap15/16: vi du nam viet chu ===")
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
for ep in ["15", "16"]:
    p = TIK / ("Tap" + ep + "_EN") / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")
    d = json.loads(p.read_text(encoding="utf-8"))
    n = 0
    for cid in d["clips"]:
        for ln in d["clips"][cid]["lines"]:
            t = ln["text"]
            if re.search(r"\b(19|20)\d\d\b|thousand|nineteen|twenty", t):
                print(" ", ep, ln.get("id") or ln.get("code"), "::", t[:110])
                n += 1
                if n >= 4:
                    break
        if n >= 4:
            break
