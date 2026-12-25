# -*- coding: utf-8 -*-
"""Chuẩn bị audio Tập đặc biệt JL (Tin nóng Jacky Liang) — 19/12/2026.

1) Parity: script_tJL*.json phẳng (190 câu × 3 ngôn ngữ) phải cùng mã câu/cùng vai/cùng thứ tự.
2) Chuyển sang định dạng ELEMENT (như script_tap44.json) để tts_sentences/build_audio3/
   qc_pause_gate dùng được: gom theo (act, turn), chèn BGM đầu mỗi hồi và NGHI theo
   vị trí trong kịch bản VI (kichban_JieCaiLiang_NHAP.md). Mã câu giữ nguyên 100%.
   -> .work/script_tJL_elem.json / _EN / _JA
3) Diễn xuất: acting_tJL*.json chỉ có _meta + _pause_after (Higgs không dùng thẻ emotion — M4).
   Quy tắc _pause_after: câu cuối lượt 0.8 · câu hỏi/hé lộ 0.6 · còn lại xen kẽ 0.4/0.3.
   Tự mô phỏng nhịp nghỉ theo đúng logic build_audio3.py và in số đo A13 dự đoán.
4) Bảng âm thanh .work/sfx_tJL.json (mẫu sfx_tap44.json): nền theo hồi + vài cue,
   mọi file phải tồn tại trong assets/sfx/.
"""
import json, re, statistics as st, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
SRC = ROOT / "01_KICH_BAN/BayTamLyVaHanhVi/TinNong_JieCaiLiang/kichban_JieCaiLiang_NHAP.md"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILES = {"vi": WORK / "script_tJL.json", "en": WORK / "script_tJL_EN.json", "ja": WORK / "script_tJL_JA.json"}
data = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in FILES.items()}

# ---- 1) parity ----
ids = {k: [s["id"] for s in v] for k, v in data.items()}
roles = {k: [s["role"] for s in v] for k, v in data.items()}
assert ids["vi"] == ids["en"] == ids["ja"], "LỆCH MÃ CÂU GIỮA 3 NGÔN NGỮ"
assert roles["vi"] == roles["en"] == roles["ja"], "LỆCH PHÂN VAI GIỮA 3 NGÔN NGỮ"
for k, v in data.items():
    assert len(v) == 190, (k, len(v))
print(f"PARITY OK: 190 câu × 3 ngôn ngữ — cùng mã câu, cùng vai, cùng thứ tự")

# ---- 2) khung element từ kịch bản VI (vị trí BGM/NGHI) ----
# Quét kịch bản giống jl_shots.py: đếm lượt theo **VAI**..., ghi lại:
#  - bgm[act] = mô tả [BGM: ...] đầu tiên của hồi
#  - nghi[(act, turn_vừa_xong)] = sec của [NGHI: x]
ROLE = {"HOST": "H", "ĐIỀU TRA VIÊN": "D", "CHUYÊN GIA TÂM LÝ": "C"}
bgm, nghi = {}, {}
act = turn = 0
for raw in SRC.read_text(encoding="utf-8").splitlines():
    m = re.match(r"## HỒI (\d+)", raw)
    if m or raw.startswith("## KẾT"):
        act, turn = (int(m.group(1)) if m else 6), 0
        continue
    m = re.match(r"\*\*(.+?)\*\*\s*\*\((.*?)\)\*:", raw)
    if m and act:
        turn += 1
        continue
    m = re.match(r"\[BGM:\s*(.*?)\]\s*$", raw.strip())
    if m and act and act not in bgm:
        bgm[act] = m.group(1)
        continue
    m = re.match(r"\[NGHI:\s*([\d.]+)\]", raw.strip())
    if m and act:
        nghi[(act, turn)] = float(m.group(1))
print("BGM theo hồi:", bgm)
print("NGHI sau lượt:", nghi)

