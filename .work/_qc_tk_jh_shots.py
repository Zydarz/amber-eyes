#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra bang shot phu day du cau cho 8 clip TikTok JH (H28).
Moi dong = 1 shot = 1 anh; cau lien nhau. Khong duoc trung/thieu/an lap.
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTMD = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang" / "Bang_Shot_Anh_Clip_JensenHuang.md"
BG = ROOT / "assets" / "bg"

rows = [ln for ln in SHOTMD.read_text(encoding="utf-8").splitlines()
        if re.match(r"\|\s*\d+\s*\|\s*`TK\d\.01#", ln)]
per, bg_per = {}, {}
PAT = re.compile(r"\|\s*(\d+)\s*\|\s*`TK(\d)\.01#(\d+)(?:\.\.TK\d\.01#(\d+))?`\s*\|\s*(\w+)\s*\|\s*([\d.]+)\s*\|\s*`([^`]+)`")
for ln in rows:
    m = PAT.match(ln)
    if not m:
        print("KHONG PARSE:", ln[:90])
        continue
    clip = "TK" + m.group(2)
    a = int(m.group(3))
    b = int(m.group(4) or m.group(3))
    per.setdefault(clip, []).extend(range(a, b + 1))
    bg_per.setdefault(clip, []).append(m.group(7))

# so cau that tu timeline (nguon su that)
import json
B = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"
allok = True
for lang in ("vi", "en", "ja"):
    for k in range(1, 9):
        tl = B / lang / f"TK{k}_timeline.json"
        if not tl.exists():
            continue
        n = len(json.loads(tl.read_text(encoding="utf-8"))["sentences"])
        clip = f"TK{k}"
        cov = per.get(clip, [])
        exp = list(range(1, n + 1))
        trung = len(cov) != len(set(cov))
        thieu = sorted(set(exp) - set(cov))
        thua = sorted(set(cov) - set(exp))
        an = [b for b in bg_per.get(clip, []) if not (BG / (b + ".png")).exists()]
        ok = not trung and not thieu and not thua and not an
        allok &= ok
        print(f"{lang}/{clip}: cau 1..{n} nshot={len(cov)} nen={len(set(bg_per.get(clip,[])))}/{len(bg_per.get(clip,[]))} "
              f"trung={trung} thieu={thieu} thua={thua} thieu_anh={an} {'OK' if ok else 'LOI'}")
print("PHU SHOT DAY DU:", "OK" if allok else "LOI")
