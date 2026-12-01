# -*- coding: utf-8 -*-
"""In cac cau master lien quan toi 4 ma nguon 'treo' trong md v2 Tap06.

Dung: py -3 .work/_tk06_dump_master_ctx.py
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent

for fn in ("timeline_s_t06.json",):
    d = json.loads((HERE / fn).read_text(encoding="utf-8-sig"))
    for it in d["items"]:
        i = it["id"]
        if i.startswith(("4.10#", "4.11#", "5.02#", "5.03#", "5.04#", "5.06#")):
            print("%-10s %s" % (i, it["text"]))
