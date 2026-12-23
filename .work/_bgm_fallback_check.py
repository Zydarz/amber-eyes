# -*- coding: utf-8 -*-
"""Kiem tra logic fallback BGM: Tap15/16 phai dung file SPEC (khong doi),
Tap17/18 phai map sang track co san. Khong dung GPU, khong goi ffmpeg.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "kaggle_voxcpm" / "tk"))
from tk_common import BGM_FALLBACK, TIK  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
HAVE = {p.name for p in (ROOT / "assets" / "bgm").iterdir() if p.is_file()}

ok = True
for ep in ["15", "16", "17", "18"]:
    spec = json.loads((TIK / ("Tap" + ep) / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")).read_text(encoding="utf-8"))
    fb = BGM_FALLBACK.get(ep, {})
    print("=" * 62)
    print("TAP", ep)
    for cid in sorted(spec["clips"], key=lambda x: int(x[2:])):
        want = spec["clips"][cid].get("bgm")
        if want in HAVE:
            used, note = want, "SPEC (file co san)"
        elif fb.get(cid) in HAVE:
            used, note = fb[cid], "FALLBACK"
        else:
            used, note = None, "!! KHONG CO BGM"
        if used is None:
            ok = False
        flag = "" if used == want else "   <-- thay doi"
        print("  %s  spec=%-26s dung=%-26s %s%s" % (cid, want, used or "-", note, flag))

print()
print("KET LUAN:", "OK" if ok else "LOI — clip khong co BGM")
sys.exit(0 if ok else 1)
