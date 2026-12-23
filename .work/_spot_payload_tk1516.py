# -*- coding: utf-8 -*-
"""Soi payload TK15/TK16: kiem tra l loi doc (so -> chu), ma cau, vai, pause."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE / "kaggle_voxcpm" / "tk"

for ep in ("15", "16"):
    print("=" * 78)
    print("TAP", ep)
    for suf, lang in (("", "vi"), ("_EN", "en"), ("_JA", "ja")):
        p = BASE / f"ep{ep}" / "payload" / f"higgs_payload{suf}_tk{ep}.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        items = d["items"]
        print(f"\n-- {lang.upper()} ({len(items)} cau) --")
        # cau co so trong loi doc
        withnum = [i for i in items if any(c.isdigit() for c in i["text"])]
        print(f"  cau con chu so: {len(withnum)}")
        for i in withnum[:4]:
            print(f"    {i['id']}  text={i['text'][:110]}")
            print(f"           display={i['display'][:110]}")
        # vai + pause
        roles = {}
        for i in items:
            roles.setdefault(i["role"], []).append(i["id"])
        for r, ids in sorted(roles.items()):
            print(f"  vai {r}: {len(ids)} cau  ({', '.join(ids[:4])}{'...' if len(ids) > 4 else ''})")
        pa = [i["pause_after"] for i in items]
        print(f"  pause_after: min {min(pa)} max {max(pa)} · cau pause=0: {sum(1 for x in pa if x == 0)}")
        # file name
        bad = [i for i in items if not i["file"].endswith(".wav") or "." in i["file"]]
        print(f"  ten file wav sai: {len(bad)}")
