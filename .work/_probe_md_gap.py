# -*- coding: utf-8 -*-
"""So 3 kich ban .md chuan cua Tap36 (da parse) — do thieu mã câu EN/JA so voi VI."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
W = pathlib.Path(__file__).resolve().parent

docs = {}
for tag, f in (("VI", "_probe_t36_vi.json"), ("EN", "_probe_t36_en.json"), ("JA", "_probe_t36_ja.json")):
    p = W / f
    if not p.exists():
        print(tag, "MISSING", f)
        continue
    docs[tag] = json.loads(p.read_text(encoding="utf-8"))


def flat(doc):
    out = []
    for e in doc:
        for s in e.get("sentences") or []:
            out.append((s["id"], s["text"]))
    return out


for tag, doc in docs.items():
    s = flat(doc)
    print("{}: elements={} sentences={} first={} last={}".format(tag, len(doc), len(s), s[0][0], s[-1][0]))

vi = flat(docs["VI"])
vi_map = dict(vi)
for tag in ("EN", "JA"):
    if tag not in docs:
        continue
    have = [i for i, _ in flat(docs[tag])]
    hs = set(have)
    missing = [i for i, _ in vi if i not in hs]
    extra = [i for i in have if i not in dict(vi)]
    print("\n{} vs VI: THIEU {} / THUA {}".format(tag, len(missing), len(extra)))
    # theo tung hoi
    byact = {}
    for m in missing:
        byact.setdefault(m.split(".")[0], []).append(m)
    for a in sorted(byact, key=lambda x: int(x) if x.isdigit() else 0):
        print("   Hoi {}: {} mã ({})".format(a, len(byact[a]), ", ".join(byact[a])))
    if extra:
        print("   THUA:", extra[:20])
