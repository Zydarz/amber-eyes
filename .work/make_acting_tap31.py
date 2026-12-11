#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh .work/acting_tap31.json + _EN + _JA — diễn xuất & nhịp nghỉ Tập 31.

Tập 31 — hồ sơ Đoàn Văn Sáng (Lạng Sơn / Hưng Yên, 10 tháng im lặng 2025).
Bản VI + EN: 40 lượt nói · 5 vai (H dẫn chuyện · D điều tra viên · C chuyên gia
tâm lý · N1 dân vùng · N2 dân vùng thứ hai). Bản JA: 29 lượt nói · 4 vai
(H · D · N1 · N2 — bản JA KHÔNG có vai chuyên gia; xem báo cáo Tập 31).

Luật áp dụng:
- G3 : chỉ 4 cảm xúc an toàn — neutral · sad · fearful · surprised.
- G4 : lệch tốc độ chỉ trong −0,06 … +0,02.
- G5 : pitch LUÔN = 0.
- G14: vai phụ theo kịch bản — n_element trong .work/edition.py (EPISODES["31"]).
- A13: mỗi ngôn ngữ MỘT file diễn xuất riêng có `_pause_after`.
        qc_pause_gate.py --pre đo trước khi trộn; sau trộn đo trung vị nghỉ ≥ 0,60 s
        và tỉ lệ nghỉ < 0,40 s ≤ 25 %.
- A13: mã câu trong `_pause_after` phải tồn tại trong script của ĐÚNG ngôn ngữ (0 mã lạ).

LỊCH SỬ (09/12/2026): tạo mới cho Tập 31. Ba bản kịch bản KHÔNG có cùng mã câu
(VI 242 câu · EN 249 câu · JA 283 câu — JA là bản kể lại dài hơn, không có vai C),
nên file diễn xuất được dựng RIÊNG cho từng ngôn ngữ từ script của ngôn ngữ đó
(thay vì dùng chung bảng như make_acting_tap30.py).

Cấu hình tập nằm trong EPISODES của .work/edition.py (L8); script này chỉ đọc kịch bản
và ghi file diễn xuất, không sinh audio.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# ---------------------------------------------------------------- vai (n_element trong edition.py)
# VI/EN: N1 = element 1.07 · N2 = element 4.07.  JA: N1 = element 1.06 · N2 = element 4.07.
N_ELEMENT = {
    "vi": {"1.07": "N1", "4.07": "N2"},
    "en": {"1.07": "N1", "4.07": "N2"},
    "ja": {"1.06": "N1", "4.07": "N2"},
}

# ---------------------------------------------------------------- cảm xúc mặc định theo element
# (element, vai) -> (emotion, lệch tốc độ). Chỉ 4 cảm xúc an toàn (G3).
BASE_DELTA = {"H": -0.02, "D": -0.02, "C": -0.02, "N1": -0.02, "N2": -0.02}

# N1/N2 là hai "nhân vật minh họa" (người dân kể lại sự cố) — mô tả kịch bản:
#   VI 1.07 "giọng bàng hoàng" · VI 4.07 "giọng ngỡ ngàng"
#   JA 1.06 「驚愕した様子」 · JA 4.07 「呆然とした声」
# ⇒ cảm xúc "surprised" cho cả lượt nói.
ELEMENT_MOOD = {
    ("1.07", "N1"): ("surprised", 0.00),
    ("4.07", "N2"): ("surprised", 0.00),
    ("1.06", "N1"): ("surprised", 0.00),   # JA
}

# ---------------------------------------------------------------- ghi đè từng câu (G3)
# Chỉ dùng cho các mã câu CÓ THẬT trong kịch bản tương ứng; mã không tồn tại bị bỏ qua
# (in báo cáo) — không để "mã lạ" trong file diễn xuất.
SPECIAL_EMOTIONS = {
    # VI/EN — đoạn dân chúng bàng hoàng trước tin chính thức
    "1.07#1": ("surprised", -0.02),
    "1.07#4": ("sad", -0.03),
    "1.07#5": ("sad", -0.03),
    "1.08#6": ("sad", -0.02),
    # VI/EN — sụp đổ bản ngã khi bị bắt (4.07 = người dân kể lại buổi chiều phong tỏa)
    "4.07#1": ("surprised", -0.02),
    "4.07#2": ("surprised", -0.02),
    "4.07#3": ("sad", -0.03),
    "4.08#4": ("fearful", -0.02),
    "4.08#6": ("sad", -0.03),
    "4.08#8": ("sad", -0.03),
    # VI/EN — hồi 5: giá của sự im lặng + lời nhắc an toàn
    "5.02#4": ("sad", -0.03),
    "5.02#5": ("sad", -0.03),
    "5.06#9": ("sad", -0.02),
    # JA — mã câu riêng của bản JA
    "1.06#1": ("surprised", -0.02),
    "1.06#5": ("sad", -0.03),
    "4.07#1": ("surprised", -0.02),
    "4.07#6": ("sad", -0.03),
    "5.04#8": ("sad", -0.02),
}

# ---------------------------------------------------------------- nhịp nghỉ (A13)
# Mỗi câu đều có khoảng nghỉ 0,45–0,9 s ⇒ khoảng nghỉ thực tế (pause + GAP_SENT 0,35 s)
# luôn ≥ 0,80 s ⇒ trung vị ≥ 0,60 s và 0 % nghỉ < 0,40 s (ngưỡng A13).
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


def build_entries(script, pauses, lang):
    """{mã câu: {emotion, speed, pitch, text}} theo luật G3–G5."""
    n_map = N_ELEMENT[lang]
    out = {}
    for el in script:
        if el["kind"] != "LOI":
            continue
        role = n_map.get(el["id"], el["role"])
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
            "description": f"Diễn xuất & nhịp nghỉ Tập 31 ({lang}) — {len(entries)} câu",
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
    scripts = {
        "vi": ("script_tap31.json", "acting_tap31.json", "31"),
        "en": ("script_tap31_EN.json", "acting_tap31_EN.json", "31_EN"),
        "ja": ("script_tap31_JA.json", "acting_tap31_JA.json", "31_JA"),
    }
    for lang, (sf, af, tag) in scripts.items():
        script = load(sf)
        ids = set(sentence_ids(script))
        pauses = build_pauses(script)
        entries = build_entries(script, pauses, lang)
        bad = sorted(k for k in pauses if k not in ids)
        if bad:
            print(f"!! {lang}: mã câu lạ trong _pause_after: {bad[:8]}")
            sys.exit(1)
        # mã câu trong SPECIAL_EMOTIONS mà ngôn ngữ này không có ⇒ bỏ qua, in cảnh báo
        missing = sorted(k for k in SPECIAL_EMOTIONS if k not in ids)
        used = [k for k in SPECIAL_EMOTIONS if k in ids]
        n, p = write_file(WORK / af, entries, pauses, tag, lang)
        print(f"{af:<22}: {n} câu · {p} khoảng nghỉ · "
              f"cảm xúc đặc biệt dùng {len(used)}/{len(SPECIAL_EMOTIONS)} "
              f"(bỏ qua {len(missing)} mã không có trong ngôn ngữ này)")
        # kiểm tra A13: giá trị 0,2–1,2 s
        rng = [k for k, v in pauses.items() if not 0.2 <= v <= 1.2]
        if rng:
            print(f"!! {lang}: {len(rng)} khoảng nghỉ ngoài 0,2–1,2 s")
            sys.exit(1)


if __name__ == "__main__":
    main()
