#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra caption + mo ta dai 24 clip khop voi timeline that."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D = pathlib.Path(r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang")

bad = []
for lang in ("vi", "en", "ja"):
    for k in range(1, 9):
        p = D / lang / f"Caption_TK{k}.txt"
        m = D / lang / f"MoTa_Dai_TK{k}.txt"
        if not p.exists():
            bad.append(f"{lang}/TK{k}: THIEU Caption")
            continue
        if not m.exists():
            bad.append(f"{lang}/TK{k}: THIEU MoTa_Dai")
        t = p.read_text(encoding="utf-8")
        mo = m.read_text(encoding="utf-8") if m.exists() else ""
        tl = json.loads((D / lang / f"TK{k}_timeline.json").read_text(encoding="utf-8"))["total"]
        dan = t.split("---")[0]
        if not any(t in dan for t in ("AIGC", "do AI tạo", "AI-generated", "AI generated",
                                      "AI assistance", "AIが生成")):
            bad.append(f"{lang}/TK{k}: phan dan thieu nhan AIGC")
        if "---" not in t:
            bad.append(f"{lang}/TK{k}: thieu khoi ghi-chu-khi-dang")
        if dan.count("#") < 4:
            bad.append(f"{lang}/TK{k}: it hashtag ({dan.count('#')})")
        if len(dan) > 2200:
            bad.append(f"{lang}/TK{k}: phan dan qua 2200 ky tu ({len(dan)})")
        if len(mo) > 5000:
            bad.append(f"{lang}/TK{k}: mo ta qua 5000 ky tu ({len(mo)})")
        if f"{tl:.1f}" not in t and f"{tl:.2f}" not in t:
            bad.append(f"{lang}/TK{k}: caption khong ghi dung thoi luong {tl:.2f}s")
        if "#AmberEyes" not in dan:
            bad.append(f"{lang}/TK{k}: thieu #AmberEyes")

print("VAN DE:", len(bad))
for b in bad:
    print("  -", b)
if not bad:
    print("  (khong co) — 24/24 caption + mo ta dat")
