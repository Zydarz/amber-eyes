# -*- coding: utf-8 -*-
"""Kiem tra cuoi bo nen DOC 9:16 Tap 05 (ban 2) — 35 nen.

A. Nen: kich thuoc 1080x1920 + nguong vung chu (L) + vet ngang
B. Phu shot x 3 ngon ngu (theo spec hien tai: VI 50 dong, EN/JA 54 dong)
C. H22: nen <=3 shot va <=30 s trong tung clip
D. provenance: 35 dong tk05_ + truong bat buoc

usage: py -3 .work/_tk_verify_final_t05_v2.py
"""
import collections
import json
import pathlib
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _tk_src_t05_v2 import SCENES  # noqa: E402

ROOT = HERE.parent
DST = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"
BASE = ROOT / "02_SAN_XUAT" / "TIKTOK"

HOOK = (270, 730)
SUB = (996, 1254)
SX0, SX1 = 120, 780
TH = 120
T_HOOK, T_SUB, T_STREAK = 58.0, 72.0, 0.70

NAMES = [s[0] for s in SCENES]
print("=== A. NEN DOC (%d) ===" % len(NAMES))
bad = []
rows = []
for name in NAMES:
    p = DST / ("%s.png" % name)
    if not p.exists():
        bad.append((name, "THIEU FILE"))
        continue
    with Image.open(p) as im:
        size = im.size
        g = np.asarray(im.convert("L"), dtype=np.float32)
    if size != (1080, 1920):
        bad.append((name, "SAI KICH THUOC %s" % (size,)))
        continue
    hook = float(g[HOOK[0]:HOOK[1], SX0:SX1].mean())
    sub = float(g[SUB[0]:SUB[1], SX0:SX1].mean())
    hook_streak = float((g[HOOK[0]:HOOK[1], SX0:SX1] > TH).mean(axis=1).max())
    sub_streak = float((g[SUB[0]:SUB[1], SX0:SX1] > TH).mean(axis=1).max())
    streak = max(hook_streak, sub_streak)
    ok = hook <= T_HOOK and sub <= T_SUB and streak <= T_STREAK
    if not ok:
        bad.append((name, "hook=%.1f sub=%.1f streak=%.2f" % (hook, sub, streak)))
    rows.append((name, hook, sub, streak, ok))
print("%-38s %7s %7s %7s  %s" % ("nen", "hook", "sub", "streak", "trang thai"))
for r in rows:
    print("%-38s %7.1f %7.1f %7.2f  %s" % (r[0], r[1], r[2], r[3], "OK" if r[4] else "FAIL"))
if rows:
    print("TB hook=%.1f · TB sub=%.1f" % (np.mean([r[1] for r in rows]),
                                         np.mean([r[2] for r in rows])))

print("\n=== B. PHU SHOT x 3 NGON NGU ===")
for d in ("Tap05", "Tap05_EN", "Tap05_JA"):
    sp = json.loads((BASE / d / "SPEC_AUDIO_CLIP_TAP05.json").read_text(encoding="utf-8"))
    rates = sp.get("_measured_rates") or {}
    miss, n = [], 0
    per = collections.Counter()
    dur = collections.defaultdict(float)
    for ck, c in sp["clips"].items():
        for ln in c["lines"]:
            n += 1
            per[ln["bg"]] += 1
            secs = ln.get("est_duration_s")
            if secs is None:
                # _measured_rates = GIAY / TU (vd H = 0.2963 s/tu) + pause_after
                w = len((ln.get("text") or "").split())
                r = rates.get(ln.get("role"), 0.27) or 0.27
                secs = w * r + float(ln.get("pause_after") or 0)
            dur[(ck, ln["bg"])] += float(secs)
            if not (DST / (ln["bg"] + ".png")).exists():
                miss.append((ck, ln.get("id") or ln.get("clip_line_id"), ln["bg"]))
    mx = max(per.values())
    print("%-9s shot=%d · nen duy nhat=%d · thieu file=%d · max shot/nen=%d"
          % (d, n, len(per), len(miss), mx))
    for m in miss:
        print("     THIEU:", m)

print("\n=== C. H22 (theo clip) ===")
viol = 0
for d in ("Tap05", "Tap05_EN", "Tap05_JA"):
    sp = json.loads((BASE / d / "SPEC_AUDIO_CLIP_TAP05.json").read_text(encoding="utf-8"))
    rates = sp.get("_measured_rates") or {}
    for ck, c in sp["clips"].items():
        per = collections.defaultdict(list)
        for ln in c["lines"]:
            secs = ln.get("est_duration_s")
            if secs is None:
                # _measured_rates = GIAY / TU (vd H = 0.2963 s/tu) + pause_after
                w = len((ln.get("text") or "").split())
                r = rates.get(ln.get("role"), 0.27) or 0.27
                secs = w * r + float(ln.get("pause_after") or 0)
            per[ln["bg"]].append(float(secs))
        for bg, secs in per.items():
            if len(secs) > 3 or sum(secs) > 30:
                viol += 1
                print("  VI PHAM %-9s %-6s %-34s %2d shot %6.1f s"
                      % (d, ck, bg, len(secs), sum(secs)))
print("  tong vi pham:", viol)

print("\n=== D. PROVENANCE ===")
prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
tk05 = [it for it in items if "tk05_" in str(it.get("file", ""))]
need = {"assets/bg/%s.png" % n for n in NAMES}
have = {it.get("file") for it in tk05}
print("dong tk05_ trong provenance: %d · thieu dong: %s"
      % (len(tk05), sorted(need - have) if need - have else "khong co"))
for it in tk05:
    for k in ("cong_cu", "ngay", "dieu_khoan", "kiem_tra_thuong_mai"):
        if not it.get(k):
            print("  THIEU truong %-20s %s" % (k, it.get("file")))

print("\n=== E. KET LUA ===")
if bad:
    print("LOI (%d):" % len(bad))
    for n, m in bad:
        print("  %-38s %s" % (n, m))
else:
    print("%d nen: kich thuoc dung 1080x1920, nguong vung chu dat, khong vet ngang" % len(rows))
print("H22:", "DAT" if viol == 0 else "TRUOT (%d)" % viol)
