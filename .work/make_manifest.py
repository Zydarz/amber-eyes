#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh manifest TTS cho MỘT tập (3 ngôn ngữ) — .work/tts_manifest_tXX[_EN|_JA].json (bản chung từ make_manifest_t31.py, 11/12/2026)

Bản EN/JA dùng chung mã câu với bản VI (AGENTS: bản EN dùng lại diễn xuất của bản VN
qua cơ chế VN_MANIFEST trong edition.py) ⇒ file manifest VI phải có TRƯỚC.

  AE_EP=37 py -3 .work/make_manifest.py      # vi -> en -> ja ; file cu bi ghi de -> tu sao luu .work/_cu/manifest_tXX_<ngay>/
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))
EPN = "%02d" % int(os.environ["AE_EP"])


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def build(lang):
    os.environ["AE_EP"] = EPN
    os.environ["AE_LANG"] = lang
    for mod in ("edition", "tts_sentences"):
        sys.modules.pop(mod, None)
    import edition as ED           # noqa: E402
    import tts_sentences as TS     # noqa: E402
    items = TS.plan_items()
    for m in items:
        m["file"] = fname(m["id"])
    out = WORK / (f"tts_manifest_t{EPN}.json" if lang == "vi" else f"tts_manifest_{lang.upper()}_t{EPN}.json")
    out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    return out, items


def main():
    import shutil, time
    bk = WORK / "_cu" / f"manifest_t{EPN}_{time.strftime('%Y%m%d_%H%M%S')}"
    for p in WORK.glob(f"tts_manifest*_t{EPN}.json"):
        bk.mkdir(parents=True, exist_ok=True); shutil.copy2(p, bk / p.name); print("sao luu", p.name, "->", bk)
    out, items = build("vi")
    print(f"{out.name}: {len(items)} câu")
    for lang in ("en", "ja"):
        out, items = build(lang)
        print(f"{out.name}: {len(items)} câu")


if __name__ == "__main__":
    main()
