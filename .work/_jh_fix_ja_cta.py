#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sua 3 loi trong ban JA cua tap Tin nong Jensen Huang (07/12/2026).

1) CTA tieng Viet con lot sang file JA: "全編をYouTubeで — link trong bio"
   -> "全編をYouTubeで公開中 — プロフィールのリンクから" (cung khuon voi cac tap JA khac).
   Sua o NGUON: .work/_jh_tk_caption_meta.json (caption) + .work/_jh_tk_desc.py (mo ta).
2) Ten rieng "Huang" trong ban JA viet xen hai kieu: ファン va フアン.
   Caption da ban giao + hashtag + SRT tap dai deu dung フアン => chuan hoa mo ta theo フアン.

KHONG sua truc tiep file .txt ket qua — chi sua file nguon, roi chay lai script sinh.

usage: py -3 .work/_jh_fix_ja_cta.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / ".work"

JA_CTA = "全編をYouTubeで公開中 — プロフィールのリンクから"
OLD_CTA = "全編をYouTubeで — link trong bio"

# ---- 1a. caption meta -------------------------------------------------
mp = W / "_jh_tk_caption_meta.json"
raw = mp.read_text(encoding="utf-8")
n_old = raw.count(OLD_CTA)
raw = raw.replace(OLD_CTA, JA_CTA)
mp.write_text(raw, encoding="utf-8", newline="\n")
meta = json.loads(raw)
n_meta = sum(1 for c in meta.values() if c["ja"]["yt"] == JA_CTA)
print("caption_meta: thay %d chuoi 'link trong bio' | %d/8 clip co CTA JA chuan" % (n_old, n_meta))

# ---- 1b. script sinh mo ta -------------------------------------------
dp = W / "_jh_tk_desc.py"
t = dp.read_text(encoding="utf-8")
before = t
t = t.replace('"ja": "📺 %s"' % OLD_CTA, '"ja": "📺 %s"' % JA_CTA)
t = t.replace(OLD_CTA, JA_CTA)
dp.write_text(t, encoding="utf-8", newline="\n")
print("desc script: doi CTA JA =", (t != before))

# ---- 2. chuan hoa フアン trong nguon mo ta JA -------------------------
jp = W / "_jh_desc_ja.py"
s = jp.read_text(encoding="utf-8")
n_small = s.count("ファン")
s = s.replace("ファン", "フアン")
jp.write_text(s, encoding="utf-8", newline="\n")
print("desc_ja: thay %d chuoi 'ファン' -> 'フアン'" % n_small)

# ---- 3. kiem tra con sot trong cac file nguon khac -------------------
leftover = []
for f in list(W.glob("_jh_*.py")) + list(W.glob("_jh_*.json")):
    try:
        txt = f.read_text(encoding="utf-8")
    except Exception:  # noqa: BLE001
        continue
    if "link trong bio" in txt and f.name not in ("_jh_desc_vi.py",):
        leftover.append(f.name)
print("con sot 'link trong bio' trong file nguon JA-cap:", leftover if leftover else "khong co")
