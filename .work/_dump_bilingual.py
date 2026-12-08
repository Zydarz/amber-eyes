# -*- coding: utf-8 -*-
"""In song song VI / EN / JA cho các element biếc câu để dịch bù (parity 1:1)."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent


def load(f):
    p = HERE / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


vi, en, ja = load("script_tap36.json"), load("script_tap36_EN.json"), load("script_tap36_JA.json")
lang = sys.argv[1] if len(sys.argv) > 1 else "en"
out_path = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
_out = out_path.open("w", encoding="utf-8") if out_path else sys.stdout
other = {"en": en, "ja": ja}[lang]
tag = lang.upper()


def print(*a, **k):
    k["file"] = _out
    __builtins__.print(*a, **k)

vi_map = {e["id"]: e for e in vi}
other_map = {e["id"]: e for e in other}

for eid in vi_map:
    ve = vi_map[eid]
    oe = other_map.get(eid)
    vs = ve.get("sentences") or []
    os_ = (oe.get("sentences") or []) if oe else []
    vsids = {s["id"] for s in vs}
    osids = {s["id"] for s in os_}
    missing = [s for s in vs if s["id"] not in osids]
    extra = [s for s in os_ if s["id"] not in vsids]
    if not missing and not extra:
        continue
    print("\n######## ELEMENT {}  (act {} · vai {})  VI {} câu / {} {} câu".format(
        eid, ve.get("act"), ve.get("role"), len(vs), tag, len(os_)))
    print("--- VI ---")
    for s in vs:
        mark = "  <<< THIEU o {} {}".format(tag, s["id"]) if s["id"] not in osids else ""
        print("  [{}] {}{}".format(s["id"], s["text"], mark))
    print("--- {} ---".format(tag))
    for s in os_:
        mark = "  <<< THUA o {}".format(s["id"]) if s["id"] not in vsids else ""
        print("  [{}] {}{}".format(s["id"], s["text"], mark))
