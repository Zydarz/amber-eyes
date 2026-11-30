#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh .work/acting_tap30.json + _EN + _JA — diễn xuất & nhịp nghỉ Tập 30.

Tập 30 — hồ sơ Nguyễn Đức Nghĩa (vụ án chung cư G4 Trung Hòa, Hà Nội, 5–17/5/2010).
240 câu · 5 vai: H (dẫn chuyện), D (điều tra viên), C (chuyên gia),
N1 (cư dân chung cư G4 — element 1.04 và 5.04), N2 (Hoàng Thị Yến — element 4.04).

Luật áp dụng:
- G3 : chỉ 4 cảm xúc an toàn — neutral · sad · fearful · surprised.
- G4 : lệch tốc độ chỉ trong −0,06 … +0,02.
- G5 : pitch LUÔN = 0.
- G14: vai phụ theo kịch bản — xem .work/set_voice_t30.py.
- A13: mỗi ngôn ngữ MỘT file diễn xuất riêng có `_pause_after`.
        qc_pause_gate.py --pre đo trước khi trộn; sau trộn đo trung vị nghỉ ≥ 0,60 s
        và tỉ lệ nghỉ < 0,40 s ≤ 25 %.
- A13: mã câu trong `_pause_after` phải tồn tại trong script của ĐÚNG ngôn ngữ (0 mã lạ).

LỊCH SỬ (26/11/2026): bảng cảm xúc dưới đây kế thừa từ `.work/make_acting_tap34.py`
— tập này trước đây được chuẩn bị dưới số 34 (script_tap34.json trùng byte-for-byte
với script_tap30.json) rồi được đánh số lại là 30. Chỉ đổi: tên file, cách tính
`_pause_after` (theo bộ quy tắc A13 đã dùng & đã đạt ở Tập 28–29) và định dạng file
(đặt `_pause_after` ở cấp gốc + `_meta`, đúng chuẩn file diễn xuất mà
`qc_pause_gate.py` và `tts_sentences.plan_items()` đọc).

Cấu hình tập nằm trong EPISODES của .work/edition.py (L8); script này chỉ đọc kịch bản
và ghi file diễn xuất, không sinh audio.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# ---------------------------------------------------------------- vai (n_element trong edition.py)
N_ELEMENT = {"1.04": "N1", "4.04": "N2", "5.04": "N1"}

# ---------------------------------------------------------------- cảm xúc mặc định theo element
# (element, vai) -> (emotion, lệch tốc độ). Kế thừa từ ACT_MOOD của make_acting_tap34.py
# (lệch tốc độ cuối = BASE_DELTA −0,02 + lệch ở bảng này).
BASE_DELTA = {"H": -0.02, "D": -0.02, "C": -0.02, "N1": -0.02, "N2": -0.02}

ELEMENT_MOOD = {
    ("1.02", "H"): ("neutral", 0.00),
    ("1.03", "D"): ("neutral", 0.00),
    ("1.04", "N1"): ("sad", -0.02),     # cư dân G4 bàng hoàng, run rẩy
    ("1.05", "C"): ("neutral", 0.00),
    ("2.02", "H"): ("neutral", 0.00),
    ("2.03", "D"): ("neutral", 0.00),
    ("2.04", "C"): ("neutral", 0.00),
    ("3.02", "H"): ("neutral", 0.00),
    ("3.03", "D"): ("neutral", 0.00),
    ("3.04", "C"): ("neutral", 0.00),
    ("3.05", "D"): ("neutral", 0.00),
    ("4.02", "H"): ("neutral", 0.00),
    ("4.03", "D"): ("neutral", 0.00),
    ("4.04", "N2"): ("sad", -0.03),     # Hoàng Thị Yến — giằng xé tội lỗi
    ("4.05", "C"): ("neutral", 0.00),
    ("4.06", "H"): ("neutral", 0.00),
    ("4.07", "C"): ("neutral", 0.00),
    ("5.02", "H"): ("neutral", 0.00),
    ("5.03", "D"): ("neutral", 0.00),
    ("5.04", "N1"): ("sad", -0.02),     # cư dân G4 — suy tư về sự thức tỉnh
    ("5.05", "C"): ("neutral", 0.00),
    ("5.06", "H"): ("neutral", 0.00),
}

