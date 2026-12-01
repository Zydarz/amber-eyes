# -*- coding: utf-8 -*-
"""In bang shot cua kich ban v2 (VI/EN/JA) — kiem tra so cot + gia tri cot Source."""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
B = pathlib.Path("D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK")

FILES = [
    ("VI", "Tap06", "KE_HOACH_CLIP_TAP06.md"),
    ("EN", "Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
    ("JA", "Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md"),
]

ROW = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|(.*)\|\s*$")

for lang, d, fn in FILES:
    print("=" * 24, lang, fn)
    t = (B / d / fn).read_text(encoding="utf-8-sig")
    n = 0
    for ln in t.splitlines():
        m = ROW.match(ln)
        if not m:
            continue
        n += 1
        cells = [c.strip() for c in m.group(3).split("|")]
        if n <= 3:
            print("  ncells=%d" % len(cells))
            for i, c in enumerate(cells):
                print("     [%d] %s" % (i, c[:78]))
    print("  -> total rows:", n)
