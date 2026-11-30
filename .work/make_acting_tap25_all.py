#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh .work/acting_tap25.json + _EN + _JA — diễn xuất & nhịp nghỉ Tập 25.

Tập 25 — hồ sơ Lê Văn Luyện (cướp tiệm vàng Ngọc Bích, Phố Sàn, Bắc Giang, 8/2011).
240 câu · 5 vai: H (dẫn chuyện), D (điều tra viên), C (chuyên gia), N1 (nữ trung niên 1.07),
N2 (nam trung niên 4.09).

Luật áp dụng:
- G3 : chỉ 4 cảm xúc an toàn — neutral · sad · fearful · surprised.
- G4 : lệch tốc độ chỉ trong −0,06 … +0,02.
- G5 : pitch LUÔN = 0.
- A13: mỗi ngôn ngữ MỘT file diễn xuất riêng có `_pause_after` (0,3–0,9 s).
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
N_ELEMENT = {"1.07": "N1", "4.09": "N2"}

# ---------------------------------------------------------------- cảm xúc mặc định theo element
# (element, vai) -> (emotion, lệch tốc độ)
ELEMENT_MOOD = {
    ("1.02", "H"): ("neutral", 0.00),
    ("1.04", "H"): ("neutral", 0.00),
    ("1.06", "H"): ("neutral", 0.00),
    ("1.07", "N1"): ("sad", -0.02),
    ("1.09", "H"): ("neutral", 0.00),
    ("1.10", "D"): ("neutral", 0.00),
    ("1.11", "H"): ("neutral", 0.00),
    ("2.02", "H"): ("neutral", 0.02),      # tiết tấu nhanh, kịch tính
    ("2.04", "H"): ("neutral", 0.00),
    ("2.06", "D"): ("neutral", 0.00),
    ("2.08", "H"): ("neutral", 0.00),
    ("2.09", "D"): ("neutral", 0.00),
    ("2.10", "H"): ("neutral", 0.00),
    ("3.02", "H"): ("neutral", -0.02),     # dẫn nhập chuyên môn, chậm rãi
    ("3.03", "C"): ("neutral", 0.00),
    ("3.04", "H"): ("neutral", 0.00),
    ("3.05", "C"): ("neutral", 0.00),
    ("3.06", "H"): ("neutral", 0.00),
    ("3.07", "C"): ("neutral", 0.00),
    ("3.08", "H"): ("neutral", 0.00),
    ("4.02", "H"): ("neutral", 0.00),
    ("4.04", "H"): ("neutral", 0.00),
    ("4.06", "D"): ("neutral", 0.00),
    ("4.08", "H"): ("neutral", 0.00),
    ("4.09", "N2"): ("sad", -0.02),        # nghiêm nghị, trăn trở, sâu lắng
    ("4.10", "D"): ("neutral", 0.00),
    ("4.11", "C"): ("neutral", 0.00),
    ("4.12", "H"): ("neutral", 0.00),
    ("5.02", "H"): ("neutral", -0.02),     # suy ngẫm, triết lý
    ("5.03", "D"): ("neutral", 0.00),
    ("5.04", "C"): ("neutral", 0.00),
    ("5.05", "H"): ("neutral", 0.00),
}

