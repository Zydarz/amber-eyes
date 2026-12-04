#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tap33 — sinh acting_tap33{,_EN,_JA}.json (_pause_after, A13) + sfx_tap33{,_EN,_JA}.json.
Nhịp nghỉ theo NỘI DUNG từng ngôn ngữ (timeline của chính ngôn ngữ đó): hết đoạn 0,5 · hết lượt nói 0,4 ·
câu hé lộ/nặng 0,8 · còn lại câu dài 0,4 / ngắn 0,3, bổ sung đến khi DỰ ĐOÁN đạt cổng A13 (biên dư).
Idempotent: luôn dựng từ timeline cơ sở (khoảng nghỉ gốc = 0 pause_after)."""
import json, statistics as st
from pathlib import Path
W = Path(__file__).parent
LANGS = [("", "vi"), ("_EN", "en"), ("_JA", "ja")]
REVEAL = {"1.06#3", "2.05#3", "3.10#2", "4.04#2", "4.07#1", "4.10#3", "4.10#6", "5.03#5"}
def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def predict(items, pa):
    g = []
    for a, b in zip(items, items[1:]):
        if a["act"] != b["act"]: continue
        g.append(b["start"] - a["end"] + pa.get(a["id"], 0))
    return g
for suf, lang in LANGS:
    tl = load(W / f"timeline_s{suf}_t33.json"); it = tl["items"]
    base = [b["start"] - a["end"] for a, b in zip(it, it[1:]) if a["act"] == b["act"]]
    assert abs(st.median(base) - 0.35) < 0.01, "timeline đã chứa pause_after — cần timeline cơ sở"
    pa = {}
    for a, b in zip(it, it[1:]):
        if a["act"] != b["act"]: continue
        if a["id"] in REVEAL: pa[a["id"]] = 0.8
        elif a["element"] != b["element"]: pa[a["id"]] = 0.5 if a["role"] == b["role"] else 0.4
        elif a["role"] != b["role"]: pa[a["id"]] = 0.4
    lens = sorted(len(x["text"]) for x in it); p65 = lens[int(len(lens) * .65)]
    cand = sorted([a for a, b in zip(it, it[1:]) if a["act"] == b["act"] and a["id"] not in pa],
                  key=lambda x: -len(x["text"]))
    for a in cand:
        g = predict(it, pa)
        if st.median(g) >= 0.70 and sum(x < .4 for x in g) / len(g) <= 0.15: break
        pa[a["id"]] = 0.4 if len(a["text"]) >= p65 else 0.3
    g = predict(it, pa)
    ids = [x["id"] for x in it]; pa = {k: pa[k] for k in ids if k in pa}
    out = {"_meta": {"episode": "33" + suf, "lang": lang,
           "description": f"Diễn xuất & nhịp nghỉ Tập 33 ({lang}) — {len(it)} câu",
           "total_sentences": len(it), "pause_count": len(pa),
           "predicted_median_gap": round(st.median(g), 3), "predicted_short_ratio": round(sum(x < .4 for x in g) / len(g), 3),
           "rules": "A13 (file _pause_after riêng từng ngôn ngữ) · G2 (kịch tính đặt giữa các câu)"},
           "_pause_after": pa}
    (W / f"acting_tap33{suf}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(lang, "pause", len(pa), "dự đoán trung vị", round(st.median(g), 2), "<0.4:", f"{sum(x<.4 for x in g)}/{len(g)}")
# ---- SFX (cùng mã câu 3 ngôn ngữ ⇒ cùng nội dung)
sc = load(W / "script_tap33.json")
first, last = {}, {}
for e in sc:
    for s in e.get("sentences", []):
        first.setdefault(e["act"], s["id"]); last[e["act"]] = s["id"]
amb = {1: [("t2/amb_winter_wind.wav", -30)], 2: [("t2/amb_basement.wav", -31), ("amb_ceiling_fan.wav", -35)],
       3: [("birds.wav", -34), ("amb_car_engine_idle.wav", -36)], 4: [("t2/amb_road_night.wav", -31)],
       5: [("birds.wav", -35), ("chime_warm.wav", -38)]}
sheet = {"_doc": "Bảng âm thanh stereo Tập 33 — hồ sơ Natascha Kampusch (Vienna, 1998–2006). Đọc bởi build_audio3.py::place_sheet(). Chỉ dùng file có sẵn trong assets/sfx (đã nghe-duyệt ở tập trước). Cảnh 4.06 KHÔNG dùng tiếng va chạm/tàu (V9) — chỉ drone trầm + còi xa. Nhịp nghỉ + tắt nhạc câu hé lộ do acting_tap33*.json (A13).",
  "ambience": [[first[a], last[a], f, d] for a, L in amb.items() for f, d in L],
  "cues": [
   ["1.03","start",0.0,"footsteps.wav",-15],["1.03","start",0.8,"fx_car_door_close.wav",-17],
   ["1.05","start",0.0,"t2/fx_door_metal_slam.wav",-12],["1.05","start",0.6,"fx_car_tire_screech_stop.wav",-13],
   ["1.08","start",0.0,"police_siren_distant.wav",-16],["1.08","start",0.8,"paper_rustle.wav",-17],["1.08","start",1.6,"fx_landline_ring_office.wav",-18],
   ["1.12","start",0.0,"t2/fx_sub_drop.wav",-12],
   ["2.01","start",0.0,"clock_tick.wav",-22],
   ["2.03","start",0.0,"t2/fx_door_metal_slam.wav",-11],["2.03","start",1.0,"fx_dtmf_touch_tone_beep.wav",-18],["2.03","start",2.0,"fx_key_in_lock.wav",-16],
   ["2.12","start",0.0,"heartbeat_slow.wav",-22],
   ["3.03","start",0.0,"amb_car_engine_idle.wav",-21],["3.03","start",1.0,"rain_loop.wav",-32],
   ["3.10#2","start",0.0,"t2/fx_stinger.wav",-18],
   ["4.04#2","start",0.0,"t2/fx_sub_drop.wav",-14],
   ["4.06","start",0.0,"t2/fx_sub_drop.wav",-14],["4.06","start",1.0,"police_siren_distant.wav",-19],
   ["4.10#3","start",0.0,"chime_warm.wav",-20],
   ["5.06","start",0.0,"chime_warm.wav",-24]],
  "music_drop": {"_doc": "Tắt nhạc có giai điệu ở câu hé lộ — [từ câu, đến câu].",
                 "ranges": [[x, x] for x in ("1.06#3", "3.10#2", "4.04#2", "4.07#1", "4.10#3")]}}
ids = {s["id"] for e in sc for s in e.get("sentences", [])}; mk = {e["id"] for e in sc}
miss = [c for c in sheet["cues"] if c[0] not in ids | mk] + [a for a in sheet["ambience"] if a[0] not in ids]
assert not miss, miss
for suf, _ in LANGS:
    (W / f"sfx_tap33{suf}.json").write_text(json.dumps(sheet, ensure_ascii=False, indent=1), encoding="utf-8")
print("sfx ok", len(sheet["ambience"]), "nền", len(sheet["cues"]), "cue")
