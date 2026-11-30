#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh .work/acting_tap29.json + _EN + _JA — diễn xuất & nhịp nghỉ Tập 29.

Tập 29 — hồ sơ Jeffrey Dahmer (căn hộ 213, Oxford Apartments, Milwaukee, 7/1991;
phiên thẩm vấn 60 giờ của Thám tử Patrick Kennedy; phiên tòa Milwaukee 1/1992).
240 câu · 5 vai: H (dẫn chuyện), D (điều tra viên), C (chuyên gia),
N1 (Tracy Edwards — nam thanh niên, element 1.07), N2 (đại diện thân nhân nạn nhân
— nữ trung niên, element 4.07).

Luật áp dụng:
- G3 : chỉ 4 cảm xúc an toàn — neutral · sad · fearful · surprised.
- G4 : lệch tốc độ chỉ trong −0,06 … +0,02.
- G5 : pitch LUÔN = 0.
- G14: vai phụ theo kịch bản (N1 nam trẻ, N2 nữ trung niên) — xem .work/set_voice_t29.py.
- A13: mỗi ngôn ngữ MỘT file diễn xuất riêng có `_pause_after` (0,45–0,9 s).
        qc_pause_gate.py --pre đo trước khi trộn; sau trộn đo trung vị nghỉ ≥ 0,60 s
        và tỉ lệ nghỉ < 0,40 s ≤ 25 %.
- A13: mã câu trong `_pause_after` phải tồn tại trong script của ĐÚNG ngôn ngữ (0 mã lạ).

Cấu hình tập nằm trong EPISODES của .work/edition.py (L8); script này chỉ đọc kịch bản
và ghi file diễn xuất, không sinh audio.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# ---------------------------------------------------------------- vai (n_element trong edition.py)
N_ELEMENT = {"1.07": "N1", "4.07": "N2"}

# ---------------------------------------------------------------- cảm xúc mặc định theo element
# (element, vai) -> (emotion, lệch tốc độ)
ELEMENT_MOOD = {
    ("1.02", "H"): ("neutral", 0.00),    # mở đầu: đường phố Milwaukee giữa đêm
    ("1.04", "H"): ("neutral", 0.00),    # lời khai ban đầu của Edwards
    ("1.06", "H"): ("fearful", -0.02),  # bản năng sinh tồn, trốn chạy nghẹt thở
    ("1.07", "N1"): ("fearful", -0.02), # Tracy Edwards bàng hoàng, run rẩy
    ("1.09", "H"): ("neutral", 0.00),    # cảnh sát bước vào căn hộ 213
    ("1.10", "D"): ("neutral", 0.00),    # thám tử Patrick Kennedy
    ("1.11", "H"): ("neutral", 0.00),    # dư luận xã hội
    ("2.02", "H"): ("neutral", 0.00),    # phòng thẩm vấn đặc biệt
    ("2.04", "H"): ("neutral", 0.00),    # chiến thuật tâm lý nhân văn
    ("2.05", "D"): ("neutral", 0.00),
    ("2.06", "H"): ("sad", -0.02),       # vết nứt tình cảm thời thơ ấu
    ("2.07", "D"): ("neutral", 0.00),
    ("2.08", "H"): ("sad", -0.02),       # phân liệt tâm trí, cô đơn
    ("3.02", "H"): ("neutral", -0.02),   # dẫn nhập chuyên môn, chậm rãi
    ("3.03", "C"): ("neutral", 0.00),
    ("3.04", "H"): ("neutral", 0.00),
    ("3.05", "C"): ("neutral", 0.00),
    ("3.06", "H"): ("neutral", 0.00),
    ("3.07", "C"): ("neutral", 0.00),
    ("3.08", "H"): ("neutral", 0.00),
    ("4.02", "H"): ("neutral", 0.00),    # phiên tòa Milwaukee
    ("4.04", "H"): ("neutral", 0.00),    # đối đầu bào chữa ↔ công tố
    ("4.05", "D"): ("neutral", 0.00),
    ("4.06", "H"): ("sad", -0.02),       # khóc nghẹn trong phòng xử án
    ("4.07", "N2"): ("sad", -0.02),      # đau đớn, u uất, đòi công lý
    ("4.09", "D"): ("neutral", 0.00),
    ("4.10", "C"): ("neutral", 0.00),
    ("4.11", "H"): ("sad", -0.02),       # cái kết trong nhà tù
    ("5.02", "H"): ("neutral", -0.02),   # suy ngẫm, triết lý
    ("5.03", "D"): ("neutral", 0.00),
    ("5.04", "C"): ("neutral", 0.00),
    ("5.05", "H"): ("neutral", 0.00),
}

