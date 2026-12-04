#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gộp báo cáo master Tap12: số đo trộn + cổng QC + CER/G9 vào 1 file JSON."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TK = ROOT / "02_SAN_XUAT/TIKTOK"

rep = json.loads((TK / "BaoCao_MasterAudio_Tap12_Multilingual.json").read_text(encoding="utf-8"))
qc = json.loads((TK / "BaoCao_QC_Master_Tap12.json").read_text(encoding="utf-8"))

voice = {}
for lang in ("vi", "en", "ja"):
    s = json.loads((ROOT / f".work/audio_s_tk_t12_{lang}/qc_summary_{lang}.json").read_text(encoding="utf-8"))
    voice[lang] = {
        "asr_model": s["asr_model"],
        "cer_metric": s["cer_metric"],
        "total_lines": s["total_lines"],
        "avg_cer_all": round(s["avg_cer"], 4),
        "avg_cer_body": round(s["avg_cer_body"], 4),
        "max_cer": round(s["max_cer"], 4),
        "n_cer_over_2pct": s["n_cer_over_2pct"],
        "n_cer_over_2pct_body": s["n_cer_over_2pct_body"],
        "n_multitake": s["n_multitake"],
        "cer_note": s["cer_note"],
        "f0_medians_hz": {k: round(v, 1) for k, v in s["f0_medians"].items()},
        "g9_per_clip_passed": s["g9_all_clips_passed"],
        "g9_per_clip": {c: {"pairs_semitones": [[a, b, round(st, 2)] for a, b, st in v["pairs_semitones"]],
                            "pass": v["g9"]} for c, v in s["g9_per_clip"].items()},
        "g9_whole_set_passed": s["g9_passed"],
        "g9_note": "G9 cả bộ TRƯỢT do cặp C–N1 (1,95–2,24 nửa cung) — hai vai này KHÔNG cùng xuất hiện trong clip nào; "
                   "trong từng clip cặp gần nhất là D–H 4,68 (VI) / 5,60 (EN) / 6,59 (JA) nửa cung",
        "cer_gate_G12_body": "ĐẠT" if s["avg_cer_body"] < 0.02 else "KHÔNG ĐẠT (ngưỡng < 2%)",
    }

master_qc = {}
for r in qc["qc_results"]:
    master_qc[f"{r['lang']}_TK{r['tk']}"] = r

rep["_voice_qc"] = voice
rep["_master_qc"] = {"all_pass": qc["all_pass"], "results": master_qc,
                     "gates": "I −17…−15 LUFS · TP ≤ −1,5 dBFS (wav+mp3) · 45–95 s · 0 khoảng câm > 0,3 s @ −60 dB"}
rep["_adjustments"] = [
    "Đệm đầu 0,20 s + đệm cuối 0,90 s cho mọi clip (trước đó chữ cuối bị cắt ngang và 4 clip dưới 45 s)",
    "EN TK4: nới pause_after 0,4/0,5×5/0,6 → 0,8/0,9×5/1,0 (+2,8 s) để đạt 45,76 s — đã cập nhật SPEC_AUDIO_CLIP_TAP12.json (bản EN) và est_dur_s 45,0 → 45,8",
    "Multi-take 21 câu VI (chọn bản tốt nhất theo CER đo bằng Whisper large-v3, bản cũ lưu ở .work/audio_s_tk_t12_vi/_truoc_multitake/)",
]
(TK / "BaoCao_MasterAudio_Tap12_Multilingual.json").write_text(
    json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
print("OK", (TK / "BaoCao_MasterAudio_Tap12_Multilingual.json"))
