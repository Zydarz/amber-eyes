#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra khoa EPISODES["35"] cho 3 ngon ngu (VI/EN/JA) — key thieu se lam
KeyError luc render (build_video3.py doc EP["flag_hold_shots"] truc tiep)."""
import os
import sys
from pathlib import Path

W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REQUIRED = ["script", "dir", "plan", "master", "srt", "intro", "n_element", "n1", "n2",
            "case", "acting", "sfx_sheet", "mux_af", "roles_en", "roles_ja", "summary",
            "act1_cue", "bed", "sfx_cues", "click_cues", "cast", "combo", "inset",
            "bg2", "flag_hold_shots", "route_pins", "thumb", "thumb_bg", "title",
            "act_titles", "need"]

fail = False
for lang in ("vi", "en", "ja"):
    os.environ["AE_EP"] = "35"
    os.environ["AE_LANG"] = lang
    for m in list(sys.modules):
        if m == "edition":
            del sys.modules[m]
    import edition as ED
    miss = [k for k in REQUIRED if k not in ED.EP]
    extra_info = (f"intro={ED.INTRO_MOV.name} exists={ED.INTRO_MOV.exists()} | "
                  f"script={Path(ED.EP['script']).name} exists={Path(ED.EP['script']).exists()} | "
                  f"plan={ED.PLAN.name} exists={ED.PLAN.exists()} | "
                  f"thumb_bg={ED.EP['thumb_bg']} exists={(ED.ROOT / 'assets' / 'bg' / (ED.EP['thumb_bg'] + '.png')).exists()} | "
                  f"thumb={ED.EP['thumb']} | title_len={len(ED.EP['title'])} | "
                  f"acts={sorted(ED.EP['act_titles'])}")
    ok = not miss
    fail = fail or not ok
    print(f"[{'ĐẠT' if ok else 'TRƯỢT'}] {lang.upper()}  EP_DIR={ED.EP_DIR.name}")
    print("   " + extra_info)
    if miss:
        print("   THIẾU: " + ", ".join(miss))
    # kiểm tra asset intro
    if not ED.INTRO_MOV.exists():
        print("   THIẾU FILE INTRO: " + str(ED.INTRO_MOV))
        fail = True
    # font thumbnail
    fn = "YuGothB.ttc" if ED.JA else "segoeuib.ttf"
    fp = Path(r"C:\Windows\Fonts") / fn
    if not fp.exists():
        print("   THIẾU FONT THUMBNAIL: " + str(fp))
        fail = True

print("\n" + ("TẤT CẢ ĐỦ" if not fail else "THIẾU — sửa trước khi render"))
sys.exit(1 if fail else 0)
