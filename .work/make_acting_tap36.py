#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate .work/acting_tap36{,_EN,_JA}.json — Acting & pauses for Episode 36.

EPISODE 36 = "QUÁI VẬT FLORENCE" (Tuscany, 1968-1985) — 237 câu.
Script chuẩn: 01_KICH_BAN/Ho_So_Toi_Pham/Tap36/kichban_tap36_19112026.md (VI)
               .../Tap36_EN/kichban_tap36_EN.md · .../Tap36_JA/kichban_tap36_JA.md
(Đổi số tập 23/11/2026: kịch bản cũ của ô Tap 36 là Kip Kinkel, nay là Tập 44;
 bản acting cũ theo Kinkel đã lưu .work/_cu/make_acting_tap36_kinkel_<ts>/.)

Luật: G1-G8, G10 (voice role), G13 (đổi giọng = 4 lớp đo), A13 (nhịp nghỉ),
      tiêu chuẩn A4.3b — `qc_pause_gate.py --pre` phải ĐẠT cho cả 3 ngôn ngữ.

- Vai phụ: N1 = element 1.07 (thân nhân nạn nhân trẻ) · N2 = element 4.04 (Lotti).
- Cảm xúc chỉ trong 4 giá trị an toàn: neutral · sad · fearful · surprised.
- Tốc độ: lệch so với gốc trong −0,06 … +0,02 (G4).
- `_pause_after`: trung vị ≥ 0,60 s và ≤ 25 % câu có nghỉ < 0,40 s (A13).
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

EP = "36"
SCRIPTS = {
    "": WORK / "script_tap36.json",
    "_EN": WORK / "script_tap36_EN.json",
    "_JA": WORK / "script_tap36_JA.json",
}

# element -> vai phụ (khớp edition.EPISODES["36"]["n_element"])
N_ELEMENT = {"1.07": "N1", "4.04": "N2"}

# cảm xúc mặc định theo (hồi, vai)
ACT_MOOD = {
    ("1", "H"): ("neutral", 0.0),
    ("1", "D"): ("neutral", 0.0),
    ("1", "C"): ("neutral", 0.0),
    ("1", "N1"): ("sad", -0.02),
    ("2", "H"): ("neutral", 0.0),
    ("2", "D"): ("neutral", 0.0),
    ("2", "C"): ("neutral", 0.0),
    ("3", "H"): ("neutral", 0.0),
    ("3", "D"): ("neutral", 0.0),
    ("3", "C"): ("neutral", 0.0),
    ("4", "H"): ("neutral", 0.0),
    ("4", "D"): ("neutral", 0.0),
    ("4", "C"): ("neutral", 0.0),
    ("4", "N2"): ("sad", -0.03),
    ("5", "H"): ("neutral", 0.0),
    ("5", "C"): ("neutral", 0.0),
    ("5", "D"): ("neutral", 0.0),
}

BASE_DELTA = {"H": -0.02, "D": -0.02, "C": -0.02, "N1": -0.02, "N2": -0.02}