# ---------------------------------------------------------------- ghi đè từng câu (G3)
SPECIAL_EMOTIONS = {
    # Hồi 1 — bối cảnh vụ án, khoảnh khắc phát hiện
    "1.02#7": ("sad", -0.02),
    "1.02#8": ("sad", -0.02),
    "1.04#6": ("fearful", -0.02),
    "1.04#8": ("sad", -0.02),
    "1.04#9": ("sad", -0.02),
    "1.06#6": ("sad", -0.02),
    "1.07#3": ("sad", -0.02),
    "1.07#5": ("fearful", -0.02),
    "1.09#10": ("fearful", -0.02),
    "1.09#12": ("sad", -0.02),
    "1.11#5": ("sad", -0.02),
    # Hồi 2 — truy lùng, vượt biên
    "2.02#5": ("surprised", 0.00),
    "2.04#7": ("fearful", -0.02),
    "2.04#8": ("fearful", -0.02),
    "2.06#4": ("surprised", 0.00),
    "2.08#5": ("surprised", 0.00),
    "2.08#6": ("fearful", -0.02),
    "2.09#5": ("fearful", -0.02),
    "2.09#6": ("sad", -0.02),
    "2.10#11": ("sad", -0.02),
    # Hồi 3 — giải mã tâm lý
    "3.03#7": ("sad", -0.02),
    "3.04#3": ("sad", -0.02),
    "3.04#4": ("fearful", -0.02),
    "3.05#8": ("sad", -0.02),
    "3.07#16": ("sad", -0.02),
    "3.07#17": ("sad", -0.02),
    "3.08#7": ("sad", -0.02),
    # Hồi 4 — phiên tòa
    "4.02#5": ("sad", -0.02),
    "4.02#6": ("sad", -0.02),
    "4.04#5": ("sad", -0.02),
    "4.08#3": ("sad", -0.02),
    "4.08#5": ("sad", -0.02),
    "4.09#1": ("sad", -0.02),
    "4.09#5": ("sad", -0.02),
    "4.09#8": ("sad", -0.02),
    "4.11#7": ("sad", -0.02),
    "4.12#4": ("sad", -0.02),
    # Hồi 5 — đúc kết
    "5.02#6": ("sad", -0.02),
    "5.02#7": ("sad", -0.02),
    "5.04#7": ("fearful", -0.02),
    "5.04#8": ("sad", -0.02),
    "5.05#16": ("sad", -0.02),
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
    pauses = {}
    for i, sid in enumerate(ids):
        if sid in heavy:
            pauses[sid] = PAUSE_HEAVY
        elif sid in last_of_element:
            pauses[sid] = PAUSE_END
        else:
            # câu hỏi (text kết thúc bằng dấu hỏi) → nghỉ dài hơn
            txt = ""
            for el in script:
                if el["kind"] != "LOI":
                    continue
                for s in el["sentences"]:
                    if s["id"] == sid:
                        txt = s["text"]
            pauses[sid] = PAUSE_Q if txt.rstrip("”\" '").endswith("?") else (
                PAUSE_MID if i % 2 == 0 else PAUSE_MID_ALT)
    return pauses


def build_entries(script, pauses):
    """{mã câu: {emotion, speed, pitch, text}} theo luật G3–G5."""
    out = {}
    for el in script:
        if el["kind"] != "LOI":
            continue
        act = el["id"].split(".")[0]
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
            "description": f"Diễn xuất & nhịp nghỉ Tập 25 ({lang}) — {len(entries)} câu",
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
    vi = load("script_tap25.json")
    en = load("script_tap25_EN.json")
    ja = load("script_tap25_JA.json")

    ids = {l: sentence_ids(s) for l, s in (("vi", vi), ("en", en), ("ja", ja))}
    if not (ids["vi"] == ids["en"] == ids["ja"]):
        print("!! BA KỊCH BẢN KHÔNG CÙNG MÃ CÂU — DỪNG")
        for l in ids:
            print(f"   {l}: {len(ids[l])} câu")
        sys.exit(1)
    print(f"Kịch bản đồng bộ 3 ngôn ngữ: {len(ids['vi'])} câu, cùng thứ tự.")

    pauses_vi = build_pauses(vi)
    entries_vi = build_entries(vi, pauses_vi)

    # EN / JA: cùng bản cảm xúc + nhịp nghỉ theo mã câu (L4: không đổi diễn xuất
    # giữa các bản ngôn ngữ), chỉ khác text đọc. Mỗi ngôn ngữ một file riêng (A13).
    n, p = write_file(WORK / "acting_tap25.json", entries_vi, pauses_vi, "25", "vi")
    print(f"acting_tap25.json      : {n} câu · {p} khoảng nghỉ")
    for lang, script, name in (("en", en, "acting_tap25_EN.json"), ("ja", ja, "acting_tap25_JA.json")):
        entries = {}
        for el in script:
            if el["kind"] != "LOI":
                continue
            for s in el["sentences"]:
                sid = s["id"]
                base = dict(entries_vi.get(sid, {"emotion": "neutral", "speed": -0.02, "pitch": 0}))
                base["text"] = s["text"]
                entries[sid] = base
        n, p = write_file(WORK / name, entries, pauses_vi, "25_" + lang.upper(), lang)
        print(f"{name:<22}: {n} câu · {p} khoảng nghỉ")


if __name__ == "__main__":
    main()
