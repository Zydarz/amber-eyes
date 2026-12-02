# -*- coding: utf-8 -*-
"""QC nen doc TikTok Tap 08 (assets/bg/tk08_*.png).

Cong do bang GRAYSCALE L (cung cach QC chinh cua kenh, giong Tap 07):
  · hook  y 270-730  <= 58
  · sub   y 996-1254 <= 72
  · x 120-780 (vung chu an toan TikTok)
  · khong dong nao > 70% pixel vuot nguong sang 120 (khong vet ngang)
Kiem tra them:
  · kich thuoc 1080x1920
  · token nen trong KE_HOACH (ban 2) va SPEC_AUDIO cho VI/EN/JA: co trong danh sach
    27 nen? co file that trong assets/bg?
  · H22: moi nen <= 3 shot VA <= 30 s TRONG MOT clip
    - do theo KE_HOACH ban 2 (nguon chan suy) va theo SPEC (de so sanh do lech)
  · H26: khong nen nao co file .png thuoc bo cu (phai sinh lai) con sot lai

usage: py -3 .work/_tk_qc_bg_t08.py
"""
import collections
import json
import os
import re
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t08 import PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")

HOOK = (270, 730)
SUB = (996, 1254)
SX0, SX1 = 120, 780
T_HOOK, T_SUB = 58.0, 72.0
STREAK_TH, STREAK_PCT = 120, 0.70

BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")
CLIP_RE = re.compile(r"^#{2,3}\s*(TK[1-5])\b", re.M)

LANGS = [("VI", "Tap08", "KE_HOACH_CLIP_TAP08.md", "SPEC_AUDIO_CLIP_TAP08.json"),
         ("EN", "Tap08_EN", "KE_HOACH_CLIP_TAP08_EN.md", "SPEC_AUDIO_CLIP_TAP08.json"),
         ("JA", "Tap08_JA", "KE_HOACH_CLIP_TAP08_JA.md", "SPEC_AUDIO_CLIP_TAP08.json")]


# ------------------------------------------------------------------ 1. anh
def check_images():
    print("=== 1. ANH NEN DUNG (assets/bg/tk08_*.png) ===")
    print("%-44s %-9s %-10s %7s %7s %7s" % ("nen", "kq", "size", "hook", "sub", "streak"))
    bad = 0
    for name, _ in PAIRS:
        p = os.path.join(DST, name + ".png")
        if not os.path.exists(p):
            print("%-44s %-9s %-10s %7s %7s %7s" % (name, "THIEU", "", "", "", ""))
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
        print("%-44s %-9s %-10s %7.1f %7.1f %7.2f"
              % (name, "OK" if ok else "LOI", "%dx%d" % size, hook, sub, streak))
    print("VI PHAM / THIEU: %d / %d\n" % (bad, len(PAIRS)))
    return bad


# ------------------------------------------------------- 2. token MD + SPEC
def md_shots(path):
    """Tra ve {clip: [(nen, ...)]} tu bang dien xuat cua KE_HOACH ban 2."""
    txt = open(path, encoding="utf-8").read()
    heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
    out = {}
    for i, (pos, clip) in enumerate(heads):
        if clip in out:
            continue
        end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
        out[clip] = BG_RE.findall(txt[pos:end])
    return out, txt


def check_tokens():
    print("=== 2. TOKEN NEN TRONG KE_HOACH (ban 2) VA SPEC ===")
    known = {n for n, _ in PAIRS}
    for tag, folder, mdname, spname in LANGS:
        mdpath = os.path.join(TIK, folder, mdname)
        sppath = os.path.join(TIK, folder, spname)
        for label, p in (("KE_HOACH", mdpath), ("SPEC", sppath)):
            txt = open(p, encoding="utf-8-sig").read()
            toks = set(re.findall(r"\b(t[0-9]{1,2}_[a-z0-9_]+)\b", txt))
            ngoai = sorted(t for t in toks if t not in known)
            thieu = sorted(t for t in toks if not os.path.exists(os.path.join(DST, t + ".png")))
            print("%-6s %-34s token=%2d · ngoai danh sach 27=%s · thieu file=%d %s"
                  % (tag, folder + "/" + label, len(toks),
                     ngoai or "khong co", len(thieu), thieu or ""))
    print()


# --------------------------------------------------------- 3. H22 theo MD
def check_h22_md():
    print("=== 3. H22 — THEO KE_HOACH BAN 2 (nguon chan suy) ===")
    print("   (moi nen <= 3 shot VA <= 30 s TRONG MOT CLIP — moi clip la 1 video rieng)")
    worst = 0
    for tag, folder, mdname, _ in LANGS:
        mdpath = os.path.join(TIK, folder, mdname)
        clips, txt = md_shots(mdpath)
        v = []
        nbg = set()
        for clip, bgs in clips.items():
            shots = collections.Counter(bgs)
            nbg.update(shots)
            # uoc luong thoi luong: 58 s / so dong trong clip
            per = 58.0 / len(bgs) if bgs else 0
            for b, c in shots.most_common():
                if c > 3 or c * per > 30.0:
                    v.append("%s @%s (%d shot, %.1f s)" % (b, clip, c, c * per))
        worst += len(v)
        print("%-4s nen=%d · VI PHAM H22: %s" % (tag, len(nbg), "; ".join(v) if v else "khong co"))
    print("TONG VI PHAM H22 (3 ngon ngu): %d\n" % worst)
    return worst


# ------------------------------------------------------- 4. H22 theo SPEC
def check_h22_spec():
    print("=== 4. H22 — THEO SPEC_AUDIO (doi chieu) ===")
    for tag, folder, _, spname in LANGS:
        sp = json.loads(open(os.path.join(TIK, folder, spname), encoding="utf-8-sig").read())
        clips = sp.get("clips", sp)
        v = []
        nbg = set()
        for cname, c in clips.items():
            if not isinstance(c, dict):
                continue
            lines = c.get("lines") or []
            total_chars = sum(len(ln.get("text", "")) for ln in lines) or 1
            total_dur = c.get("estimated_duration", 0) or 0
            shots = collections.Counter()
            secs = collections.defaultdict(float)
            for ln in lines:
                b = ln.get("bg", "?")
                shots[b] += 1
                secs[b] += total_dur * len(ln.get("text", "")) / total_chars
            nbg.update(shots)
            for b, c2 in shots.most_common():
                if c2 > 3 or secs[b] > 30.0:
                    v.append("%s @%s (%d shot, %.1f s)" % (b, cname, c2, secs[b]))
        print("%-4s nen=%d · VI PHAM H22: %s" % (tag, len(nbg), "; ".join(v) if v else "khong co"))
    print()


if __name__ == "__main__":
    b1 = check_images()
    check_tokens()
    b2 = check_h22_md()
    check_h22_spec()
    print("=" * 70)
    print("KET QUA: anh loi/thieu = %d · H22 (theo MD ban 2) = %d" % (b1, b2))
