#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh acting_tap37{,_EN,_JA}.json + sfx_tap37{,_EN,_JA}.json từ kịch bản HIỆN TẠI.
pause_after: tái dùng giá trị đã dùng ở lượt 29/11 (tts_manifest cũ) theo mã câu;
câu mới (JA lệch chuẩn 1-1) lấy 0,55. SFX: nền môi trường theo hồi neo theo mã câu thật
của kịch bản hiện tại (bản cũ là của vụ Shipman trước khi đổi số tập)."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
N_MAP = {"1.05": "N2", "2.03": "N1", "3.05": "N2"}  # 14/12/2026: map theo kich ban Tap37 (Nguyen Duc Anh) — 1.05/3.05 = nguoi dan Buu Chu (N2), 2.03 = ban than (N1); ban goc dung map cu cua vu Shipman
OLD_MAN = {"": HERE/"tts_manifest_t37.json", "_EN": HERE/"tts_manifest_EN_t37.json", "_JA": HERE/"tts_manifest_JA_t37.json"}
AMB = {1: "t2/amb_road_night.wav", 2: "t2/amb_basement.wav", 3: "t2/amb_interrogation.wav",
       4: "t2/amb_courtroom.wav", 5: "t2/amb_office_night.wav"}
for suf in ("", "_EN", "_JA"):
    script = json.loads((HERE/f"script_tap37{suf}.json").read_text(encoding="utf-8"))
    old_pa = {}
    p = OLD_MAN[suf]
    if p.exists():
        old_pa = {m["id"]: m.get("pause_after") for m in json.loads(p.read_text(encoding="utf-8"))}
    acting, pa = {}, {}
    act_ids = {}
    for e in script:
        if e.get("kind") != "LOI":
            continue
        role = N_MAP.get(e["id"], e.get("role", "H"))
        for s in e.get("sentences", []):
            sid = s["id"]
            acting[sid] = {"role": role, "emotion": "neutral", "speed_delta": 0.0, "text": s["text"]}
            v = old_pa.get(sid)
            pa[sid] = float(v) if v else 0.55
            act_ids.setdefault(e["act"], []).append(sid)
    (HERE/f"acting_tap37{suf}.json").write_text(json.dumps(
        {"acting": acting, "_pause_after": pa, "total_sentences": len(acting)},
        ensure_ascii=False, indent=1), encoding="utf-8")
    amb = [[ids[0], ids[-1], AMB[a], -31] for a, ids in sorted(act_ids.items())]
    (HERE/f"sfx_tap37{suf}.json").write_text(json.dumps(
        {"_doc": "Bảng âm thanh Tập 37 — Nguyễn Đức Anh (sinh 11/12/2026 từ kịch bản hiện tại).",
         "ambience": amb, "cues": []}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{suf or 'VI'}: {len(acting)} câu · acting+sfx OK · ambience=" + ", ".join(f"{a[0]}..{a[1]}" for a in amb))
