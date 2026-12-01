# -*- coding: utf-8 -*-
"""QC nen doc TikTok Tap 07 v2 (12 nen moi) + doi chieu ca 3 ngon ngu.

Do bang GRAYSCALE L (cung cach QC chinh cua kenh):
  · hook  y 270-730  <= 58
  · sub   y 996-1254 <= 72
  · x 120-780 (vung chu an toan TikTok)
  · khong dong nao > 70% pixel vuot nguong sang 120
Kiem tra them:
  · kich thuoc 1080x1920
  · token trong KE HOACH (bản mới 30/11) + SPEC: da co file that hay chua
  · H22: moi nen <= 3 shot VA <= 30 s / tap (theo SPEC)
  · anh thua tren dia (H22a)

usage: py -3 .work/_tk_qc_bg_t07_v2.py
"""
import collections
import json
import pathlib
import re
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _tk_src_t07_v2 import PAIRS  # noqa: E402

ROOT = HERE.parent
DST = ROOT / "assets" / "bg"
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

HOOK = (270, 730)
SUB = (996, 1254)
SX0, SX1 = 120, 780
T_HOOK, T_SUB = 58.0, 72.0
STREAK_TH, STREAK_PCT = 120, 0.70

print("=== 1. DO TU DONG · 12 nen moi Tap 07 v2 ===")
rows = []
bad = 0
for name, ref in PAIRS:
    p = DST / (name + ".png")
    if not p.exists():
        rows.append((name, "THIEU FILE", "", "", "", ""))
        bad += 1
        continue
    with Image.open(p) as im:
        size = im.size
        g = np.asarray(im.convert("L"), dtype=np.float32)
    hook = float(g[HOOK[0]:HOOK[1], SX0:SX1].mean())
    sub = float(g[SUB[0]:SUB[1], SX0:SX1].mean())
    streak = 0.0
    for y0, y1 in (HOOK, SUB):
        reg = g[y0:y1, SX0:SX1]
        if reg.size:
            streak = max(streak, float((reg > STREAK_TH).mean(axis=1).max()))
    ok = (size == (1080, 1920) and hook <= T_HOOK and sub <= T_SUB and streak <= STREAK_PCT)
    if not ok:
        bad += 1
    rows.append((name, "OK" if ok else "LOI", "%dx%d" % size,
                 "%.1f" % hook, "%.1f" % sub, "%.2f" % streak))

print("%-44s %-10s %-10s %7s %7s %7s" % ("nen", "kq", "size", "hook", "sub", "streak"))
for r in rows:
    print("%-44s %-10s %-10s %7s %7s %7s" % r)
print("\nVI PHAM / THIEU: %d / %d" % (bad, len(PAIRS)))

print("\n=== 2. TOKEN TRONG KE HOACH (ban moi 30/11) + SPEC ===")
plan_files = {
    "Tap07/KE_HOACH_CLIP_TAP07.md": None,
    "Tap07_EN/KE_HOACH_CLIP_TAP07_EN.md": None,
    "Tap07_JA/KE_HOACH_CLIP_TAP07_JA.md": None,
}
allplan = set()
for rel in plan_files:
    p = TIK / rel
    toks = set(re.findall(r"tk07_[a-z0-9_]+", p.read_text(encoding="utf-8-sig")))
    allplan |= toks
    thieu = sorted(t for t in toks if not (DST / (t + ".png")).exists())
    print("%-40s token=%2d · thieu file=%d %s" % (rel, len(toks), len(thieu), thieu or ""))

allspec = set()
for d in ("Tap07", "Tap07_EN", "Tap07_JA"):
    j = json.loads((TIK / d / "SPEC_AUDIO_CLIP_TAP07.json").read_text(encoding="utf-8"))
    for cn, c in j["clips"].items():
        for ln in c["lines"]:
            allspec.add(ln["bg"])
    toks = set(re.findall(r"tk07_[a-z0-9_]+",
                          (TIK / d / "SPEC_AUDIO_CLIP_TAP07.json").read_text(encoding="utf-8")))
    allspec |= toks
    thieu = sorted(t for t in toks if not (DST / (t + ".png")).exists())
    print("%-40s token=%2d · thieu file=%d %s" % ("%s/SPEC_AUDIO_CLIP_TAP07.json" % d,
                                                  len(toks), len(thieu), thieu or ""))

print("\n  KE HOACH (moi 30/11) union=%d · SPEC (cu 24/11) union=%d" % (len(allplan), len(allspec)))
print("  chi trong SPEC (cu, da bi kich ban moi bo):", sorted(allspec - allplan) or "-")
print("  chi trong KE HOACH (moi):", sorted(allplan - allspec) or "-")

print("\n=== 3. H22 (moi nen <= 3 shot VA <= 30 s / tap) theo SPEC ===")
for d in ("Tap07", "Tap07_EN", "Tap07_JA"):
    spec = json.loads((TIK / d / "SPEC_AUDIO_CLIP_TAP07.json").read_text(encoding="utf-8"))
    shots = collections.Counter()
    secs = collections.defaultdict(float)
    for cname, c in spec["clips"].items():
        total_chars = sum(len(ln["text"]) for ln in c["lines"]) or 1
        total_dur = c.get("estimated_duration", 0) or 0
        if not total_dur:
            continue
        for ln in c["lines"]:
            dur = total_dur * len(ln["text"]) / total_chars
            shots[ln["bg"]] += 1
            secs[ln["bg"]] += dur
    v = []
    for bg, n in shots.most_common():
        if n > 3 or secs[bg] > 30.0:
            v.append("%s (%d shot, %.1f s)" % (bg, n, secs[bg]))
    print("  %-10s nen=%d · VI PHAM: %s" % (d, len(shots), "; ".join(v) if v else "khong co"))

print("\n=== 4. H22(a): nen tk07 tren dia khong dung trong KE HOACH moi ===")
allbg = sorted(p.stem for p in DST.glob("tk07_*.png"))
unused = [b for b in allbg if b not in allplan]
print("  ", unused if unused else "khong co")

print("\n=== 5. KICH THUOC TOAN BO BO nen tk07 ===")
badsize = []
for b in allbg:
    with Image.open(DST / (b + ".png")) as im:
        if im.size != (1080, 1920):
            badsize.append((b, im.size))
print("  %d nen · sai kich thuoc: %s" % (len(allbg), badsize or "khong co"))