def build_elements(lang):
    flat = data[lang]
    by_id = {s["id"]: s for s in flat}
    turns, seen = [], []
    for s in flat:
        key = (s["act"], s["turn"])
        if not seen or seen[-1] != key:
            seen.append(key)
            turns.append({"act": s["act"], "turn": s["turn"], "role": None, "sent": []})
        t = turns[-1]
        assert t["role"] in (None, s["role"]), f"lượt {key} lẫn vai"
        t["role"] = s["role"]
        t["sent"].append({"id": s["id"], "text": s["text"], "words": len(s["text"].split())})
    out, prev_act = [], None
    for t in turns:
        a, tn = t["act"], t["turn"]
        if a != prev_act:  # BGM đầu hồi (kể cả hồi 1)
            out.append({"id": f"{a}.00", "act": a, "kind": "BGM", "desc": bgm.get(a, "")})
            prev_act = a
        out.append({"id": f"{a}.{tn:02d}", "act": a, "kind": "LOI", "role": t["role"],
                    "direction": "", "text": " ".join(s["text"] for s in t["sent"]),
                    "sentences": t["sent"]})
        if (a, tn) in nghi:
            out.append({"id": f"{a}.9{tn}", "act": a, "kind": "NGHI",
                        "sec": nghi[(a, tn)], "desc": ""})
    return out

elems = {}
for lang in ("vi", "en", "ja"):
    e = build_elements(lang)
    elems[lang] = e
    suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
    p = WORK / f"script_tJL_elem{suf}.json"
    p.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    loi = [x for x in e if x["kind"] == "LOI"]
    nsent = sum(len(x["sentences"]) for x in loi)
    allids = [s["id"] for x in loi for s in x["sentences"]]
    assert allids == ids[lang], f"element {lang} lệch mã câu"
    print(f"{lang}: {p.name} — {len(loi)} lượt HỒI(LOI) · {nsent} câu · "
          f"BGM {sum(1 for x in e if x['kind']=='BGM')} · NGHI {sum(1 for x in e if x['kind']=='NGHI')}")

# ---- 3) acting + _pause_after (riêng từng ngôn ngữ, A13) ----
# Mô phỏng gap đúng build_audio3.py: trong lượt GAP_SENT .35 (câu ? -> .60),
# chuyển lượt khác vai .70 / cùng vai .35 (câu trước ? -> tối thiểu .60),
# chuyển hồi +2.0 (không tính vào cổng cùng hồi), NGHI thay gap chuyển lượt.
def pause_after(lang):
    pa = {}
    k = 0
    for e in elems[lang]:
        if e["kind"] != "LOI":
            continue
        sents = e["sentences"]
        for i, s in enumerate(sents):
            last = (i == len(sents) - 1)
            if last:
                v = 0.8
            elif s["text"].rstrip("”\" ").endswith(("?", "？")):
                v = 0.6
            else:
                v = 0.4 if k % 2 == 0 else 0.3
            pa[s["id"]] = v
            k += 1
    return pa

def simulate(lang, pa):
    gaps = []
    pending = None  # (role, last_text, act)
    prev_end_act = None
    seq = []  # (act, role, text, pause_after, is_first_in_turn...)
    for e in elems[lang]:
        if e["kind"] == "LOI":
            for i, s in enumerate(e["sentences"]):
                seq.append((e["act"], e["role"], s, i == 0, i == len(e["sentences"]) - 1))
        elif e["kind"] == "NGHI":
            seq.append(("NGHI", e["act"], None, False, False))
    # tính gap giữa 2 câu liên tiếp cùng hồi theo logic build_audio3
    it = [(a, r, s) for (a, r, s, *_ ) in [(x[0], x[1], x[2]) for x in seq] if s]
    # duyệt lại theo element để biết ranh giới lượt/hồi/NGHI chính xác
    gaps, pending = [], None
    cur_act = None
    for e in elems[lang]:
        a = e["act"]
        if cur_act is not None and a != cur_act and e["kind"] == "LOI":
            pending = None  # GAP_ACT, không tính
        cur_act = a
        if e["kind"] == "NGHI":
            pending = None
            continue
        if e["kind"] != "LOI":
            continue
        role = e["role"]
        if pending is not None:
            pr, ptxt, ppa, pact = pending
            g = 0.70 if pr != role else 0.35
            if ptxt.rstrip("”\" ").endswith(("?", "？")):
                g = max(g, 0.60)
            if pact == a:
                gaps.append(ppa + g)
        for i, s in enumerate(e["sentences"]):
            if i > 0:
                prev = e["sentences"][i - 1]
                g = 0.60 if prev["text"].rstrip("”\" ").endswith(("?", "？")) else 0.35
                gaps.append(pa[prev["id"]] + g)
            pending = (role, s["text"], pa[s["id"]], a)
    med = st.median(gaps)
    short = sum(x < 0.40 for x in gaps) / len(gaps)
    return med, short, len(gaps)