# Cảm xúc + nghỉ riêng cho từng câu — chọn theo NỘI DUNG kịch bản Florence.
SPECIAL_EMOTIONS = {
    # Hồi 1 — bối cảnh Tuscany, đêm 21/8/1968 tại Signa
    "1.02#2": ("sad", -0.02),      # bóng ma đen tối phủ trên bức tranh ngập nắng
    "1.02#8": ("neutral", 0.0),    # "Điểm mù xã hội"
    "1.02#13": ("fearful", -0.02), # cặp mắt săn mồi đã kiên nhẫn chờ sẵn
    "1.02#14": ("sad", -0.03),     # cơn ác mộng kinh hoàng nhất bắt đầu
    "1.04#3": ("fearful", -0.02),  # bóng ma bóng đêm xuất hiện
    "1.04#5": ("fearful", -0.03),  # phát đạn xé toạc màn đêm
    "1.04#6": ("sad", -0.03),      # bé trai sáu tuổi ngủ say không hay biết
    "1.04#8": ("sad", -0.02),      # cảnh tang thương rúng động cả vùng quê
    "1.04#10": ("sad", -0.02),
    "1.06#7": ("sad", -0.02),      # đứa trẻ hướng nghi ngờ về người cha
    "1.06#9": ("neutral", 0.0),
    "1.06#13": ("neutral", 0.0),   # chờ một thời cơ khác để gieo rắc kinh hoàng
    "1.07#1": ("sad", -0.02),
    "1.07#4": ("sad", -0.03),      # gia đình rơi vào vực thẳm không đáy
    "1.07#5": ("sad", -0.03),
    "1.07#6": ("fearful", -0.02),
    "1.08#6": ("neutral", 0.0),
    "1.08#13": ("neutral", 0.0),
    # Hồi 2 — đối chiếu đạn đạo, cơ chế chia ngăn nhận thức
    "2.04#5": ("neutral", 0.0),
    "2.04#7": ("neutral", 0.0),
    "2.04#8": ("neutral", 0.0),
    "2.07#5": ("neutral", 0.0),    # chiếc mặt nạ bình thường bị tháo bỏ
    "2.07#8": ("neutral", 0.0),
    # Hồi 3 — rừng Scopeti 1985, căn nhà Pacciani, hồ sơ FBI 1989
    "3.02#2": ("neutral", 0.0),    # bức thư nặc danh ngạo mạn
    "3.02#10": ("sad", -0.03),     # hiện trường Scopeti
    "3.02#12": ("sad", -0.03),
    "3.02#13": ("neutral", 0.0),
    "3.04#5": ("neutral", 0.0),    # vỏ đạn 22 Long Rifle đào được
    "3.04#9": ("neutral", 0.0),
    "3.04#13": ("neutral", 0.0),
    "3.05#13": ("neutral", 0.0),
    "3.05#17": ("neutral", 0.0),
    # Hồi 4 — bản án 1994, tha bổng 1996, lời khai Lotti, phán quyết 2000
    "4.02#1": ("neutral", 0.0),
    "4.02#2": ("neutral", 0.0),
    "4.02#3": ("sad", -0.02),
    "4.02#5": ("sad", -0.03),
    "4.02#6": ("sad", -0.02),
    "4.02#15": ("neutral", 0.0),
    "4.02#16": ("neutral", 0.0),
    "4.02#17": ("neutral", 0.0),
    "4.04#1": ("sad", -0.03),
    "4.04#2": ("sad", -0.02),
    "4.04#3": ("sad", -0.03),
    "4.04#4": ("fearful", -0.03),
    "4.04#5": ("sad", -0.03),
    "4.04#6": ("sad", -0.03),
    "4.04#7": ("sad", -0.02),
    "4.04#8": ("sad", -0.03),
    "4.04#9": ("sad", -0.03),
    "4.04#10": ("sad", -0.03),
    "4.04#11": ("sad", -0.03),
    "4.05#12": ("sad", -0.02),
    "4.05#14": ("neutral", 0.0),
    "4.06#4": ("neutral", 0.0),
    "4.06#7": ("sad", -0.02),
    "4.06#9": ("neutral", 0.0),
    # Hồi 5 — dư chấn, 3 bài học sinh tồn, lời chào
    "5.02#2": ("sad", -0.02),
    "5.02#3": ("sad", -0.03),
    "5.02#4": ("sad", -0.03),
    "5.02#5": ("sad", -0.03),
    "5.02#6": ("sad", -0.03),
    "5.02#9": ("sad", -0.03),
    "5.02#10": ("sad", -0.02),
    "5.03#2": ("neutral", 0.0),
    "5.03#6": ("neutral", 0.0),
    "5.04#4": ("sad", -0.03),
    "5.04#6": ("neutral", 0.0),
}


def pause_for(script, el_idx, s_idx, n_sent, role, text):
    """Nhịp nghỉ sau câu (A13): trung vị ≥ 0,60 s, ≤ 25 % câu có nghỉ < 0,40 s."""
    t_clean = text.rstrip("”\" ").strip()
    if s_idx == n_sent - 1:                       # câu cuối lượt nói
        next_role = None
        for j in range(el_idx + 1, len(script)):
            if script[j].get("kind") == "LOI":
                next_role = N_ELEMENT.get(script[j]["id"], script[j]["role"])
                break
        return 0.8 if (next_role and next_role != role) else 0.6
    if t_clean.endswith("?"):
        return 0.7
    if len(text.split()) >= 25:
        return 0.5
    if t_clean.startswith(("Thứ nhất", "Thứ hai", "Thứ ba", "Thứ tư")):
        return 0.7
    return 0.6


def build(lang_suffix):
    path = SCRIPTS[lang_suffix]
    if not path.exists():
        raise SystemExit("thieu script: {}".format(path))
    script = json.loads(path.read_text(encoding="utf-8"))
    acting, pause_after = {}, {}
    for el_idx, el in enumerate(script):
        if el.get("kind") != "LOI":
            continue
        act_str = str(el["act"])
        role = N_ELEMENT.get(el["id"], el["role"])
        sents = el.get("sentences") or []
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
            pause_after[sid] = pause_for(script, el_idx, s_idx, n_sent, role, s["text"])
    out = {
        "_meta": {
            "episode": EP,
            "description": "Acting & pause parameters — Tap 36 (Quái Vật Florence, {} câu)".format(len(acting)),
            "total_sentences": len(acting),
            "pause_count": len(pause_after),
            "lang_suffix": lang_suffix or "_vi",
        },
        "_pause_after": pause_after,
    }
    out.update(acting)
    dst = WORK / ("acting_tap{}{}.json".format(EP, lang_suffix))
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return dst, len(acting), len(pause_after)


if __name__ == "__main__":
    for suf in ("", "_EN", "_JA"):
        dst, n, p = build(suf)
        print("{} -> {} cau · {} muc nghỉ ({:.0%})".format(dst.name, n, p, p / n))
