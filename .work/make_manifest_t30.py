#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh manifest TTS cho Tập 30 (3 ngôn ngữ) — .work/tts_manifest_t30[_EN|_JA].json

Bản EN/JA dùng chung mã câu với bản VI (AGENTS: bản EN dùng lại diễn xuất của bản VN
qua cơ chế VN_MANIFEST trong edition.py) ⇒ file manifest VI phải có TRƯỚC.

  python3 .work/make_manifest_t30.py           # vi -> en -> ja
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def build(lang):
    os.environ["AE_EP"] = "30"
    os.environ["AE_LANG"] = lang
    for mod in ("edition", "tts_sentences"):
        sys.modules.pop(mod, None)
    import edition as ED           # noqa: E402
    import tts_sentences as TS     # noqa: E402
    items = TS.plan_items()
    for m in items:
        m["file"] = fname(m["id"])
    out = WORK / (f"tts_manifest_t30.json" if lang == "vi" else f"tts_manifest_{lang.upper()}_t30.json")
    out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    return out, items


def main():
    out, items = build("vi")
    print(f"{out.name}: {len(items)} câu")
    for lang in ("en", "ja"):
        out, items = build(lang)
        print(f"{out.name}: {len(items)} câu")


if __name__ == "__main__":
    main()
