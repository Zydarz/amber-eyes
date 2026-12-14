# -*- coding: utf-8 -*-
"""Xac nhan bo nen doc 9:16 can sinh cho Tap 18 TikTok."""
import json
import os
import re
import sys
from collections import OrderedDict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"D:/TEST/Gax/amber-eyes"
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")


def rd(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


def spec_bgs(tag, d):
    j = json.loads(rd(os.path.join(TIK, d, "SPEC_AUDIO_CLIP_TAP18.json")))
    out = OrderedDict()
    for cid in sorted(j["clips"].keys()):
        for ln in j["clips"][cid]["lines"]:
            bg = ln.get("bg")
            if bg:
                out.setdefault(bg, []).append((cid, ln["code"], ln.get("text", "")))
    return out


vi = spec_bgs("VI", "Tap18")
en = spec_bgs("EN", "Tap18_EN")
ja = spec_bgs("JA", "Tap18_JA")

print("SPEC bg counts: VI=%d EN=%d JA=%d" % (len(vi), len(en), len(ja)))
print("VI == EN ?", list(vi.keys()) == list(en.keys()))
print("VI == JA ?", list(vi.keys()) == list(ja.keys()))
print("union VI|EN|JA =", len(set(vi) | set(en) | set(ja)))

# md plan VI
md = rd(os.path.join(TIK, "Tap18", "KE_HOACH_CLIP_TAP18.md"))
md_names = []
for m in re.finditer(r"`(t18_[a-z0-9_]+)`", md):
    if m.group(1) not in md_names:
        md_names.append(m.group(1))
print("\nmd plan VI unique t18_* =", len(md_names))
print("  md - spec:", sorted(set(md_names) - set(vi)))
print("  spec - md:", sorted(set(vi) - set(md_names)))

# bg jobs
jobs = {}
for f in ("bg_jobs_tap18.json", "bg_jobs_tap18_new61.json"):
    arr = json.loads(rd(os.path.join(ROOT, ".work", f)))
    for a in arr:
        jobs.setdefault(a["name"], a)
print("\nbg_jobs union =", len(jobs))
print("  spec names missing a bg_job:", sorted(set(vi) - set(jobs)))

# Danh sach anh md
danh = rd(os.path.join(ROOT, "02_SAN_XUAT", "Ho_So_Toi_Pham", "Tap18", "Danh_Sach_Anh_Tap18.md"))
danh_names = set(re.findall(r"`(t18_[a-z0-9_]+)\.png`", danh))
print("\nDanh_Sach_Anh_Tap18.md names =", len(danh_names))
print("  spec names missing in danh sach:", sorted(set(vi) - danh_names))

# assets/bg existing
import glob
have = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "assets", "bg", "t18_*"))}
print("\nassets/bg t18_* present:", len(have), sorted(have)[:5])
have17 = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "assets", "bg", "tk17_*"))}
print("assets/bg tk17_* present:", len(have17))

print("\n--- ORDERED LIST (theo clip) ---")
for i, (bg, uses) in enumerate(vi.items(), 1):
    j = jobs.get(bg)
    print("%2d. %-56s clip=%s  %s" % (i, bg, uses[0][0], "JOB" if j else "NO-JOB"))

print("\n--- PROMPT cua 3 mau dau ---")
for bg in list(vi.keys())[:3]:
    j = jobs.get(bg)
    if j:
        print("\n[%s]\n desc: %s\n prompt: %s" % (bg, j.get("desc"), j.get("prompt")))

# luu danh sach
with open(os.path.join(ROOT, ".work", "_tk_t18_bg_list.json"), "w", encoding="utf-8") as f:
    json.dump({"spec_order": [{"name": b, "uses": u, "job": jobs.get(b)} for b, u in vi.items()]},
              f, ensure_ascii=False, indent=1)
print("\nsaved .work/_tk_t18_bg_list.json")
