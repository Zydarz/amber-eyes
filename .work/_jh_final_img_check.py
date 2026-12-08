#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xac nhan cuoi: 64 nen dung kich thuoc + bang shot phu 100 % cau (H28)."""
import pathlib
import re
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
SHOTMD = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang" / "Bang_Shot_Anh_Clip_JensenHuang.md"

txt = SHOTMD.read_text(encoding="utf-8")
rows = re.findall(r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|\s*([HDCN]\d?)\s*\|\s*([\d.]+)\s*\|\s*`([^`]+)`\s*\|", txt, re.M)
print("dong shot trong bang:", len(rows))

by_clip = {}
covered = []
for num, sent, role, dur, bg in rows:
    m = re.match(r"TK(\d+)\.", sent)
    clip = "TK" + m.group(1)
    by_clip.setdefault(clip, []).append(bg)
    for part in sent.split(".."):
        mm = re.match(r"TK(\d+)\.(\d+)#(\d+)$", part.strip())
        if mm:
            covered.append((clip, int(mm.group(2)), int(mm.group(3))))

allbg = sorted({b for v in by_clip.values() for b in v})
have = {p.stem for p in BG.glob("jhtk_*.png")}
missing = [b for b in allbg if b not in have]
orphan = sorted(have - set(allbg))
print("so nen dung trong bang:", len(allbg))
print("so file jhtk_*.png      :", len(have))
print("THIEU file anh          :", len(missing), missing)
print("anh thua (khong dung)   :", len(orphan), orphan)

baddim = []
for b in allbg:
    p = BG / (b + ".png")
    if not p.exists():
        continue
    with Image.open(p) as im:
        if im.size != (1080, 1920):
            baddim.append((b, im.size))
print("sai kich thuoc          :", len(baddim), baddim)

# phu cau: moi clip phai phu day du cac cau 1..N, khong trung
allok = True
for clip in sorted(by_clip, key=lambda c: int(c[2:])):
    items = sorted([c for c in covered if c[0] == clip])
    n = max(i[2] for i in items)
    idxs = [i[2] for i in items]
    dup = len(idxs) != len(set(idxs))
    gap = sorted(set(range(1, n + 1)) - set(idxs))
    ok = (not dup) and (not gap)
    allok = allok and ok
    print("  %-5s cau 1..%-3d nen=%-2d trung=%s thieu=%s %s"
          % (clip, n, len(set(by_clip[clip])), dup, gap, "OK" if ok else "LOI"))
print("\nKET LUA:", "64/64 nen dung, bang shot phu 100 % cau, 0 trung, 0 thieu"
      if (allok and not missing and not orphan and not baddim and len(have) == 64)
      else "CO VAN DE")
