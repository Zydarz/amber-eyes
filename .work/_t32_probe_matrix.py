#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ma trận công thức trộn: {nguồn thời lượng câu} x {có/không pause_after} -> tổng thời lượng,
so với mp3 master hiện tại (VI 2121.68s)."""
import json
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(ROOT / ".work"))
from _t32_probe_layout import layout  # noqa: E402

script = json.loads((ROOT / ".work/script_tap32.json").read_text(encoding="utf-8"))
man = {m["id"]: m for m in json.loads((ROOT / ".work/tts_manifest_t32.json").read_text(encoding="utf-8"))}
pause = json.loads((ROOT / ".work/acting_tap32.json").read_text(encoding="utf-8")).get("_pause_after", {})


def dur(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


d = ROOT / ".work/kaggle_voxcpm_t32/out_full_vi/out/vi_ultimate"
wav_d = {}
for sid in man:
    a, k = sid.split("#")
    an, el = a.split(".")
    wav_d[sid] = dur(d / f"{an}_{el}_{int(k)}.wav")
man_d = {sid: m["duration_s"] for sid, m in man.items()}

w0 = ROOT / ".work/kaggle_voxcpm_t32/out_full_vi/out/vi_ultimate/1_02_1.wav"
with wave.open(str(w0)) as w:
    print(f"1_02_1.wav: {w.getframerate()} Hz · {w.getnchannels()} ch · {w.getsampwidth()*8} bit · "
          f"{w.getnframes()/w.getframerate():.2f}s (manifest ghi {man['1.02#1']['duration_s']}s)")

for lab, durs in (("wav VoxCPM2", wav_d), ("manifest duration_s", man_d)):
    for plab, p in (("có pause", pause), ("không pause", {})):
        items, markers, acts, ev, total = layout(script, man, durs, p)
        print(f"  {lab:<20} {plab:<12} -> tổng {total:8.2f}s · lời cuối {ev:8.2f}s")
print("  mp3 master hiện tại        -> tổng  2121.68s")
