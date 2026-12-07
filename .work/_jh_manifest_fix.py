#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật prompt mới của 5 nền H26 vào .work/_jh_tk_bg_manifest.json (giữ artifact nhất quán với jobs file)."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAN = ROOT / ".work" / "_jh_tk_bg_manifest.json"
JOBS = ROOT / ".work" / "bg_jobs_jh_tk.json"

TARGETS = {
    "jhtk_tk2_01_penthouse_window",
    "jhtk_tk3_01_three_boxes",
    "jhtk_tk4_02_singapore_datacenter",
    "jhtk_tk6_02_hourglass",
    "jhtk_tk6_06_founders_workshop",
}

man = json.loads(MAN.read_text(encoding="utf-8"))
jobs = {j["name"]: j for j in json.loads(JOBS.read_text(encoding="utf-8"))}
n = 0
for name in TARGETS:
    j = jobs[name]
    man[name]["prompt_full"] = j["prompt_full"]
    man[name]["prompt"] = j["prompt"]
    man[name]["ghi_chu_h26"] = "sinh lai 07/12/2026 (bo tu kich hoat chu trong prompt) - da soi zoom 3-6x, sach chu"
    n += 1
MAN.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("cap nhat manifest cho %d nen" % n)
