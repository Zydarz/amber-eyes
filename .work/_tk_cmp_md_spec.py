# -*- coding: utf-8 -*-
"""So sanh danh sach nen theo clip giua KE_HOACH (MD ban 2) va SPEC_AUDIO_CLIP_TAP08.json."""
import json
import os
import re
from collections import OrderedDict

ROOT = r"D:\TEST\Gax\amber-eyes"
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
LANGS = [
    ("VI", "Tap08", "KE_HOACH_CLIP_TAP08.md", "SPEC_AUDIO_CLIP_TAP08.json"),
    ("EN", "Tap08_EN", "KE_HOACH_CLIP_TAP08_EN.md", "SPEC_AUDIO_CLIP_TAP08.json"),
    ("JA", "Tap08_JA", "KE_HOACH_CLIP_TAP08_JA.md", "SPEC_AUDIO_CLIP_TAP08.json"),
]

BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}\s*(TK[1-5])\b", re.M)


def md_bgs(path):
    txt = open(path, encoding="utf-8").read()
    heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
    out = OrderedDict()
    for i, (pos, clip) in enumerate(heads):
        if clip in out:      # bo qua phan phu lap lai heading
            continue
        end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
        block = txt[pos:end]
        out[clip] = (BG_RE.findall(block), SHOT_RE.findall(block))
    return out, txt


def spec_bgs(path):
    d = json.load(open(path, encoding="utf-8-sig"))
    clips = d.get("clips", d)
    out = OrderedDict()
    for k, v in clips.items():
        if not isinstance(v, dict):
            continue
        lines = v.get("lines") or v.get("cau") or v.get("items") or []
        bgs, ids = [], []
        for ln in lines:
            if not isinstance(ln, dict):
                continue
            b = ln.get("nen") or ln.get("bg") or ln.get("background") or ln.get("hinh") or ""
            ids.append(ln.get("id") or ln.get("ma") or "")
            if isinstance(b, str):
                m = BG_RE.search("`%s`" % b)
                bgs.append(m.group(1) if m else b.strip("`"))
            else:
                bgs.append(str(b))
        out[k] = (bgs, ids, sorted(v.keys()))
    return out, clips


summary = {}
for tag, folder, mdname, spname in LANGS:
    mdpath = os.path.join(TIK, folder, mdname)
    spath = os.path.join(TIK, folder, spname)
    md, txt = md_bgs(mdpath)
    sp, raw = spec_bgs(spath)
    print("=" * 78)
    print("%s  %s" % (tag, folder))
    print("  SPEC top-level keys:", list(raw.keys())[:8])
    for clip in ["TK1", "TK2", "TK3", "TK4", "TK5"]:
        mbg, mshots = md.get(clip, ([], []))
        sbg, sids, skeys = sp.get(clip, ([], [], []))
        ms, ss = set(mbg), set(sbg)
        print("\n  --- %s ---" % clip)
        print("    MD  : %2d dong | %2d nen (%d unique)" % (len(mshots), len(mbg), len(ms)))
        print("    SPEC: %2d dong | %2d nen (%d unique)" % (len(sids), len(sbg), len(ss)))
        print("    SPEC line keys:", skeys)
        only_md = sorted(ms - ss)
        only_sp = sorted(ss - ms)
        if only_md:
            print("    CHI CO O MD  :", ", ".join(only_md))
        if only_sp:
            print("    CHI CO O SPEC:", ", ".join(only_sp))
        if not only_md and not only_sp:
            print("    -> danh sach nen KHOP HOAN TOAN")
        if len(mshots) != len(sids):
            print("    !! LECH SO DONG: MD %d vs SPEC %d" % (len(mshots), len(sids)))
    leftover = sorted(set(re.findall(r"`(t8_[a-z0-9_]+)`", txt)))
    if leftover:
        print("  !! MD con token t8_* chua doi:", leftover)
    summary[tag] = (md, sp)

print("\n" + "=" * 78)
print("TONG HOP 27 nen duy nhat trong MD ban 2 (VI):")
mdvi, _ = summary["VI"]
allb = []
for c in ["TK1", "TK2", "TK3", "TK4", "TK5"]:
    allb.extend(mdvi[c][0])
seen = []
for b in allb:
    if b not in seen:
        seen.append(b)
print("  nen duy nhat:", len(seen))
for b in seen:
    print("   ", b)
