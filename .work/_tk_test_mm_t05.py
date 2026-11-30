# -*- coding: utf-8 -*-
"""Thu 3 nen rui ro cao (de bi AI ve chu) de kiem chat luong + quota truoc khi sinh het."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tk_gen_bg_t05_v2 as G  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TEST = ["tk05_newspaper_classified_494", "tk05_metadata_screen", "tk05_church_website_search"]

reqs = []
for name in TEST:
    ref = next(r for n, r, c in G.__dict__["SCENES"] if n == name)
    p = os.path.join(G.ROOT, "assets", "bg", "_raw", ref)
    u = G.upload(p)
    print("upload", ref, "->", (u or "FAIL")[:60], flush=True)
    if u:
        reqs.append(G.build(name, ref, u))

rc, j = G.generate(reqs, "test")
print("rc=", rc)
print(G.summarize(j))
items = j.get("success_items") or []
print("success:", len(items))
G.download(items)
