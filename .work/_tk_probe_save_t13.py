# -*- coding: utf-8 -*-
"""Tai 2 anh probe ve .work/tk_img_raw_t13/ de khong ton quota sinh lai."""
import os
import shutil
import sys
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t13")
os.makedirs(OUT, exist_ok=True)

ITEMS = [
    ("tk13_perfect_daughter_facade", "471578595766397"),
    ("tk13_tied_hands_phone_contradiction", "471579477852274"),
]

import subprocess  # noqa: E402
for name, node in ITEMS:
    dst = os.path.join(OUT, name + ".jpg")
    if os.path.exists(dst):
        print("da co:", dst)
        continue
    p = subprocess.run(["mcode-tools", "get_asset_url", node], shell=True, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=300)
    txt = (p.stdout or "").strip() or (p.stderr or "").strip()
    import json
    try:
        d = json.loads(txt)
    except Exception:
        i = txt.find("{")
        d = json.loads(txt[i:]) if i >= 0 else {}
    url = d.get("download_url") or d.get("url")
    if not url:
        print("FAIL url:", name, txt[:200])
        continue
    tmp = dst + ".part"
    with urllib.request.urlopen(url, timeout=600) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    os.replace(tmp, dst)
    print("tai xong %-46s %7.0f KB" % (name, os.path.getsize(dst) / 1024))
