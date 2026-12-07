# -*- coding: utf-8 -*-
"""Đối chiếu mapping 28 nền dọc Tap10 với KE_HOACH_CLIP_TAP10.md.

- nen theo ke hoach (t10_*) -> co file tk10_* tren dia hay chua
- file tk10_* tren dia co bi thua (khong clip nao dung) hay khong
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MD = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK", "Tap10", "KE_HOACH_CLIP_TAP10.md")
BG = os.path.join(ROOT, "assets", "bg")

BG_RE = re.compile(r"`(t10_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)

txt = open(MD, encoding="utf-8").read()
heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
use = collections.defaultdict(list)
codes = []
for i, (pos, clip) in enumerate(heads):
    end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
    for line in txt[pos:end].splitlines():
        m = SHOT_RE.match(line.strip())
        if not m:
            continue
        b = BG_RE.findall(line)
        if b:
            codes.append(b[0])
            use[b[0]].append("%s#%s" % (m.group(1), m.group(2)))

codes_u = []
for c in codes:
    if c not in codes_u:
        codes_u.append(c)

have = sorted(f[:-4] for f in os.listdir(BG) if f.startswith("tk10_") and f.endswith(".png"))
print("nen theo ke hoach : %d" % len(codes_u))
print("file tk10_ tren dia: %d" % len(have))

orphan = [h for h in have if ("t10_" + h[5:]) not in codes_u]  # "tk10_" = 5 ky tu
print("file thua (khong clip nao dung): %s" % (", ".join(orphan) if orphan else "khong co"))

missing = [c for c in codes_u if not os.path.exists(os.path.join(BG, "tk10_" + c[4:] + ".png"))]
print("THIEU %d:" % len(missing))
for c in missing:
    print("   - %-42s -> tk10_%-44s shot: %s" % (c, c[4:], ", ".join(use[c][:8])))
