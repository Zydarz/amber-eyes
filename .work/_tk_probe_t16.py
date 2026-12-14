# -*- coding: utf-8 -*-
"""Kiem tra ma nen t16_* trong ke hoach clip Tap16 (VI/EN/JA) vs bg_jobs_tap16.json."""
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"D:/TEST/Gax/amber-eyes"
PLANS = [
    "02_SAN_XUAT/TIKTOK/Tap16/KE_HOACH_CLIP_TAP16.md",
    "02_SAN_XUAT/TIKTOK/Tap16_EN/KE_HOACH_CLIP_TAP16_EN.md",
    "02_SAN_XUAT/TIKTOK/Tap16_JA/KE_HOACH_CLIP_TAP16_JA.md",
]
PAT = re.compile(r"`(t16_[a-z0-9_]+)`")

jobs = json.loads(io.open(ROOT + "/.work/bg_jobs_tap16.json", encoding="utf-8-sig").read())
names = {}
for j in jobs:
    names.setdefault(j["name"], j)
print("bg_jobs_tap16.json: %d job / %d ten duy nhat" % (len(jobs), len(names)))

per_lang = {}
for p in PLANS:
    try:
        t = io.open(ROOT + "/" + p, encoding="utf-8-sig").read()
    except Exception as e:  # noqa: BLE001
        print("MISS", p, e)
        continue
    got = []
    for m in PAT.findall(t):
        if m not in got:
            got.append(m)
    per_lang[p] = got
    print("%-60s -> %d ma" % (p, len(got)))

allc = []
for p, got in per_lang.items():
    for m in got:
        if m not in allc:
            allc.append(m)
print("\nTONG ma duy nhat (ca 3 ngon ngu): %d" % len(allc))

sigs = set((len(v), tuple(v)) for v in per_lang.values())
same = len(sigs) == 1
print("3 ngon ngu giong nhau (thu tu + tap): %s" % same)

missing = [m for m in allc if m not in names]
print("\nTHIEU trong bg_jobs_tap16.json: %d" % len(missing))
for m in missing:
    print("   ", m)

print("\n--- danh sach ma theo thu tu xuat hien ---")
for i, m in enumerate(allc, 1):
    j = names.get(m)
    print("%2d  %-58s %s" % (i, m, ("act%s | %s" % (j.get("act"), j.get("sentences"))) if j else "!!! KHONG CO MO TA"))

# SPEC json bg field
for lang, f in (("VI", "02_SAN_XUAT/TIKTOK/Tap16/SPEC_AUDIO_CLIP_TAP16.json"),
                ("EN", "02_SAN_XUAT/TIKTOK/Tap16_EN/SPEC_AUDIO_CLIP_TAP16.json"),
                ("JA", "02_SAN_XUAT/TIKTOK/Tap16_JA/SPEC_AUDIO_CLIP_TAP16.json")):
    sp = json.loads(io.open(ROOT + "/" + f, encoding="utf-8-sig").read())
    bg = set()
    if isinstance(sp, dict):
        for k, v in sp.items():
            if isinstance(v, list):
                for it in v:
                    if isinstance(it, dict) and isinstance(it.get("bg"), str):
                        bg.add(it["bg"])
    print("SPEC %s: %d ma bg" % (lang, len(bg)))
    globals()["spec_" + lang] = bg

if "spec_VI" in globals():
    print("\nspec VI == md VI ? %s" % (spec_VI == set(per_lang[PLANS[0]])))
    print("spec EN == md EN ? %s" % (spec_EN == set(per_lang.get(PLANS[1], []))))
    print("spec JA == md JA ? %s" % (spec_JA == set(per_lang.get(PLANS[2], []))))
    print("spec VI == spec JA ? %s | == spec EN ? %s" % (spec_VI == spec_JA, spec_VI == spec_EN))
