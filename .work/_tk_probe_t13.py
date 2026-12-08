# -*- coding: utf-8 -*-
"""Probe nhanh quota MiniMax: goi 2 anh xac dinh allowance con hay da het (loi 402)."""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tk_src_t13 import prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))

names = ["tk13_perfect_daughter_facade", "tk13_tied_hands_phone_contradiction"]
reqs = [{
    "prompt": prompt_for(n),
    "aspect_ratio": "9:16",
    "area": os.environ.get("TK_AREA", "2K"),
    "n": 1,
    "output_format": "jpeg",
    "output_file": n,
} for n in names]

af = os.path.join(HERE, "_tk_img_req_t13_probe.json")
with io.open(af, "w", encoding="utf-8", newline="\n") as f:
    json.dump({"requests": reqs}, f, ensure_ascii=False, indent=1)

import subprocess  # noqa: E402
p = subprocess.run(["mcode-tools", "connector", "call", "connector__matrix__generate_image",
                    "--args-file", af], shell=True, capture_output=True, text=True,
                   encoding="utf-8", errors="replace", timeout=1200)
print("rc=", p.returncode)
txt = (p.stdout or "").strip() or (p.stderr or "").strip()
try:
    j = json.loads(txt)
except Exception:
    i = txt.find("{")
    j = json.loads(txt[i:]) if i >= 0 else {"_raw": txt[:1500]}
print("success_items:", len(j.get("success_items") or []))
for it in (j.get("success_items") or []):
    print("   OK", it.get("file_name"), it.get("node_id"))
print("failed_items:", len(j.get("failed_items") or []))
for it in (j.get("failed_items") or [])[:4]:
    print("   FAIL", json.dumps(it, ensure_ascii=False)[:400])
if not j.get("success_items") and not j.get("failed_items"):
    print(json.dumps(j, ensure_ascii=False)[:1200])
