#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dùng chung mọi tập (từ _make_pause_t32.py, 11/12/2026): AE_EP=XX py -3 .work/make_pause_acting.py [vi,en,ja]
Tạo acting_tapXX{,_EN,_JA}.json chỉ gồm `_pause_after` (AGENTS A13).
Chưa có file diễn xuất nào => base = 0. Dự đoán khoảng nghỉ = (start_b - end_a) + pause[a].
Quy tắc THEO NỘI DUNG (không theo tỉ lệ):
  hết đoạn (đổi element)            0,5 s (0,8 s nếu câu kết thúc bằng ? hoặc !)
  đổi vai (cùng đoạn)               0,4 s
  câu dài (>= ngưỡng ký tự)         0,4 s ; còn lại 0,3 s — bổ sung đến khi dự đoán đạt cổng (biên 0,15)
Chỉ đặt trong cùng hồi. KHÔNG ghi đè file đã có (dừng nếu tồn tại). Không đụng master/timeline.
"""
import json, os, re, statistics as st, sys
from pathlib import Path
W = Path(__file__).parent
EPN = "%02d" % int(os.environ["AE_EP"])
WANT = (sys.argv[1] if len(sys.argv) > 1 else "vi,en,ja").split(",")
LANGS = tuple(x for x in (("vi", "", f"acting_tap{EPN}.json", 120), ("en", "_EN", f"acting_tap{EPN}_EN.json", 120),
         ("ja", "_JA", f"acting_tap{EPN}_JA.json", 60)) if x[0] in WANT)

def key(k): return [int(x) for x in re.split(r"[.#]", k)]

def predict(it, pause):
    return [b["start"] - a["end"] + pause.get(a["id"], 0)
            for a, b in zip(it, it[1:]) if a["act"] == b["act"]]

def gate(g): return st.median(g), sum(x < 0.4 for x in g) / len(g)

for lang, sfx, out, longlen in LANGS:
    p = W / out
    if p.exists():
        sys.exit(f"DỪNG: {p.name} đã tồn tại — không ghi đè (L5)")
    tl = json.loads((W / f"timeline_s{sfx}_t{EPN}.json").read_text(encoding="utf-8"))
    it = tl["items"]; pause = {}
    for a, b in zip(it, it[1:]):
        if a["act"] != b["act"]: continue
        if a["element"] != b["element"]:
            pause[a["id"]] = 0.8 if a["text"].rstrip()[-1:] in "?!？！" else 0.5
        elif a["role"] != b["role"]:
            pause[a["id"]] = 0.4
    cand = [a for a, b in zip(it, it[1:]) if a["act"] == b["act"] and a["id"] not in pause]
    cand.sort(key=lambda a: -len(a["text"]))
    for a in cand:
        m, r = gate(predict(it, pause))
        if m >= 0.6 and r <= 0.15: break
        pause[a["id"]] = 0.4 if len(a["text"]) >= longlen else 0.3
    m, r = gate(predict(it, pause))
    data = {"_doc": f"Bảng diễn xuất Tập {EPN} {lang.upper()} — chỉ `_pause_after` (A13). Sinh bởi make_pause_acting.py, "
                    f"chưa trộn lại audio; mục đích dự đoán qua qc_pause_gate.py --pre.",
            "_pause_after": dict(sorted(pause.items(), key=lambda kv: key(kv[0])))}
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    tot = sum(pause.values())
    print(f"{lang}: {len(pause)} mục / {len(it)} câu ({len(pause)/len(it):.0%}) · dự đoán trung vị {m:.2f} s · "
          f"<0,4 s {r:.0%} · tổng nghỉ thêm {tot:.0f} s ⇒ thời lượng ~{tl['total']+tot:.0f} s")
