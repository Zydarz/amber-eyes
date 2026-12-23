# -*- coding: utf-8 -*-
"""Kiem tra cau truc spec Tap17/Tap18 (3 ngon ngu) cho dung build_master/qc/report."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

for ep in ("17", "18"):
    for lang, folder in (("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")):
        f = TIK / folder / f"SPEC_AUDIO_CLIP_TAP{ep}.json"
        if not f.exists():
            print(f"THIEU {f}")
            continue
        spec = json.loads(f.read_text(encoding="utf-8"))
        clips = spec.get("clips")
        kind = type(clips).__name__
        if isinstance(clips, dict):
            keys = list(clips)
        else:
            keys = [c.get("id") or c.get("clip") for c in clips]
        print(f"TK{ep} {lang}: clips={kind} keys={keys}")
        first = clips[keys[0]] if isinstance(clips, dict) else clips[0]
        lines = first.get("lines", [])
        print(f"    line[0] keys={sorted(lines[0].keys())}")
        print(f"    line[0] = {json.dumps(lines[0], ensure_ascii=False)[:220]}")
        bgms = []
        for cid in keys:
            c = clips[cid] if isinstance(clips, dict) else next(x for x in clips if (x.get('id') or x.get('clip')) == cid)
            bgms.append((cid, c.get("bgm"), len(c.get("lines", []))))
        for b in bgms:
            print(f"    {b[0]}: bgm={b[1]} lines={b[2]}")
        print()
