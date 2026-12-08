# -*- coding: utf-8 -*-
"""In kich ban Tap36 (VI) theo element: vai + tung cau — de chon cam xuc/nhip nghi (G3/A13)."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
_out = out_path.open("w", encoding="utf-8") if out_path else sys.stdout


def print(*a, **k):
    k["file"] = _out
    __builtins__.print(*a, **k)


doc = json.loads((HERE / "script_tap36.json").read_text(encoding="utf-8"))
for e in doc:
    sents = e.get("sentences") or []
    head = "### {} act={} kind={} vai={} ({}) — {} cau".format(
        e["id"], e.get("act"), e.get("kind"), e.get("role"), e.get("direction", ""), len(sents))
    print(head)
    if e.get("kind") != "LOI":
        print("   desc:", e.get("desc", "")[:200])
    for s in sents:
        print("   [{}] {}".format(s["id"], s["text"]))
    print()
