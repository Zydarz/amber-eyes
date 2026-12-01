# -*- coding: utf-8 -*-
"""QC nen DOC 9:16 Tap 06 sau khi sinh AI that (kich ban v2).

Do bang GRAYSCALE L (cung cach QC chinh cua kenh):
  · hook  y 270-730  <= 58
  · sub   y 996-1254 <= 72
  · x 120-780 (vung chu an toan TikTok)
  · khong dong nao > 70% pixel vuot nguong sang 120
Kiem tra them: kich thuoc 1080x1920 + token trong ke hoach/spec da co file that
+ H22 (mot nen toi da 3 shot/clip) theo bang shot kich ban v2.

usage: py -3 .work/_tk_qc_bg_t06_v2.py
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
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
DST = ROOT / "assets" / "bg"

HOOK = (270, 730)
SUB = (996, 1254)
SX0, SX1 = 120, 780
T_HOOK, T_SUB = 58.0, 72.0
STREAK_TH, STREAK_PCT = 120, 0.70

MAP = json.loads((HERE / "_tk06_v2_map.json").read_text(encoding="utf-8"))
NEED = sorted(MAP["VI"]["per_bg"].keys())

print("=== 1. DO TU DONG (grayscale L) · 23 nen can dung cho kich ban v2 ===")
rows = []
bad = 0
for name in NEED:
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

print("%-42s %-9s %-10s %7s %7s %7s" % ("nen", "kq", "size", "hook", "sub", "streak"))
for r in rows:
    print("%-42s %-9s %-10s %7s %7s %7s" % r)
print("\nVI PHAM DO TU DONG: %d / %d" % (bad, len(NEED)))

print("\n=== 2. TOKEN TRONG KE HOACH / SPEC ===")
for d, fn in (("Tap06", "KE_HOACH_CLIP_TAP06.md"), ("Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
              ("Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md"),
              ("Tap06", "SPEC_AUDIO_CLIP_TAP06.json"), ("Tap06_EN", "SPEC_AUDIO_CLIP_TAP06.json"),
              ("Tap06_JA", "SPEC_AUDIO_CLIP_TAP06.json")):
    p = TIK / d / fn
    txt = p.read_text(encoding="utf-8-sig")
    toks = set(re.findall(r"tk06_[a-z0-9_]+", txt))
    ngoai = sorted(t for t in toks if t not in NEED)
    thieu = sorted(t for t in toks if not (DST / (t + ".png")).exists())
    print("%-38s token=%2d · ngoai=%s · thieu file=%s"
          % (d + "/" + fn, len(toks), ngoai or "-", thieu or "-"))

print("\n=== 3. H22 (theo clip) tren bang shot kich ban v2 ===")
viol = 0
for lang in ("VI", "EN", "JA"):
    m = MAP[lang]
    for clip, bgd in m["per_clip_bg"].items():
        for bg, ids in bgd.items():
            if len(ids) > 3:
                viol += 1
                print("  VI PHAM %s %s %s: %d shot" % (lang, clip, bg, len(ids)))
    over = {b: len(v) for b, v in m["per_bg"].items() if len(v) > 3}
    print("  %s: nen >=4 shot ca tap: %s" % (lang, over if over else "khong co"))
print("  TONG VI PHAM H22 (theo clip):", viol)

print("\n=== 4. NEN TREN DIA KHONG DUNG TRONG V2 (H22(a): 0 anh thua) ===")
allbg = sorted(p.stem for p in DST.glob("tk06_*.png"))
unused = [b for b in allbg if b not in NEED]
print("  ", unused if unused else "khong co")
