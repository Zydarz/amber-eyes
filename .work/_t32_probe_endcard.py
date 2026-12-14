#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""In shot cuối (thẻ kết) của 3 file shots_*_t32.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
for f in ["shots_t32.json", "shots_EN_t32.json", "shots_JA_t32.json"]:
    p = ROOT / ".work" / f
    if not p.exists():
        print("thiếu", f)
        continue
    d = json.load(open(p, encoding="utf-8"))
    last = d["shots"][-1]
    print(f"=== {f} · total {d['total']} · {len(d['shots'])} shot · cuối: id={last['id']} "
          f"template={last.get('template')} camera={last.get('camera')} bg={last.get('bg')}")
    print("    segments:", json.dumps(last.get("segments"), ensure_ascii=False))
    print("    beat_text:", repr(last.get("beat_text")))
    prev = d["shots"][-2]
    print(f"    trước đó: id={prev['id']} {prev['start']}–{prev['end']} sentences={prev.get('sentences')} bg={prev.get('bg')}")