for lang in ("vi", "en", "ja"):
    pa = pause_after(lang)
    suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
    doc = {"_meta": {"episode": "JL", "lang": lang,
                     "description": "Acting & pause cho Tập đặc biệt JL (Tin nóng Jacky Liang) — chỉ _pause_after; Higgs không dùng emotion (M4).",
                     "total_sentences": 190, "pause_count": len(pa)},
           "_pause_after": pa}
    p = WORK / f"acting_tJL{suf}.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    med, short, n = simulate(lang, pa)
    print(f"acting {lang}: {len(pa)} mục pause · A13 dự đoán: trung vị {med:.2f}s · <0,40s {short:.0%} "
          f"({n} khoảng) -> {'ĐẠT' if med >= 0.60 and short <= 0.25 else 'TRƯỢT'}")

# ---- 4) bảng âm thanh sfx_tJL.json ----
amb = {
    1: "t2/amb_road_night.wav",       # tàu đêm về nhà (nền đường/tàu xa — không có file subway riêng)
    2: "t2/amb_road_night.wav",
    3: "t2/amb_courtroom.wav",        # phòng xử
    4: "t2/amb_courtroom.wav",
    5: "amb_crowd_murmur_press.wav",  # tuần hành/đám đông
    6: "t2/amb_office_night.wav",     # kết — đêm tĩnh
}
def first_last(a):
    ss = [s["id"] for s in data["vi"] if s["act"] == a]
    return ss[0], ss[-1]
sheet = {
    "_doc": ("Bảng âm thanh stereo Tập đặc biệt JL — Tin nóng Jacky Liang. Đọc bởi build_audio3.py::place_sheet(). "
             "Mẫu: sfx_tap44.json (17/12/2026). Nền theo hồi khớp thẻ [BGM] của kịch bản; file lấy từ assets/sfx + assets/sfx/t2 "
             "(bộ đã dùng ở các tập trước, không tải mới). KHÔNG có cảnh bạo lực: chỉ nền môi trường + cue rất khẽ "
             "(đồng hồ phòng xử, búa toà xa, cửa tàu). Mức −22..−31 dB so với RMS lời."),
    "ambience": [[first_last(a)[0], first_last(a)[1], amb[a], -31] for a in range(1, 7)],
    "cues": [
        ["2.01", "start", 0.0, "t2/fx_door_metal_slam.wav", -26],   # cửa tàu/sân ga Hồi 2 (mở đầu vụ việc — chỉ tiếng cửa, không tiếng đánh)
        ["3.01", "start", 0.0, "clock_tick.wav", -27],              # đồng hồ tích tắc phòng xử (BGM tả ở Hồi 3)
        ["4.02", "start", 0.0, "t2/fx_gavel_triple.wav", -25],      # búa toà — phiên giữ vụ ở toà người lớn
        ["5.02", "start", 0.0, "t2/fx_stinger.wav", -27],           # nhấn mở Hồi 5 (tuần hành) — rất khẽ
    ],
    "music_drop": {"ranges": []},
}
for a, b, f, _db in sheet["ambience"]:
    assert (ROOT / "assets/sfx" / f).exists(), f"thiếu {f}"
for _m, _s, _o, f, _db in sheet["cues"]:
    assert (ROOT / "assets/sfx" / f).exists(), f"thiếu {f}"
(WORK / "sfx_tJL.json").write_text(json.dumps(sheet, ensure_ascii=False, indent=1), encoding="utf-8")
print("sfx_tJL.json: 6 nền hồi + 4 cue — mọi file tồn tại trong assets/sfx/")
print("PREP XONG (chưa sinh giọng).")
