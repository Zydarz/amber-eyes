# -*- coding: utf-8 -*-
"""Parse bang shot -> nen cua kich ban TikTok Tap 06 v2 (VI/EN/JA) dinh dang MOI.

Kich ban v2 (30/11/2026): bang co cot
  | ID | Role | Emotion | Speed | Pause | BG (9:16) | Motion | Dialogue | Source |

Output: .work/_tk06_v2_map.json
  {lang: {"order": [...], "clips": {clip: [(id, bg)]}, "per_bg": {bg: [ids]},
          "per_clip_bg": {clip: {bg: [ids]}}}}
"""
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent / "02_SAN_XUAT" / "TIKTOK"

FILES = {
    "VI": ("Tap06", "KE_HOACH_CLIP_TAP06.md"),
    "EN": ("Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
    "JA": ("Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md"),
}

ROW = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|(.+)\|\s*$")
BG = re.compile(r"`(tk06_[a-z0-9_]+)`")


def parse(path):
    txt = path.read_text(encoding="utf-8-sig")
    lines = txt.splitlines()
    order = []
    clips = defaultdict(list)
    per_bg = defaultdict(list)
    per_clip_bg = defaultdict(lambda: defaultdict(list))
    cur_clip = None
    for ln in lines:
        m = re.match(r"^###\s*(TK\d)\b", ln)
        if m:
            cur_clip = m.group(1)
            continue
        m = ROW.match(ln)
        if not m:
            continue
        clip = m.group(1)
        num = int(m.group(2))
        rest = m.group(3)
        cells = [c.strip() for c in rest.split("|")]
        # cot BG la o vi tri 4 (0-based) khi bang 9 cot; dung regex de an toan
        b = BG.search(rest)
        if not b:
            continue
        bg = b.group(1)
        sid = "%s.01#%d" % (clip, num)
        order.append(sid)
        clips[clip].append((sid, bg))
        per_bg[bg].append(sid)
        per_clip_bg[clip][bg].append(sid)
    return {
        "order": order,
        "clips": {k: v for k, v in clips.items()},
        "per_bg": {k: v for k, v in per_bg.items()},
        "per_clip_bg": {k: dict(v) for k, v in per_clip_bg.items()},
    }


def main():
    out = {}
    for lang, (d, fn) in FILES.items():
        p = BASE / d / fn
        if not p.exists():
            print("THIEU", p)
            continue
        out[lang] = parse(p)
        m = out[lang]
        print("=== %s (%s) · %d shot · %d nen" % (lang, fn, len(m["order"]), len(m["per_bg"])))
        for clip in sorted(m["clips"]):
            rows = m["clips"][clip]
            print("   %s: %d shot · %d nen" % (clip, len(rows), len(set(b for _, b in rows))))
        # H22(c): 1 nen toi da 3 shot / clip
        viol = []
        for clip, bgd in m["per_clip_bg"].items():
            for bg, ids in bgd.items():
                if len(ids) > 3:
                    viol.append((clip, bg, len(ids), ids))
        print("   H22(c) >3 shot/clip:", viol if viol else "khong co")
        over = {bg: len(v) for bg, v in m["per_bg"].items() if len(v) > 3}
        print("   nen >=4 shot ca tap:", over if over else "khong co")

    # doi chieu 3 ngon ngu: cung thu tu nen?
    if len(out) == 3:
        seqs = {}
        for lang, m in out.items():
            seqs[lang] = [(s, b) for c in sorted(m["clips"]) for s, b in m["clips"][c]]
        base = seqs["VI"]
        for lang in ("EN", "JA"):
            same = seqs[lang] == base
            print("chuoi shot+nen VI vs %s: %s" % (lang, "GIONG" if same else "KHAC"))
            if not same:
                for i, (a, b) in enumerate(zip(base, seqs[lang])):
                    if a != b:
                        print("   lech tai %d: VI=%s  %s=%s" % (i, a, lang, b))

    (HERE / "_tk06_v2_map.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nghi: %s/_tk06_v2_map.json" % HERE)


if __name__ == "__main__":
    main()