# ---------------------------------------------------------------- ghi đè từng câu (G3)
SPECIAL_EMOTIONS = {
    # Hồi 1 — án mạng tầng thượng G4: mất tích, hiện trường, cư dân hoảng loạn
    "1.02#5": ("fearful", -0.02),
    "1.02#10": ("fearful", -0.02),
    "1.03#4": ("fearful", -0.02),
    "1.04#1": ("fearful", -0.02),
    "1.04#4": ("fearful", -0.03),
    "1.04#5": ("fearful", -0.03),
    "1.05#4": ("neutral", 0.00),
    # Hồi 2 — vỏ bọc thư sinh, nợ nần, phân ngăn tâm trí
    "2.02#6": ("sad", -0.02),
    "2.02#9": ("fearful", -0.02),
    "2.03#5": ("fearful", -0.02),
    "2.04#5": ("fearful", -0.02),
    "2.04#6": ("neutral", 0.00),
    # Hồi 3 — thẩm vấn Thái Nguyên, sụp đổ bản ngã
    "3.02#3": ("neutral", -0.02),
    "3.02#6": ("fearful", -0.02),
    "3.03#6": ("neutral", 0.00),
    "3.04#3": ("fearful", -0.02),
    "3.05#5": ("neutral", 0.00),
    # Hồi 4 — phiên tòa: lời khai của Hoàng Thị Yến, bản án sơ thẩm, bi kịch hai người cha
    "4.02#5": ("sad", -0.02),
    "4.03#5": ("sad", -0.03),
    "4.03#6": ("sad", -0.03),
    "4.04#1": ("sad", -0.03),
    "4.04#4": ("fearful", -0.03),
    "4.04#5": ("sad", -0.03),
    "4.05#2": ("fearful", -0.02),
    "4.06#5": ("sad", -0.03),
    "4.07#5": ("sad", -0.02),
    # Hồi 5 — bản án tối hậu, tha thứ, cảnh báo đỏ
    "5.02#5": ("neutral", 0.00),
    "5.03#4": ("neutral", 0.00),
    "5.04#2": ("sad", -0.02),
    "5.04#5": ("sad", -0.02),
    "5.05#4": ("neutral", 0.00),
    "5.06#3": ("neutral", 0.00),
}

# ---------------------------------------------------------------- nhịp nghỉ (A13)
# Bảng dùng chung cho 3 ngôn ngữ: mỗi câu đều có khoảng nghỉ 0,45–0,9 s để
# khoảng nghỉ thực tế (pause + GAP_SENT 0,35 s) luôn ≥ 0,80 s ⇒ trung vị ≥ 0,60 s
# và 0 % nghỉ < 0,40 s (ngưỡng A13). Câu cuối mỗi element: 0,8 s (chuyển ý).
PAUSE_HEAVY = 0.9      # câu nặng nề / hé lộ
PAUSE_END = 0.8        # câu cuối element
PAUSE_Q = 0.7          # câu hỏi
PAUSE_MID = 0.5        # câu thường trong lượt nói
PAUSE_MID_ALT = 0.45   # câu thường xen kẽ


