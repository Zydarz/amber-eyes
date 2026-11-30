#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra ảnh t31 còn thiếu + shard provenance có tên cũ không."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
WORK = ROOT / ".work"

jobs = json.loads((WORK / "bg_jobs_tap31.json").read_text(encoding="utf-8"))
miss = [j["name"] for j in jobs if not (BG / f"{j['name']}.png").exists()]
print(f"tap 31: {len(jobs) - len(miss)}/{len(jobs)} co file · thieu {len(miss)}: {miss}")

shard = WORK / "_prov_shard_t31.json"
if shard.exists():
    ent = json.loads(shard.read_text(encoding="utf-8"))
    names = [e["file"] for e in ent]
    stale = [n for n in names if "a2_11_moral" in n or "a2_12_inviolable" in n]
    print(f"shard t31: {len(ent)} dong · dong ten cu: {stale}")
    # sua ten trong shard cho khop
    fixed = 0
    for e in ent:
        f = e["file"]
        if "a2_11_moral" in f:
            e["file"] = f.replace("a2_11_moral", "a2_10d_moral"); fixed += 1
        elif "a2_12_inviolable" in f:
            e["file"] = f.replace("a2_12_inviolable", "a2_10e_inviolable"); fixed += 1
    if fixed:
        shard.write_text(json.dumps(ent, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  da sua {fixed} dong ten trong shard")
