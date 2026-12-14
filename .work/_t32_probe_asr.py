#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Soi: 20 token ASR đầu + 5 câu đầu (timeline cũ vs mới)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
lang = sys.argv[1] if len(sys.argv) > 1 else "en"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
suf = SUF[lang]
w = json.loads((ROOT / f".work/_t32_asr_win_{lang}.json").read_text(encoding="utf-8"))
print(f"--- {lang}: 25 từ ASR đầu")
for x in w[:25]:
    print(f"   {x['s']:8.2f}-{x['e']:8.2f}  {x['w']}")
tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8"))
print("--- 5 câu đầu (timeline cũ)")
for it in tl["items"][:5]:
    print(f"   {it['id']:<9} {it['start']:8.2f}-{it['end']:8.2f}  {it['text'][:70]}")
al = json.loads((ROOT / f".work/_t32_align_{lang}.json").read_text(encoding="utf-8"))
print("--- 5 câu đầu (mới)")
for r in al[:5]:
    print(f"   {r['id']:<9} {r.get('start')}–{r.get('end')} d_dur={r.get('d_dur')} votes={r.get('votes')} tok={r.get('tok')}")
print("--- 5 câu giữa")
for r in al[110:115]:
    print(f"   {r['id']:<9} {r.get('start')}–{r.get('end')} d_dur={r.get('d_dur')} votes={r.get('votes')} tok={r.get('tok')}")