# ---------------------------------------------------------------- ghi đè từng câu (G3)
SPECIAL_EMOTIONS = {
    # Hồi 1 — đêm 22/7/1991: gọi cứu, căn hộ 213, khám phá hiện trường
    "1.02#3": ("fearful", -0.02),
    "1.02#6": ("fearful", -0.02),
    "1.02#8": ("fearful", -0.02),
    "1.02#9": ("fearful", -0.02),
    "1.04#6": ("fearful", -0.02),
    "1.04#7": ("fearful", -0.02),
    "1.04#8": ("fearful", -0.02),
    "1.04#10": ("sad", -0.02),
    "1.06#1": ("fearful", -0.02),
    "1.06#4": ("surprised", 0.00),
    "1.06#6": ("fearful", -0.02),
    "1.07#1": ("fearful", -0.02),
    "1.07#4": ("fearful", -0.02),
    "1.07#5": ("fearful", -0.02),
    "1.09#5": ("surprised", 0.00),
    "1.09#6": ("sad", -0.02),
    "1.09#8": ("sad", -0.02),
    "1.10#2": ("surprised", 0.00),
    "1.10#7": ("surprised", 0.00),
    "1.11#3": ("sad", -0.02),
    "1.11#6": ("sad", -0.02),
    # Hồi 2 — phòng thẩm vấn: 60 giờ thú tội, động cơ "không muốn bị bỏ rơi"
    "2.02#4": ("sad", -0.02),
    "2.04#5": ("surprised", 0.00),
    "2.04#7": ("sad", -0.02),
    "2.04#8": ("surprised", 0.00),
    "2.05#7": ("sad", -0.02),
    "2.06#2": ("sad", -0.02),
    "2.06#4": ("fearful", -0.02),
    "2.06#5": ("fearful", -0.02),
    "2.07#1": ("surprised", 0.00),
    "2.07#3": ("sad", -0.02),
    "2.08#1": ("sad", -0.02),
    "2.08#4": ("sad", -0.02),
    "2.08#5": ("sad", -0.02),
    "2.08#7": ("sad", -0.02),
    "2.08#9": ("sad", -0.02),
    "2.08#10": ("sad", -0.02),
    # Hồi 3 — giải mã tâm lý: chấn thương bỏ rơi, nghiện rượu, khách thể hóa
    "3.02#2": ("sad", -0.02),
    "3.02#5": ("sad", -0.02),
    "3.03#3": ("fearful", -0.02),
    "3.03#5": ("sad", -0.02),
    "3.03#8": ("sad", -0.02),
    "3.03#10": ("sad", -0.02),
    "3.03#12": ("sad", -0.02),
    "3.03#14": ("sad", -0.02),
    "3.04#3": ("sad", -0.02),
    "3.04#4": ("sad", -0.02),
    "3.05#2": ("sad", -0.02),
    "3.05#6": ("sad", -0.02),
    "3.05#10": ("sad", -0.02),
    "3.05#11": ("sad", -0.02),
    "3.05#15": ("sad", -0.02),
    "3.06#1": ("fearful", -0.02),
    "3.06#3": ("sad", -0.02),
    "3.07#4": ("fearful", -0.02),
    "3.07#5": ("sad", -0.02),
    "3.07#8": ("sad", -0.02),
    # Hồi 4 — phiên tòa Milwaukee: bào chữa ↔ công tố, khóc nghẹn, phán quyết
    "4.02#5": ("sad", -0.02),
    "4.02#6": ("sad", -0.02),
    "4.04#2": ("surprised", 0.00),
    "4.04#6": ("neutral", 0.00),
    "4.05#4": ("surprised", 0.00),
    "4.05#6": ("neutral", 0.00),
    "4.06#3": ("sad", -0.02),
    "4.06#4": ("sad", -0.02),
    "4.06#5": ("sad", -0.02),
    "4.07#1": ("sad", -0.02),
    "4.07#3": ("sad", -0.02),
    "4.07#4": ("sad", -0.02),
    "4.07#5": ("sad", -0.02),
    "4.07#6": ("sad", -0.02),
    "4.07#7": ("sad", -0.02),
    "4.07#8": ("sad", -0.02),
    "4.09#1": ("surprised", 0.00),
    "4.09#4": ("sad", -0.02),
    "4.09#5": ("sad", -0.02),
    "4.10#3": ("neutral", 0.00),
    "4.11#1": ("sad", -0.02),
    "4.11#3": ("sad", -0.02),
    # Hồi 5 — đúc kết: bài học cảnh tỉnh + 4 cảnh báo đỏ
    "5.02#2": ("sad", -0.02),
    "5.02#6": ("neutral", 0.00),
    "5.03#1": ("sad", -0.02),
    "5.03#3": ("sad", -0.02),
    "5.04#2": ("neutral", 0.00),
    "5.04#6": ("neutral", 0.00),
    "5.05#6": ("neutral", 0.00),
    "5.05#12": ("neutral", 0.00),
    "5.05#15": ("sad", -0.02),
    "5.05#16": ("sad", -0.02),
    "5.05#17": ("neutral", 0.00),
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
            # câu hỏi (text kết thúc bằng dấu hỏi) → nghỉ dài hơn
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
            speed = round(max(-0.06, min(0.02, tweak)), 3)
            out[sid] = {"emotion": mood, "speed": speed, "pitch": 0, "text": s["text"]}
    return out


def write_file(path, entries, pauses, tag, lang):
    data = {
        "_meta": {
            "episode": tag,
            "lang": lang,
            "description": f"Diễn xuất & nhịp nghỉ Tập 29 ({lang}) — {len(entries)} câu",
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
    vi = load("script_tap29.json")
    en = load("script_tap29_EN.json")
    ja = load("script_tap29_JA.json")

    ids = {l: sentence_ids(s) for l, s in (("vi", vi), ("en", en), ("ja", ja))}
    if not (ids["vi"] == ids["en"] == ids["ja"]):
        print("!! BA KỊCH BẢN KHÔNG CÙNG MÃ CÂU — DỪNG")
        for l in ids:
            print(f"   {l}: {len(ids[l])} câu")
        sys.exit(1)
    print(f"Kịch bản đồng bộ 3 ngôn ngữ: {len(ids['vi'])} câu, cùng thứ tự.")

    # mọi mã câu trong SPECIAL_EMOTIONS phải tồn tại — 0 mã lạ
    unknown = sorted(set(SPECIAL_EMOTIONS) - set(ids["vi"]))
    if unknown:
        print(f"!! Mã câu lạ trong SPECIAL_EMOTIONS: {unknown}")
        sys.exit(1)
    print(f"Sentence đặc biệt: {len(SPECIAL_EMOTIONS)} câu — tất cả tồn tại trong kịch bản.")

    pauses_vi = build_pauses(vi)
    entries_vi = build_entries(vi, pauses_vi)

    # EN / JA: cùng bản cảm xúc + nhịp nghỉ theo mã câu (L4: không đổi diễn xuất
    # giữa các bản ngôn ngữ), chỉ khác text đọc. Mỗi ngôn ngữ một file riêng (A13).
    n, p = write_file(WORK / "acting_tap29.json", entries_vi, pauses_vi, "29", "vi")
    print(f"acting_tap29.json      : {n} câu · {p} khoảng nghỉ")
    for lang, script, name in (("en", en, "acting_tap29_EN.json"), ("ja", ja, "acting_tap29_JA.json")):
        entries = {}
        for el in script:
            if el["kind"] != "LOI":
                continue
            for s in el["sentences"]:
                sid = s["id"]
                base = dict(entries_vi.get(sid, {"emotion": "neutral", "speed": -0.02, "pitch": 0}))
                base["text"] = s["text"]
                entries[sid] = base
        n, p = write_file(WORK / name, entries, pauses_vi, "29_" + lang.upper(), lang)
        print(f"{name:<22}: {n} câu · {p} khoảng nghỉ")


if __name__ == "__main__":
    main()
