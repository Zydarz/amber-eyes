# -*- coding: utf-8 -*-
"""Kiem tra _tk_src_t13.py truoc khi sinh: doi chieu SPEC VI/EN/JA + quy tac prompt H21/H26/V5/V9.

usage: py -3 .work/_tk_check_t13.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tk_src_t13 import PAIRS, SCENE, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"D:/TEST/Gax/amber-eyes"
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
SPECS = {
    "VI": os.path.join(TIK, "Tap13", "SPEC_AUDIO_CLIP_TAP13.json"),
    "EN": os.path.join(TIK, "Tap13_EN", "SPEC_AUDIO_CLIP_TAP13.json"),
    "JA": os.path.join(TIK, "Tap13_JA", "SPEC_AUDIO_CLIP_TAP13.json"),
}
PLANS = {
    "VI": os.path.join(TIK, "Tap13", "KE_HOACH_CLIP_TAP13.md"),
    "EN": os.path.join(TIK, "Tap13_EN", "KE_HOACH_CLIP_TAP13_EN.md"),
    "JA": os.path.join(TIK, "Tap13_JA", "KE_HOACH_CLIP_TAP13_JA.md"),
}

# tu cam: prompt phai CAM mot chu -> doi thanh "blank / unmarked / plain"
TEXT_WORDS = ["titled", "labeled", "labelled", "inscribed", "newspaper", "headline",
              "placard", "caption", "signage", "sign ", "text ", "writing", "wrote",
              "letterhead", "readable", "printed words", "slogan", "emblem", "logo",
              "monogram", "engraved name", "certificate of", "diploma of"]


def collect_bg(obj, out):
    if obj is None:
        return
    if isinstance(obj, str):
        if re.fullmatch(r"t13_[a-z0-9_]+", obj):
            out.add(obj)
        return
    if isinstance(obj, dict):
        for v in obj.values():
            collect_bg(v, out)
        return
    if isinstance(obj, list):
        for v in obj:
            collect_bg(v, out)
        return
    if isinstance(obj, (int, float, bool)):
        return
    for p in getattr(obj, "__dict__", {}).values():
        collect_bg(p, out)


def main():
    ok = True
    names_src = set("t13_" + n[5:] for n, _ in PAIRS)
    print("PAIRS trong _tk_src_t13.py: %d" % len(PAIRS))

    # 1. doi chieu SPEC
    spec_sets = {}
    for lang, p in SPECS.items():
        with io_open(p) as f:
            j = json.load(f)
        s = set()
        collect_bg(j, s)
        spec_sets[lang] = s
        d = names_src ^ s
        print("  SPEC %s: %d ma | khac biet voi PAIRS: %d %s"
              % (lang, len(s), len(d), sorted(d) if d else ""))
        if d:
            ok = False

    # 2. doi chieu ke hoach clip (VI co cot "Nen & Chuyen dong")
    with io_open(PLANS["VI"]) as f:
        md = f.read()
    md_bg = set(re.findall(r"`(t13_[a-z0-9_]+)`", md))
    d = names_src ^ md_bg
    print("  KE_HOACH VI: %d ma | khac biet voi PAIRS: %d %s"
          % (len(md_bg), len(d), sorted(d) if d else ""))
    if d:
        ok = False

    # 3. moi nen co mo ta + cot "completely blank and unmarked"
    for n, r in PAIRS:
        sc = SCENE.get(n, "")
        if not sc:
            print("  THIEU MO TA: %s" % n)
            ok = False
            continue
        if "completely blank and unmarked" not in sc:
            print("  THIEU 'completely blank and unmarked': %s" % n)
            ok = False

    # 4. prompt 4 tang + negative + cam tu mang chu (quet PHAN MO TA CANH,
    #    khong quet NEGATIVE — Negative bat buoc co "no text / no writing / no signage"...)
    need_neg = ["no text", "no letters", "no words", "no numbers", "no writing",
                "no logos", "no visible faces", "no eyes", "no blood", "no gore",
                "no violence in progress", "9:16", "graphic novel noir"]
    for n, _ in PAIRS:
        p = prompt_for(n)
        miss = [t for t in need_neg if t not in p]
        if miss:
            print("  PROMPT %s thieu: %s" % (n, miss))
            ok = False
        # chi quet phan "mo ta canh" truoc mang de trong; phan "completely blank and
        # unmarked with no writing ..." la bat buoc theo QUY_TAC §6.1
        head = SCENE.get(n, "").split("completely blank and unmarked")[0].lower()
        bad = [w for w in TEXT_WORDS if w in head]
        if bad:
            print("  MO TA %s co tu cam chu: %s" % (n, bad))
            ok = False
        if len(p) > 4000:
            print("  PROMPT %s qua dai (%d)" % (n, len(p)))
            ok = False

    # 5. thu tu clip: so nen theo tung clip tu KE_HOACH
    with io_open(PLANS["VI"]) as f:
        md = f.read()
    clip_of = {}
    cur = None
    for line in md.splitlines():
        m = re.match(r"^#{2,3}.*?\b(TK[1-6])\b", line)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r"^\|\s*`(TK\d\.\d+)#(\d+)`", line.strip())
        if m and cur:
            bg = re.findall(r"`(t13_[a-z0-9_]+)`", line)
            if bg:
                clip_of.setdefault(cur, [])
                if bg[0] not in clip_of[cur]:
                    clip_of[cur].append(bg[0])
    print("\nSo nen dung trong ke hoach:")
    tot = 0
    for c in sorted(clip_of):
        print("  %s: %d nen" % (c, len(clip_of[c])))
        tot += len(clip_of[c])
    print("  tong so lan dung = %d (trong %d nen duy nhat)" % (tot, len(PAIRS)))

    # 6. nen co bi dung o nhieu clip?
    used = set()
    for c, v in clip_of.items():
        used |= set(v)
    unused = names_src - used
    print("  nen khong dung o clip nao:", sorted(unused) if unused else "khong co")

    print("\nKET QUA:", "OK" if ok else "CO LOI")
    return 0 if ok else 1


def io_open(p):
    return open(p, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
