#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So thời lượng câu: align (ASR) vs file VoxCPM2 VI vs timeline cũ."""
import json
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
lang = sys.argv[1] if len(sys.argv) > 1 else "vi"


def dur(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


al = json.loads((ROOT / f".work/_t32_align_{lang}.json").read_text(encoding="utf-8"))
tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8")) if False else None
d = ROOT / ".work/kaggle_voxcpm_t32/out_full_vi/out/vi_ultimate"
print(f"{'id':<10}{'asr_dur':>9}{'wav':>8}{'cũ':>8}{'Δasr−wav':>11}")
n = 0
for r in al:
    if not r.get("ok") or n >= 14:
        continue
    sid = r["id"]
    a, k = sid.split("#")
    an, el = a.split(".")
    p = d / f"{an}_{el}_{int(k)}.wav"
    w = dur(p) if p.exists() else None
    print(f"{sid:<10}{r['asr_dur']:>9.2f}{(w if w else float('nan')):>8.2f}{r['dur_old']:>8.2f}"
          f"{(r['asr_dur'] - w) if w else float('nan'):>11.2f}")
    n += 1
