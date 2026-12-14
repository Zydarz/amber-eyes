#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""So thời lượng từng câu: file TTS VoxCPM2 VI vs timeline (xem có cùng bộ giọng không)."""
import json
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def dur(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


tl = json.loads((ROOT / ".work/timeline_s_t32.json").read_text(encoding="utf-8"))
man = {m["id"]: m for m in json.loads((ROOT / ".work/tts_manifest_t32.json").read_text(encoding="utf-8"))}
d = ROOT / ".work/kaggle_voxcpm_t32/out_full_vi/out/vi_ultimate"
rows = []
for it in tl["items"]:
    sid = it["id"]
    a, k = sid.split("#")
    an, el = a.split(".")
    p = d / f"{an}_{el}_{int(k)}.wav"
    if not p.exists():
        continue
    rows.append((sid, it["end"] - it["start"], dur(p), man[sid]["duration_s"]))
import statistics as st
diff_wav = [r[1] - r[2] for r in rows]
diff_man = [r[1] - r[3] for r in rows]
print(f"n={len(rows)}")
print(f"  timeline_dur − wav_dur : TB {st.mean(diff_wav):+.3f}s · trung vị {st.median(diff_wav):+.3f}s · max|Δ| {max(abs(x) for x in diff_wav):.2f}s")
print(f"  timeline_dur − manifest: TB {st.mean(diff_man):+.3f}s · trung vị {st.median(diff_man):+.3f}s · max|Δ| {max(abs(x) for x in diff_man):.2f}s")
print("  10 câu đầu (id | timeline | wav | manifest):")
for r in rows[:10]:
    print(f"    {r[0]:<9} {r[1]:6.2f} {r[2]:6.2f} {r[3]:6.2f}")
print("  10 câu cuối:")
for r in rows[-10:]:
    print(f"    {r[0]:<9} {r[1]:6.2f} {r[2]:6.2f} {r[3]:6.2f}")
