# -*- coding: utf-8 -*-
"""Probe 1 anh MiniMax de kiem tra allowance + schema truoc khi chay 64 nen."""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
jobs = json.load(io.open(os.path.join(HERE, "bg_jobs_jh_tk.json"), encoding="utf-8"))
j = jobs[0]
req = {"requests": [{"prompt": j["prompt_full"], "aspect_ratio": "9:16", "area": "2K",
                     "n": 1, "output_format": "jpeg", "output_file": j["name"]}]}
with io.open(os.path.join(HERE, "_jh_probe_req.json"), "w", encoding="utf-8") as f:
    json.dump(req, f, ensure_ascii=False)
print(j["name"])
