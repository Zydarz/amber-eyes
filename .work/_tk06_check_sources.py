# -*- coding: utf-8 -*-
"""Kiem tra 50 ma nguon trong md v2 Tap06: ma nao ton tai trong master, ma nao treo.

Dung: py -3 .work/_tk06_check_sources.py
"""
import json
import pathlib
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
sys.path.insert(0, str(HERE))
from _build_tk_tap06_v2 import LANGS, parse_plan  # noqa: E402

tl = json.loads((HERE / "timeline_s_t06.json").read_text(encoding="utf-8-sig"))
MASTER = {i["id"]: i["text"] for i in tl["items"]}

plan = parse_plan(TIK / "Tap06" / "KE_HOACH_CLIP_TAP06.md")
codes = []
for cid in sorted(plan):
    for l in plan[cid]["lines"]:
        codes.append((l["id"], l["source"], l["text"]))

print("Tong mau: %d" % len(codes))
print("\n--- MA NGUON KHONG TON TAI TRONG MASTER ---")
for lid, src, txt in codes:
    if src in ("hook", "CTA"):
        continue
    if src not in MASTER:
        print("  %-10s src=%-12s | %s" % (lid, src, txt[:90]))

print("\n--- MA NGUON TON TAI: text khop master hay da viet lai? ---")
same = 0
diff = 0
for lid, src, txt in codes:
    if src in ("hook", "CTA"):
        continue
    if src not in MASTER:
        continue
    if MASTER[src].strip() == txt.strip():
        same += 1
    else:
        diff += 1
print("  giong master: %d · viet lai: %d" % (same, diff))

print("\n--- PHO BO MA NGUON (trong 50 cau) ---")
c = Counter(s for _, s, _ in codes)
for s, n in sorted(c.items(), key=lambda x: (-x[1], x[0])):
    print("  %-12s %d" % (s, n))

print("\n--- SO DO CHOI 3 NGON NGU: cung ma nguon? ---")
seqs = {}
for lang in ("VI", "EN", "JA"):
    p = parse_plan(TIK / LANGS[lang]["dir"] / LANGS[lang]["plan"])
    seqs[lang] = [(l["id"], l["source"]) for cid in sorted(p) for l in p[cid]["lines"]]
for lang in ("EN", "JA"):
    print("  VI == %s : %s" % (lang, "GIONG" if seqs[lang] == seqs["VI"] else "KHAC"))
