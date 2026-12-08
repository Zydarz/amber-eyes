# -*- coding: utf-8 -*-
"""Đo độ lệch mã câu VI/EN/JA của một tập: câu nào của VI chưa có trong EN/JA."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
W = pathlib.Path(__file__).resolve().parent

ep = sys.argv[1] if len(sys.argv) > 1 else "36"


def load(pat):
    p = W / pat
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def ids_of(doc):
    out = []
    for e in doc:
        for s in e.get("sentences") or []:
            out.append((s["id"], s["text"]))
    return out


vi = load("script_tap{}.json".format(ep))
en = load("script_tap{}_EN.json".format(ep))
ja = load("script_tap{}_JA.json".format(ep))

for name, doc in (("VI", vi), ("EN", en), ("JA", ja)):
    if doc is None:
        print(name, "-> MISSING")
        continue
    s = ids_of(doc)
    print("{}: elements={} sentences={}".format(name, len(doc), len(s)))

vi_ids = [i for i, _ in ids_of(vi)] if vi else []
for name, doc in (("EN", en), ("JA", ja)):
    if doc is None:
        continue
    have = [i for i, _ in ids_of(doc)]
    missing = [i for i in vi_ids if i not in set(have)]
    extra = [i for i in have if i not in set(vi_ids)]
    print("\n{} vs VI: thiếu {} mã câu / thừa {} mã câu".format(name, len(missing), len(extra)))
    print("  thiếu:", missing[:40])
    if extra:
        print("  thừa :", extra[:20])
    # câu VI thiếu, in kèm text để dịch
    tmap = {i: t for i, t in ids_of(doc)}
    vmap = {i: t for i, t in ids_of(vi)}
    for m in missing[:40]:
        print("   [{}] {}".format(m, vmap[m][:120]))
