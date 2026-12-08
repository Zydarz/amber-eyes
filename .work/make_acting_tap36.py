#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate .work/acting_tap36.json — Acting and pauses for Episode 36 (Quái Vật Florence).

Tập 36 trước 23/11/2026 mang số 41; sau khi đánh số lại, kịch bản Florence nằm ở Tap36
(xem 90_LUU_TRU/BaoCao_Fix_NhamSoTap36_44_20261208.md).

Follows rules G1-G8, G10, A13, and qc_pause_gate standards.
Cảm xúc chỉ dùng 4 trạng thái an toàn: neutral · sad · fearful · surprised (G3).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
LANG_SUFFIX = sys.argv[1].upper() if len(sys.argv) > 1 else ""   # "" | "_EN" | "_JA" | "_KO"
SCRIPT_PATH = WORK / f"script_tap36{LANG_SUFFIX}.json"

if not SCRIPT_PATH.exists():
    raise FileNotFoundError(f"Missing {SCRIPT_PATH}")

SCRIPT = json.loads(SCRIPT_PATH.read_text(encoding="utf-8"))
# N1 = nhân chứng hàng xóm Signa (1.07) · N2 = Giancarlo Lotti, kẻ đồng lõa tự thú (4.04)
# Sửa 08/12/2026: bản cũ ghi "4.05" -> N2 (số tập cũ của Kinkel); ở Florence element
# 4.05 là CHUYÊN GIA TÂM LÝ, Lotti nói ở 4.04.
N_ELEMENT = {"1.07": "N1", "4.04": "N2"}

# Base speed deltas per character
BASE_DELTA = {"H": -0.02, "D": -0.02, "C": -0.02, "N1": -0.02, "N2": -0.02}

# Default emotion per act and role
ACT_MOOD = {
    ("1", "H"): ("neutral", 0.0),
    ("1", "N1"): ("sad", -0.03),
    ("1", "D"): ("neutral", 0.0),
    ("1", "C"): ("neutral", 0.0),
    ("2", "H"): ("neutral", 0.0),
    ("2", "D"): ("neutral", 0.0),
    ("2", "C"): ("neutral", 0.0),
    ("3", "H"): ("neutral", 0.0),
    ("3", "D"): ("neutral", 0.0),
    ("3", "C"): ("neutral", 0.0),
    ("4", "H"): ("neutral", 0.0),
    ("4", "N2"): ("sad", -0.03),
    ("4", "C"): ("neutral", 0.0),
    ("4", "D"): ("neutral", 0.0),
    ("5", "H"): ("neutral", 0.0),
    ("5", "C"): ("neutral", 0.0),
    ("5", "D"): ("neutral", 0.0),
}

# Special sentence emotions and speed tweaks
SPECIAL_EMOTIONS = {
    # Hồi 1: đêm 21/08/1968 tại Signa — cảm xúc báo động và tang thương
    "1.02#13": ("fearful", -0.02),
    "1.02#14": ("sad", -0.02),
    "1.04#3": ("fearful", -0.02),
    "1.04#5": ("fearful", -0.03),
    "1.04#6": ("sad", -0.03),
    "1.04#7": ("sad", -0.03),
    "1.04#8": ("sad", -0.02),
    "1.04#9": ("sad", -0.02),
    "1.04#10": ("sad", -0.02),
    "1.06#12": ("sad", -0.02),
    "1.07#4": ("sad", -0.03),
    "1.07#5": ("sad", -0.03),
    "1.07#6": ("fearful", -0.02),
    # Hồi 2: leo thang 1974-1981 và chữ ký đêm không trăng
    "2.02#3": ("fearful", -0.02),
    "2.02#4": ("fearful", -0.03),
    "2.02#5": ("sad", -0.02),
    "2.02#6": ("sad", -0.03),
    "2.02#9": ("sad", -0.02),
    "2.02#10": ("sad", -0.02),
    "2.02#11": ("sad", -0.02),
    "2.02#12": ("sad", -0.02),
    "2.02#13": ("sad", -0.02),
    "2.04#5": ("sad", -0.02),
    "2.04#9": ("fearful", -0.02),
    "2.07#5": ("fearful", -0.02),
    "2.07#10": ("sad", -0.02),
    # Hồi 3: thư nặc danh, khám xét nhà Pacciani, bản đồ hành vi
    "3.02#2": ("sad", -0.02),
    "3.02#11": ("sad", -0.02),
    "3.02#13": ("sad", -0.02),
    "3.02#15": ("sad", -0.03),
    "3.04#3": ("fearful", -0.02),
    "3.04#5": ("sad", -0.02),
    "3.04#9": ("sad", -0.03),
    "3.04#15": ("sad", -0.03),
    "3.04#16": ("sad", -0.02),
    "3.05#13": ("sad", -0.02),
    "3.05#14": ("sad", -0.02),
    "3.05#15": ("sad", -0.03),
    # Hồi 4: lật án 1994, lời thú tội của Lotti, kết án 2000
    "4.02#2": ("surprised", -0.02),
    "4.02#3": ("sad", -0.02),
    "4.02#5": ("surprised", -0.02),
    "4.02#10": ("sad", -0.02),
    "4.02#15": ("sad", -0.03),
    "4.02#16": ("sad", -0.02),
    "4.04#1": ("fearful", -0.02),
    "4.04#2": ("fearful", -0.02),
    "4.04#3": ("fearful", -0.03),
    "4.04#4": ("fearful", -0.03),
    "4.04#5": ("fearful", -0.03),
    "4.04#6": ("sad", -0.03),
    "4.04#7": ("sad", -0.03),
    "4.04#8": ("sad", -0.03),
    "4.04#9": ("sad", -0.03),
    "4.04#10": ("sad", -0.02),
    "4.04#11": ("sad", -0.02),
    "4.05#12": ("sad", -0.02),
    "4.05#13": ("sad", -0.03),
    "4.05#14": ("sad", -0.03),
    "4.06#4": ("sad", -0.02),
    # Hồi 5: bài học cảnh báo đỏ sinh tồn
    "5.02#3": ("sad", -0.02),
    "5.02#4": ("sad", -0.02),
    "5.02#5": ("sad", -0.03),
    "5.02#6": ("sad", -0.03),
    "5.02#9": ("sad", -0.02),
}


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
        pause_after[sid] = pause_for(SCRIPT, el_idx, s_idx, n_sent, role, s["text"])

total_sents = len(acting)
print(f"Tổng số câu thoại: {total_sents}")
print(f"Số câu có nhịp nghỉ pause_after: {len(pause_after)} / {total_sents} ({len(pause_after)/total_sents:.1%})")

output_data = {
    "_meta": {
        "episode": "36",
        "description": f"Acting & Pause parameters for Tap 36{LANG_SUFFIX}",
        "total_sentences": total_sents,
        "pause_count": len(pause_after),
    },
    "_pause_after": pause_after,
}
output_data.update(acting)

out_file = WORK / f"acting_tap36{LANG_SUFFIX}.json"
out_file.write_text(json.dumps(output_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Đã xuất file diễn xuất: {out_file}")
