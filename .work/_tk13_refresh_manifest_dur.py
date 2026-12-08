#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Làm mới `dur` + sha256 trong manifest TikTok Tập 13 từ file WAV thật trên đĩa.

Cần vì một số file đã bị rút ngắn khoảng câm giữa (`.work/_tk13_fix_gap.py`) sau khi manifest
được ghi ở pha QC đầu ⇒ `dur` cũ dùng để tính cửa sổ từng câu trong cổng "không mất giọng"
sẽ lệch.

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_refresh_manifest_dur.py
"""
import hashlib
import json
import pathlib
import wave

HERE = pathlib.Path(__file__).resolve().parent
DIRS = {"vi": HERE / "audio_s_tk_t13_vi", "en": HERE / "audio_s_tk_t13_en", "ja": HERE / "audio_s_tk_t13_ja"}

for lang, d in DIRS.items():
    p = d / f"manifest_tk_t13_{lang}.json"
    man = json.loads(p.read_text(encoding="utf-8"))
    changed = 0
    for it in man:
        f = d / it["file"]
        with wave.open(str(f), "rb") as wf:
            dur = wf.getnframes() / wf.getframerate()
        if abs(dur - it["dur"]) > 0.005:
            print(f"  [{lang}] {it['id']}: dur {it['dur']} → {round(dur, 3)}")
            it["dur"] = round(dur, 3)
            changed += 1
        it["sha256"] = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
    p.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{lang}] cập nhật {changed} dòng · {len(man)} câu")
