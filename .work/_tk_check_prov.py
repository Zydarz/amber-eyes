# -*- coding: utf-8 -*-
"""Kiem tra provenance.json: cac dong lien quan Tap 08 TikTok (tk08_*)."""
import json
import os

P = r"D:\TEST\Gax\amber-eyes\provenance.json"
d = json.load(open(P, encoding="utf-8"))
print("total rows:", len(d))
print("row0 keys:", list(d[0].keys()))
print("row0 sample:", json.dumps(d[0], ensure_ascii=False)[:400])

hit = []
for r in d:
    blob = json.dumps(r, ensure_ascii=False)
    if "tk08_" in blob:
        hit.append(r)
print("\nrows mentioning tk08_:", len(hit))

names = set()
for r in hit:
    for v in r.values():
        if isinstance(v, str) and "tk08_" in v:
            for tok in v.replace('"', " ").replace(",", " ").split():
                if tok.startswith("tk08_"):
                    names.add(tok.strip(".,;:()[]"))
print("distinct tk08 tokens:", len(names))
for n in sorted(names):
    print("  ", n)

print("\n--- 2 row mau ---")
for r in hit[:2]:
    print(json.dumps(r, ensure_ascii=False, indent=1)[:800])
    print()
