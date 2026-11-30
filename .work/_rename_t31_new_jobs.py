#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đổi tên 2 job mới của t31 cho khỏi trùng tiền tố a2_11 / a2_12.

a2_11_calendar_pages_2020_to_2025 và a2_12_escalation_spiral_staircase đã thuộc nhóm
element 2.07 (theo thứ tự xuất hiện). Job mới thuộc nhóm element 2.05 nên đổi sang
họ a2_10d / a2_10e (tiếp nối a2_10b, a2_10c của cùng nhóm).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
WORK = ROOT / ".work"

RENAME = {
    "t31_a2_11_moral_neutralization_self_deception": "t31_a2_10d_moral_neutralization_self_deception",
    "t31_a2_12_inviolable_life_no_bargain": "t31_a2_10e_inviolable_life_no_bargain",
}

path = WORK / "bg_jobs_tap31.json"
jobs = json.loads(path.read_text(encoding="utf-8"))
for j in jobs:
    if j["name"] in RENAME:
        old = j["name"]
        j["name"] = RENAME[old]
        print(f"  doi ten job: {old} -> {j['name']}")
path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")

# xoá file sinh nhầm tên nếu có
for old, new in RENAME.items():
    p_old = BG / f"{old}.png"
    p_new = BG / f"{new}.png"
    if p_old.exists() and not p_new.exists():
        p_old.rename(p_new)
        print(f"  doi ten file: {p_old.name} -> {p_new.name}")
    elif p_old.exists():
        print(f"  !! ca hai ton tai: {p_old.name} va {p_new.name}")

# kiểm tra trung ten
names = [j["name"] for j in jobs]
prefix = {}
for n in names:
    key = n.rsplit("_", 1)[0] if False else n
    prefix[n] = None
dups = {}
for n in names:
    stem = n.split("_")[1] + "_" + n.split("_")[2]  # t31_a2_11
    dups.setdefault(stem, []).append(n)
bad = {k: v for k, v in dups.items() if len(v) > 1}
print(f"\njob trung tien a2_XX: {len(bad)}")
for k, v in bad.items():
    print("  ", k, v)
print(f"tong job: {len(jobs)}")
