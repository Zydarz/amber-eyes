#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tạo file diễn xuất (chỉ _pause_after) cho Tập 41 — VI / EN / JA.

A13: nhịp nghỉ giữa câu do _pause_after + GAP_SENT/GAP_SPEAKER của máy trộn quyết định.
Giá trị 0,3–1,0 s; câu cuối lượt nói / trước SFX / trước hồi mới dài hơn.
Không ghi emotion/speed để plan_items giữ nguyên cảm xúc theo hướng dẫn gốc.
"""
import json
import re
from pathlib import Path

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent

LANGS = {
    "vi": (WORK / "script_tap41.json", WORK / "acting_tap41.json"),
    "en": (WORK / "script_tap41_EN.json", WORK / "acting_tap41_EN.json"),
    "ja": (WORK / "script_tap41_JA.json", WORK / "acting_tap41_JA.json"),
}


def pause_for(elems, el_idx, s_idx, n_sent, role, text):
    is_last = (s_idx == n_sent - 1)
    if is_last:
        nxt = elems[el_idx + 1]["kind"] if el_idx + 1 < len(elems) else "END"
        if nxt in ("NGHI", "SFX", "END"):
            return 1.0
        if role in ("N1", "N2"):
            return 0.8
        return 0.6
    t = text.rstrip("”\" ").strip()
    if t.endswith("?"):
        return 0.5
    if len(text.split()) >= 25:
        return 0.4
    return 0.3


def build(script_path):
    script = json.loads(script_path.read_text(encoding="utf-8"))
    pauses = {}
    for ei, e in enumerate(script):
        if e.get("kind") != "LOI":
            continue
        role = e.get("role", "H")
        sents = e.get("sentences", [])
        for si, s in enumerate(sents):
            pauses[s["id"]] = pause_for(script, ei, si, len(sents), role, s["text"])
    return {
        "_meta": {
            "episode": "41",
            "description": "Acting & pause parameters for Tap 41",
            "total_sentences": len(pauses),
            "pause_count": len(pauses),
        },
        "_pause_after": pauses,
    }


def main():
    for lang, (src, dst) in LANGS.items():
        data = build(src)
        dst.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        vals = list(data["_pause_after"].values())
        vals_sorted = sorted(vals)
        med = vals_sorted[len(vals_sorted) // 2]
        short = sum(v < 0.4 for v in vals) / len(vals)
        print(f"{lang}: {len(vals)} câu · median _pause_after {med:.2f}s · <0,4s {short:.0%} -> {dst}")


if __name__ == "__main__":
    main()
