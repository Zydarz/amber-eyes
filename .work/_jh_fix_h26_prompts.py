# -*- coding: utf-8 -*-
"""Cập nhật prompt của 5 nền TikTok JH vi phạm H26 trong .work/bg_jobs_jh_tk.json.

Nguồn chuẩn = OVERRIDE trong .work/jh_bg_plan.py (đã sửa 07/12/2026).
Script này CHỈ cập nhật field `prompt` + `prompt_full` cho đúng 5 job đó,
không đụng tới 59 job còn lại (L8: không sửa cấu hình chung cho tập khác).
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import jh_bg_plan as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
JOBS = ROOT / ".work" / "bg_jobs_jh_tk.json"
AR = "9:16 vertical"

TARGETS = [
    "jhtk_tk2_01_penthouse_window",
    "jhtk_tk3_01_three_boxes",
    "jhtk_tk4_02_singapore_datacenter",
    "jhtk_tk6_02_hourglass",
    "jhtk_tk6_06_founders_workshop",
]

jobs = json.loads(JOBS.read_text(encoding="utf-8"))
idx = {j["name"]: j for j in jobs}
n = 0
for name in TARGETS:
    short = name[5:] if name.startswith("jhtk_") else name
    scene = P.OVERRIDE.get(short)
    if not scene:
        raise SystemExit("OVERRIDE khong co %s" % short)
    j = idx[name]
    old = j.get("prompt_full", "")
    j["prompt"] = P.scene_only(scene)
    j["prompt_full"] = P.prompt(scene, AR)
    n += 1
    print("### %s\n  CU : %s\n  MOI: %s\n" % (name, old[:90] + "...", j["prompt_full"][:90] + "..."))

JOBS.write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("cap nhat %d/%d job trong %s" % (n, len(TARGETS), JOBS))
