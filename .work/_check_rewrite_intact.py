#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So prompt hiện tại của bg_jobs_tap31/32 với bản ĐÃ VIẾT LẠI trong _rewrite_prompts_t31_32.py."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".work"))
from _rewrite_prompts_t31_32 import T31, T32  # noqa: E402

for ep, mapping in ((31, T31), (32, T32)):
    jobs = json.loads((ROOT / ".work" / f"bg_jobs_tap{ep:02d}.json").read_text(encoding="utf-8"))
    n = {j["name"]: j.get("prompt", "") for j in jobs}
    lost = [k for k, v in mapping.items() if n.get(k) != v]
    added = [k for k in n if k not in mapping and not k.startswith(f"t{ep}_a1")]
    print(f"tap {ep}: {len(n)} job · prompt da viet lai con nguyen: {len(mapping)-len(lost)}/{len(mapping)}"
          f" · BI REVERT: {len(lost)}")
    for k in lost[:15]:
        print("   REVERT:", k)
        print("      hien tai:", n.get(k, "<khong co>")[:160])
    if ep == 31:
        extra = [k for k in n if k not in mapping]
        print("   job ngoai danh sach viet lai:", extra)
