# -*- coding: utf-8 -*-
"""Dump mo ta 44 nen Tap 18 (VI desc + EN prompt) de soan prompt 4 tang doc 9:16."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = r"D:/TEST/Gax/amber-eyes"


def rd(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


jobs = {}
for f in ("bg_jobs_tap18.json", "bg_jobs_tap18_new61.json"):
    for a in json.loads(rd(os.path.join(ROOT, ".work", f))):
        jobs.setdefault(a["name"], a)

order = json.loads(rd(os.path.join(ROOT, ".work", "_tk_t18_bg_list.json")))["spec_order"]
for i, it in enumerate(order, 1):
    n = it["name"]
    j = jobs.get(n, {})
    clip = it["uses"][0][0]
    print("[%02d] %s   (%s)" % (i, n, clip))
    print("    VI: %s" % j.get("desc", ""))
    print("    EN: %s" % j.get("prompt", ""))
    print()
