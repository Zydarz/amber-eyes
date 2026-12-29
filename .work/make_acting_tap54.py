#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate .work/acting_tap54.json — Acting and pauses for Episode 54 (Diao Aiqing).

Tập 54 Diao Aiqing (N1/N2 theo n_element của EPISODES["54"]).
Follows rules G1-G8, G10, A13, and qc_pause_gate standards.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
LANG_SUFFIX = sys.argv[1].upper() if len(sys.argv) > 1 else ""   # "" | "_EN" | "_JA" | "_KO"
SCRIPT_PATH = WORK / f"script_tap54{LANG_SUFFIX}.json"

if not SCRIPT_PATH.exists():
    raise FileNotFoundError(f"Missing {SCRIPT_PATH}")

SCRIPT = json.loads(SCRIPT_PATH.read_text(encoding="utf-8"))
N_ELEMENT = {"1.09": "N1", "3.07": "N1", "4.05": "N1", "5.08": "N1"}

# Chỗ nối hai lượt cùng vai bị parser gộp: nghỉ dài để chuyển ý
JOINTS = {"1.07#8", "4.07#6", "5.02#8", "4.04#9"}

# Base speed deltas per character
BASE_DELTA = {"H": -0.02, "D": -0.02, "C": -0.02, "N1": -0.02, "N2": -0.02}

# Default emotion per act and role
ACT_MOOD = {
    ("1", "H"): ("neutral", 0.0),
    ("1", "N1"): ("sad", -0.02),
    ("1", "D"): ("neutral", 0.0),
    ("2", "H"): ("neutral", 0.0),
    ("2", "D"): ("neutral", 0.0),
    ("2", "C"): ("neutral", 0.0),
    ("3", "H"): ("neutral", 0.0),
    ("3", "D"): ("neutral", 0.0),
    ("3", "C"): ("neutral", 0.0),
    ("4", "H"): ("neutral", 0.0),
    ("4", "D"): ("neutral", 0.0),
    ("4", "N1"): ("sad", -0.03),
    ("2", "N1"): ("sad", -0.02),
    ("1", "N2"): ("sad", -0.02),
    ("3", "N2"): ("sad", -0.02),
    ("1", "N1"): ("sad", -0.02),
    ("5", "N2"): ("sad", -0.02),
    ("4", "C"): ("neutral", 0.0),
    ("5", "H"): ("neutral", 0.0),
    ("5", "C"): ("neutral", 0.0),
    ("5", "D"): ("neutral", 0.0),
}

# Special sentence emotions and speed tweaks
SPECIAL_EMOTIONS = {}

def pause_for(script, el_idx, s_idx, n_sent, role, text):
    """Determine pause_after for each sentence following qc_pause_gate rules."""
    is_last = (s_idx == n_sent - 1)
    if is_last:
        next_role = None
        for j in range(el_idx + 1, len(script)):
            if script[j].get("kind") == "LOI":
                next_role = N_ELEMENT.get(script[j]["id"], script[j]["role"])
                break
        if next_role and next_role != role:
            return 0.8
        return 0.6
    t_clean = text.rstrip("”\" ").strip()
    if t_clean.endswith("?"):
        return 0.5
    if len(text.split()) >= 25:
        return 0.4
    return 0.3

# Build acting structure
acting = {}
pause_after = {}

for el_idx, el in enumerate(SCRIPT):
    if el.get("kind") != "LOI":
        continue
    act_str = str(el["act"])
    raw_role = el["role"]
    role = N_ELEMENT.get(el["id"], raw_role)
    sents = el.get("sentences", [])
    n_sent = len(sents)

    default_emo, default_spd = ACT_MOOD.get((act_str, role), ("neutral", 0.0))
    base_delta = BASE_DELTA.get(role, -0.02)

    for s_idx, s in enumerate(sents):
        sid = s["id"]
        if sid in SPECIAL_EMOTIONS:
            emo, spd_tweak = SPECIAL_EMOTIONS[sid]
            final_speed = round(base_delta + spd_tweak, 3)
        else:
            emo = default_emo
            final_speed = round(base_delta + default_spd, 3)

        final_speed = max(-0.06, min(0.02, final_speed))
        acting[sid] = [emo, final_speed, 0, None]
        pause_after[sid] = 0.9 if sid in JOINTS else pause_for(SCRIPT, el_idx, s_idx, n_sent, role, s["text"])

total_sents = len(acting)
print(f"Tổng số câu thoại: {total_sents}")
print(f"Số câu có nhịp nghỉ pause_after: {len(pause_after)} / {total_sents} ({len(pause_after)/total_sents:.1%})")

output_data = {
    "_meta": {
        "episode": "54",
        "description": f"Acting & Pause parameters for Tap 54{LANG_SUFFIX}",
        "total_sentences": total_sents,
        "pause_count": len(pause_after),
    },
    "_pause_after": pause_after,
}
output_data.update(acting)

out_file = WORK / f"acting_tap54{LANG_SUFFIX}.json"
out_file.write_text(json.dumps(output_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Đã xuất file diễn xuất: {out_file}")
