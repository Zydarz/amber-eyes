# -*- coding: utf-8 -*-
"""Đo parity VI/EN/JA + cấu trúc timeline cho vài tập để biết quy ước của pipeline."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
W = pathlib.Path(__file__).resolve().parent

for ep in sys.argv[1:] or ["t35", "t34", "t33", "t36"]:
    print("=== ep", ep)
    for suf, pat in [("", "script_{}.json"), ("_EN", "script_{}_EN.json"), ("_JA", "script_{}_JA.json")]:
        p = W / pat.format(ep)
        if not p.exists():
            print("  ", p.name, "MISSING")
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        s = [x for e in d for x in e.get("sentences") or []]
        last = s[-1]["id"] if s else "-"
        first = s[0]["id"] if s else "-"
        print("  {:28} elements={:3} sentences={:4} first={} last={}".format(p.name, len(d), len(s), first, last))
    for suf, pat in [("", "timeline_s_{}.json"), ("_EN", "timeline_s_EN_{}.json"), ("_JA", "timeline_s_JA_{}.json")]:
        p = W / pat.format(ep)
        if not p.exists():
            print("  ", p.name, "MISSING")
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        it = d["items"]
        print("  {:28} items={:4} first={} last={} total={}".format(p.name, len(it), it[0]["id"], it[-1]["id"], d["total"]))
