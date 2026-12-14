# -*- coding: utf-8 -*-
"""Cau truc SPEC_AUDIO_CLIP_TAP16.json + shots_t16.json + ho so Tap16."""
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = r"D:/TEST/Gax/amber-eyes"

sp = json.loads(io.open(ROOT + "/02_SAN_XUAT/TIKTOK/Tap16/SPEC_AUDIO_CLIP_TAP16.json", encoding="utf-8-sig").read())
print("readme:", sp["_readme"])
print("episode:", sp["_episode"], "|", sp["_title"])
clips = sp["clips"]
print("clips:", type(clips), len(clips))
if isinstance(clips, dict):
    k = list(clips.keys())[0]
    print("clip key sample:", k, type(clips[k]))
    print(json.dumps(clips[k], ensure_ascii=False, indent=1)[:1500])
elif isinstance(clips, list):
    print(json.dumps(clips[0], ensure_ascii=False, indent=1)[:1500])

print("\n--- shots_t16.json ---")
sh = json.loads(io.open(ROOT + "/.work/shots_t16.json", encoding="utf-8-sig").read())
print(type(sh), len(sh))
if isinstance(sh, dict):
    print("keys:", list(sh.keys())[:10])
    for k in list(sh.keys())[:3]:
        print(k, "->", json.dumps(sh[k], ensure_ascii=False)[:300])
elif isinstance(sh, list):
    print(json.dumps(sh[0], ensure_ascii=False, indent=1)[:800])

print("\n--- Ho_So_Toi_Pham/Tap16 ---")
d = ROOT + "/02_SAN_XUAT/Ho_So_Toi_Pham/Tap16"
if os.path.isdir(d):
    for f in sorted(os.listdir(d)):
        print("  ", f, os.path.getsize(os.path.join(d, f)))
else:
    print("KHONG CO thu muc")
