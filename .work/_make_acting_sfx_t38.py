#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh acting_tap38{,_EN,_JA}.json + sfx_tap38{,_EN,_JA}.json cho Tập 38.

pause_after theo mẫu Tập 38/39 (trung vị 0,7): câu thường 0,65 · dài 0,75 ·
hết câu hỏi 0,85 · cuối lượt nói 0,7 · câu cuối hồi 1,0. Bản cũ dùng phẳng
0,35 cho cả 240 câu ⇒ timeline cũ nhịp nghỉ trung vị đo thật 0,35 s (217/235
khoảng < 0,4 s) — TRƯỢT cổng A13. Vai N theo edition EP39 n_element
{1.04: N1, 3.04: N2}. SFX: nền môi trường theo hồi neo theo mã câu thật.
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
N_MAP = {"1.07": "N1", "2.06": "N2", "4.05": "N2", "5.03": "N1"}
AMB = {1: "t2/amb_road_night.wav", 2: "t2/amb_ceiling_fan.wav", 3: "t2/amb_crickets_traffic.wav",
       4: "t2/amb_interrogation.wav", 5: "t2/amb_office_night.wav"}
for suf in ("", "_EN", "_JA"):
    script = json.loads((HERE / f"script_tap38{suf}.json").read_text(encoding="utf-8"))
    acting, pa, act_ids = {}, {}, {}
    lois = [e for e in script if e.get("kind") == "LOI"]
    last_act_sent = {}
    for e in lois:
        if e.get("sentences"):
            last_act_sent[e["act"]] = e["sentences"][-1]["id"]
    for e in lois:
        role = N_MAP.get(e["id"], e.get("role", "H"))
        sents = e.get("sentences", [])
        for k, s in enumerate(sents):
            sid, text = s["id"], s["text"]
            acting[sid] = {"role": role, "emotion": "neutral", "speed_delta": 0.0, "text": text}
            if last_act_sent.get(e["act"]) == sid:
                v = 1.0
            elif k == len(sents) - 1:
                v = 0.7
            elif text.rstrip("”\" ").endswith("?"):
                v = 0.85
            elif len(text) > 170:
                v = 0.75
            else:
                v = 0.65
            pa[sid] = v
            act_ids.setdefault(e["act"], []).append(sid)
    (HERE / f"acting_tap38{suf}.json").write_text(json.dumps(
        {"acting": acting, "_pause_after": pa, "total_sentences": len(acting)},
        ensure_ascii=False, indent=1), encoding="utf-8")
    amb = [[ids[0], ids[-1], AMB[a], -31] for a, ids in sorted(act_ids.items())]
    (HERE / f"sfx_tap38{suf}.json").write_text(json.dumps(
        {"_doc": "Bảng âm thanh Tập 38 — Aileen Wuornos (sinh 13/12/2026 từ kịch bản hiện tại).",
         "ambience": amb, "cues": []}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{suf or 'VI'}: {len(acting)} câu · acting+sfx OK · ambience=" + ", ".join(f"{a[0]}..{a[1]}" for a in amb))
