# -*- coding: utf-8 -*-
"""Do dac biet cua bang shot trong kich ban v2 Tap 06 (VI/EN/JA) truoc khi sinh spec."""
import pathlib
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
B = pathlib.Path("D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK")
FILES = [
    ("VI", "Tap06", "KE_HOACH_CLIP_TAP06.md"),
    ("EN", "Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
    ("JA", "Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md"),
]
ROW = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|(.*)\|\s*$")

for lang, d, fn in FILES:
    t = (B / d / fn).read_text(encoding="utf-8-sig")
    lines = t.splitlines()
    roles, emos, spds, pauses, motions, srcs = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    pipes = []
    n = 0
    for ln in lines:
        m = ROW.match(ln)
        if not m:
            continue
        n += 1
        cells = [c.strip() for c in m.group(3).split("|")]
        roles[cells[0]] += 1
        emos[cells[1]] += 1
        spds[cells[2]] += 1
        pauses[cells[3]] += 1
        motions[cells[5]] += 1
        src = cells[7].strip("`").strip()
        srcs[src] += 1
        if len(cells) != 8:
            pipes.append((m.group(1), m.group(2), len(cells)))
        if "|" in cells[6]:
            pipes.append(("PIPE-IN-TEXT", m.group(1) + "." + m.group(2), cells[6][:50]))
    print("=" * 22, lang, fn)
    print("  rows            :", n)
    print("  roles           :", dict(roles))
    print("  emotions        :", dict(emos))
    print("  speeds          :", dict(spds))
    print("  pauses          :", sorted(pauses.items(), key=lambda kv: float(kv[0])))
    print("  motions         :", dict(motions))
    print("  sources (top12) :", dict(srcs.most_common(12)))
    print("  anomalies       :", pipes if pipes else "khong co")
    # header §2
    for ln in lines:
        if ln.startswith("### TK"):
            print("   HDR:", ln[:96])
    # §1 table row cho TK5
    for ln in lines:
        if ln.startswith("| **TK5**"):
            print("   S1 TK5:", ln[:150])
    print()
