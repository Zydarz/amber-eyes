# -*- coding: utf-8 -*-
"""Soi gia tri field cap clip cua spec Tap06 v2 voi spec v1 (backup) va Tap05 v2.

Dung: py -3 .work/_tk06_inspect_spec_v2.py
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
BK = HERE / "_cu" / "spec_tk06_v2_20261130_1900"

for tag, f in (("Tap06", "KE_HOACH_CLIP_TAP06.md"), ("Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
               ("Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md")):
    print("\n" + "=" * 70)
    print(tag)
    print("=" * 70)
    v1 = json.loads((BK / ("%s_SPEC_AUDIO_CLIP_TAP06.json" % tag)).read_text(encoding="utf-8-sig"))
    v2 = json.loads((TIK / tag / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    print("_readme v2: %s" % v2["_readme"][:200])
    print("_measured_rates v1=%s" % v1["_measured_rates"])
    print("_measured_rates v2=%s" % v2["_measured_rates"])
    for cid in sorted(v2["clips"]):
        c1, c2 = v1["clips"][cid], v2["clips"][cid]
        print("\n%s  title v1=%r" % (cid, c1["title"]))
        print("    title v2=%r" % c2["title"])
        print("    theme v1=%r" % c1["theme"])
        print("    theme v2=%r" % c2["theme"])
        print("    signs v1=%s  v2=%s" % (c1["signs"], c2["signs"]))
        print("    bgm   v1=%s  v2=%s" % (c1["bgm"], c2["bgm"]))
        print("    lines v1=%d  v2=%d   est v1=%s s  v2=%s s"
              % (len(c1["lines"]), len(c2["lines"]), c1["total_est_duration_s"], c2["est_duration_s"]))
        print("    bg v1: %s" % [l["bg"] for l in c1["lines"]])
        print("    bg v2: %s" % [l["bg"] for l in c2["lines"]])

# So sanh phan bo nen toan tap Tap06 v2 voi Tap05 v2 (H22 cap tap)
print("\n" + "=" * 70)
print("PHO BO NEN TOAN TAP (H22 cap 'tap')")
print("=" * 70)
for tag, spec_fn in (("Tap06", "SPEC_AUDIO_CLIP_TAP06.json"), ("Tap06_EN", "SPEC_AUDIO_CLIP_TAP06.json"),
                     ("Tap06_JA", "SPEC_AUDIO_CLIP_TAP06.json"), ("Tap05", "SPEC_AUDIO_CLIP_TAP05.json"),
                     ("Tap05_EN", "SPEC_AUDIO_CLIP_TAP05.json"), ("Tap05_JA", "SPEC_AUDIO_CLIP_TAP05.json")):
    d = TIK / tag
    if not (d / spec_fn).exists():
        continue
    sp = json.loads((d / spec_fn).read_text(encoding="utf-8-sig"))
    per = {}
    for cid, c in sp["clips"].items():
        for l in c["lines"]:
            per[l["bg"]] = per.get(l["bg"], 0) + 1
    over = {b: n for b, n in sorted(per.items(), key=lambda x: -x[1]) if n > 3}
    print("%-9s nen=%2d · n nen >=4 shot ca tap: %s" % (tag, len(per), over if over else "khong co"))