def load(script_name):
    p = WORK / script_name
    if not p.exists():
        raise FileNotFoundError(f"Thiếu kịch bản {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def sentence_ids(script):
    ids = []
    for el in script:
        if el["kind"] != "LOI":
            continue
        for s in el["sentences"]:
            ids.append(s["id"])
    return ids


def build_pauses(script):
    """Khoảng nghỉ sau mỗi câu (A13): 0,45–0,9 s, 100 % câu — an toàn cho cổng sau trộn."""
    ids = sentence_ids(script)
    last_of_element = set()
    for el in script:
        if el["kind"] == "LOI" and el["sentences"]:
            last_of_element.add(el["sentences"][-1]["id"])

    heavy = set(SPECIAL_EMOTIONS)
    text_of = {}
    for el in script:
        if el["kind"] != "LOI":
            continue
        for s in el["sentences"]:
            text_of[s["id"]] = s["text"]

    pauses = {}
    for i, sid in enumerate(ids):
        if sid in heavy:
            pauses[sid] = PAUSE_HEAVY
        elif sid in last_of_element:
            pauses[sid] = PAUSE_END
        else:
            txt = text_of.get(sid, "")
            pauses[sid] = PAUSE_Q if txt.rstrip("”\" '").endswith("?") else (
                PAUSE_MID if i % 2 == 0 else PAUSE_MID_ALT)
    return pauses


def build_entries(script, pauses):
    """{mã câu: {emotion, speed, pitch, text}} theo luật G3–G5."""
    out = {}
    for el in script:
        if el["kind"] != "LOI":
            continue
        role = N_ELEMENT.get(el["id"], el["role"])
        mood_def, spd_def = ELEMENT_MOOD.get((el["id"], role), ("neutral", 0.00))
        for s in el["sentences"]:
            sid = s["id"]
            mood, tweak = SPECIAL_EMOTIONS.get(sid, (mood_def, spd_def))
            # lệch tốc độ cuối = BASE_DELTA + tweak, ghim trong −0,06 … +0,02 (G4)
            speed = round(max(-0.06, min(0.02, BASE_DELTA.get(role, -0.02) + tweak)), 3)
            out[sid] = {"emotion": mood, "speed": speed, "pitch": 0, "text": s["text"]}
    return out


def write_file(path, entries, pauses, tag, lang):
    data = {
        "_meta": {
            "episode": tag,
            "lang": lang,
            "description": f"Diễn xuất & nhịp nghỉ Tập 30 ({lang}) — {len(entries)} câu",
            "total_sentences": len(entries),
            "pause_count": len(pauses),
            "rules": "G3 (4 cảm xúc an toàn) · G4 (lệch tốc độ −0,06…+0,02) · G5 (pitch = 0) · A13 (file _pause_after riêng cho từng ngôn ngữ)",
        },
        "_pause_after": pauses,
    }
    data.update(entries)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(entries), len(pauses)


def main():
    vi = load("script_tap30.json")
    en = load("script_tap30_EN.json")
    ja = load("script_tap30_JA.json")

    ids = {l: sentence_ids(s) for l, s in (("vi", vi), ("en", en), ("ja", ja))}
    if not (ids["vi"] == ids["en"] == ids["ja"]):
        print("!! BA KỊCH BẢN KHÔNG CÙNG MÃ CÂU — DỪNG")
        for l in ids:
            print(f"   {l}: {len(ids[l])} câu")
        sys.exit(1)
    print(f"Kịch bản đồng bộ 3 ngôn ngữ: {len(ids['vi'])} câu, cùng thứ tự.")

    unknown = sorted(set(SPECIAL_EMOTIONS) - set(ids["vi"]))
    if unknown:
        print(f"!! Mã câu lạ trong SPECIAL_EMOTIONS: {unknown}")
        sys.exit(1)
    print(f"Sentence đặc biệt: {len(SPECIAL_EMOTIONS)} câu — tất cả tồn tại trong kịch bản.")

    pauses_vi = build_pauses(vi)
    entries_vi = build_entries(vi, pauses_vi)

    # EN / JA: cùng bản cảm xúc + nhịp nghỉ theo mã câu (L4: không đổi diễn xuất
    # giữa các bản ngôn ngữ), chỉ khác text đọc. Mỗi ngôn ngữ một file riêng (A13).
    n, p = write_file(WORK / "acting_tap30.json", entries_vi, pauses_vi, "30", "vi")
    print(f"acting_tap30.json      : {n} câu · {p} khoảng nghỉ")
    for lang, script, name in (("en", en, "acting_tap30_EN.json"), ("ja", ja, "acting_tap30_JA.json")):
        entries = {}
        for el in script:
            if el["kind"] != "LOI":
                continue
            for s in el["sentences"]:
                sid = s["id"]
                base = dict(entries_vi.get(sid, {"emotion": "neutral", "speed": -0.02, "pitch": 0}))
                base["text"] = s["text"]
                entries[sid] = base
        n, p = write_file(WORK / name, entries, pauses_vi, "30_" + lang.upper(), lang)
        print(f"{name:<22}: {n} câu · {p} khoảng nghỉ")


if __name__ == "__main__":
    main()
