#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So diem 'chu hang' cua 5 nen vua sinh lai voi gia tri truoc khi sinh lai."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _jh_glyph_detect as G  # noqa: E402

BEFORE = {   # do o lan truoc khi sinh lai
    "jhtk_tk2_01_penthouse_window": 124.0,
    "jhtk_tk6_02_hourglass": 158.0,
    "jhtk_tk6_06_founders_workshop": 110.0,
    "jhtk_tk4_02_singapore_datacenter": 6.0,
    "jhtk_tk3_01_three_boxes": 0.0,
}

G.BG = pathlib.Path(r"D:/TEST/Gax/amber-eyes/assets/bg")
res = []
for p in sorted(G.BG.glob("jhtk_*.png")):
    s, rows = G.glyph_score(p)
    res.append((s, p.stem))
res.sort(reverse=True)
rank = {name: i + 1 for i, (_, name) in enumerate(res)}

print("%-38s %10s %10s %8s" % ("nen", "TRUOC", "SAU", "hang"))
for name, before in BEFORE.items():
    after = dict((n, s) for s, n in res)[name]
    print("%-38s %10.1f %10.1f %8d" % (name, before, after, rank[name]))
print("\ntop-10 sau khi sinh lai:")
for s, n in res[:10]:
    print("  %6.1f  %s" % (s, n))
