# -*- coding: utf-8 -*-
"""Doi chieu model Cloudflare Workers AI nao nhan width/height (doc 9:16 that).

Khong ton ton neurons khi model tu choi tham so (HTTP 400 truoc khi chay inference).

usage: py -3 .work/_tk_cf_models_probe.py
"""
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import flux_client  # noqa: E402

MODELS = [
    "@cf/black-forest-labs/flux-1-schnell",
    "@cf/black-forest-labs/flux-1-dev",
    "@cf/black-forest-labs/flux-1.1-pro",
    "@cf/black-forest-labs/flux-2-klein-4B",
    "@cf/black-forest-labs/flux-2-klein-8B",
    "@cf/black-forest-labs/flux-2-klein-9B",
]

pool = flux_client.get_account_pool()
acc = pool[0]
print("account:", acc["id"][:6] + "..." + acc["id"][-4:])

for m in MODELS:
    url = "https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s" % (acc["id"], m)
    payload = json.dumps({"prompt": "a plain grey studio wall, vertical portrait, soft light",
                          "steps": 1, "width": 768, "height": 1365}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={
        "Authorization": "Bearer %s" % acc["token"], "Content-Type": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        ok = bool(data.get("success")) and "image" in (data.get("result") or {})
        size = ""
        if ok:
            import base64
            import io
            from PIL import Image
            raw = base64.b64decode(data["result"]["image"])
            with Image.open(io.BytesIO(raw)) as im:
                size = " size=%s" % (im.size,)
        print("%-48s -> OK (sinh anh duoc)%s" % (m, size))
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", "replace")
        short = err[:220].replace("\n", " ")
        print("%-48s -> HTTP %s | %s" % (m, e.code, short))
    except Exception as e:  # noqa: BLE001
        print("%-48s -> ERR %s" % (m, e))
