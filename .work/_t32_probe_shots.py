#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So 2 shot cuối của shots_t32.json (bản đã vá thẻ kết) và bản gốc trong .work/_cu."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

for p in [ROOT / ".work/shots_t32.json",
          ROOT / ".work/_cu/t32_endcard_20261203/shots_t32.json"]:
    if not p.exists():
        print("thiếu", p)
        continue
    d = json.load(open(p, encoding="utf-8"))
    print(f"=== {p.name} · total {d['total']} · {len(d['shots'])} shot")
    for sh in d["shots"][-2:]:
        print(json.dumps(sh, ensure_ascii=False, indent=1))
