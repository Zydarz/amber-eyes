#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm kê ảnh nền theo tập (30/11/2026) để cập nhật báo cáo tổng thể."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
WORK = ROOT / ".work"

rows = []
for ep in range(1, 70):
    jobs_f = WORK / f"bg_jobs_tap{ep:02d}.json"
    n_job = n_file = 0
    if jobs_f.exists():
        jobs = json.loads(jobs_f.read_text(encoding="utf-8"))
        n_job = len(jobs)
        n_file = sum(1 for j in jobs if (BG / f"{j['name']}.png").exists())
    shot_f = WORK / f"shot_map_tap{ep:02d}.json"
    n_shot = len(json.loads(shot_f.read_text(encoding="utf-8"))) if shot_f.exists() else 0
    if n_job or n_shot:
        rows.append((ep, n_job, n_shot, n_file))

print("=== Tập có job ảnh nền ===")
print(f"{'Tap':>4} {'job':>5} {'shot':>5} {'co file':>8} {'thieu':>6}")
for ep, nj, ns, nf in rows:
    print(f"{ep:>4} {nj:>5} {ns:>5} {nf:>8} {nj - nf:>6}")

need = [(ep, nj - nf) for ep, nj, ns, nf in rows if nj - nf > 0]
print(f"\nTập cần sinh thêm: {len(need)} · tổng {sum(x for _, x in need)} ảnh")
for ep, n in need:
    print(f"   Tap{ep:02d}: {n}")
done = [(ep, nj, nf) for ep, nj, ns, nf in rows if nj and nj == nf]
print(f"\nTập đủ ảnh: {len(done)} -> " + ", ".join(f"T{e:02d}({n})" for e, j, n in done))

prov = json.loads((ROOT / "provenance.json").read_text(encoding="utf-8"))
print(f"\nprovenance.json: {len(prov)} dong")
top = len([f for f in BG.iterdir() if f.is_file()])
print(f"assets/bg/ file goc: {top}")
for d in sorted(BG.iterdir()):
    if d.is_dir():
        print(f"   {d.name}/: {len(list(d.iterdir()))}")
