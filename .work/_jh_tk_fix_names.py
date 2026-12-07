# -*- coding: utf-8 -*-
"""Don ten sai 'tkjh_jhtk_*' -> 'tkjh_*' trong assets/bg + provenance.json.

Chay 1 lan sau khi doi quy uoc ten. Goc cu giu trong .work/_cu/tkjh_badname_<stamp>/.
"""
import io
import json
import os
import pathlib
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DST = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"

stamp = time.strftime("%Y%m%d_%H%M")
bak = HERE / "_cu" / ("tkjh_badname_%s" % stamp)
bak.mkdir(parents=True, exist_ok=True)

# --- 1. di chuyen file ---
for p in sorted(DST.glob("tkjh_jhtk_*.png")):
    new_name = "tkjh_" + p.stem[len("tkjh_jhtk_"):]
    shutil.move(str(p), str(bak / p.name))
    print("move %s -> (backup) %s" % (p.name, bak / p.name))
    # file dung ten moi se duoc postprocess sinh lai o lan sau

# --- 2. sua provenance ---
prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
is_list = isinstance(prov, list)
items = prov if is_list else prov.get("tai_san", prov.get("items", []))
shutil.copy2(PROV, bak / "provenance.json")

removed = 0
keep = []
for it in items:
    f = it.get("file", "")
    if f.startswith("assets/bg/tkjh_jhtk_"):
        removed += 1
        continue
    keep.append(it)
items = keep

if is_list:
    out = items
else:
    out = prov
    for k in ("tai_san", "items"):
        if k in out:
            out[k] = items
PROV.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("provenance: xoa %d dong sai ten" % removed)
print("backup ->", bak)
