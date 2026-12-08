#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng lại .work/tts_manifest[_EN|_JA]_t41.json từ payload Higgs hiện tại.

Payload là nguồn sự thật của lần sinh này (text đọc, role, emotion, speed, display).
Manifest cũ của Tập 41 EN (251 câu) đã lỗi thời sau khi sửa tách câu chức danh.
"""
import json
from pathlib import Path

WORK = Path(__file__).resolve().parent
KH = WORK / "kaggle_higgs"

JOBS = {
    "vi": (KH / "higgs_payload_t41.json", WORK / "tts_manifest_t41.json"),
    "en": (KH / "higgs_payload_EN_t41.json", WORK / "tts_manifest_EN_t41.json"),
    "ja": (KH / "higgs_payload_JA_t41.json", WORK / "tts_manifest_JA_t41.json"),
}


def wav_name(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def main():
    for lang, (src, dst) in JOBS.items():
        payload = json.loads(src.read_text(encoding="utf-8"))
        rows = []
        for it in payload["items"]:
            rows.append({
                "id": it["id"],
                "element": it["id"].split("#")[0],
                "role": it["role"],
                "emotion": it.get("emotion", "neutral"),
                "speed": it.get("speed", 0.0),
                "text": it["text"],
                "display": it["display"],
                "file": wav_name(it["id"]),
            })
        dst.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{lang}: {len(rows)} câu -> {dst.name}")


if __name__ == "__main__":
    main()
