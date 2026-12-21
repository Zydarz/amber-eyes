# -*- coding: utf-8 -*-
"""Đối chiếu toàn bộ BGM dùng trong spec TikTok với assets/bgm."""
import collections
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
have = {p.name for p in (ROOT / "assets" / "bgm").iterdir() if p.is_file()}

used = collections.defaultdict(list)
for d in sorted(TIK.iterdir()):
    if not d.is_dir():
        continue
    for f in d.glob("SPEC_AUDIO_CLIP_TAP*.json"):
        j = json.loads(f.read_text(encoding="utf-8"))
        clips = j.get("clips", {})
        if isinstance(clips, list):
            clips = {str(c.get("id") or c.get("clip")): c for c in clips
                     if isinstance(c, dict)}
        for cid, c in clips.items():
            if not isinstance(c, dict):
                continue
            b = (c or {}).get("bgm")
            if b:
                used[b].append(d.name + "/" + str(cid))

print("assets/bgm co:", len(have), "file")
for b in sorted(used):
    print(("OK   " if b in have else "THIEU"), b, len(used[b]), used[b][:3])
