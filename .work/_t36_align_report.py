# -*- coding: utf-8 -*-
"""Báo cáo drift Tập 36 EN/JA: ASR cửa sổ ngắn vs timeline hiện tại (chỉ đo, không ghi)."""
import json, sys, statistics as st
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import _t32_align as A

ROOT = Path(__file__).resolve().parents[1]
K = 4

def report(lang):
    ja = lang == "ja"; suf = "_EN" if lang == "en" else "_JA"
    tl = json.loads((ROOT / f".work/timeline_s{suf}_t36.json").read_text(encoding="utf-8"))
    words = json.loads((ROOT / f".work/_t36_asr_win_{lang}.json").read_text(encoding="utf-8"))
    atoks = A.asr_tokens(words, ja, False)
    atime = [t[1] for t in atoks]
    items = tl["items"]; n = len(items)
    stoks = [A.toks(it["text"], ja, False) for it in items]
    idx = defaultdict(list)
    for i in range(len(atoks) - K + 1):
        idx[tuple(t[0] for t in atoks[i:i+K])].append(i)
    raw = []
    for i, s in enumerate(stoks):
        offs = defaultdict(int)
        if len(s) >= K:
            for g in range(len(s) - K + 1):
                for q in idx.get(tuple(s[g:g+K]), ()):
                    offs[q - g] += 1
        if not offs:
            raw.append(None); continue
        b, _ = max(offs.items(), key=lambda kv: kv[1])
        pairs = [(g, q) for g in range(len(s) - K + 1) for q in idx.get(tuple(s[g:g+K]), ()) if abs((q-g)-b) <= 3]
        tokmap, lastv = {}, -1
        for g, q in sorted(pairs):
            for j in range(g, min(g+K, len(s))):
                v = q + (j-g)
                if v > lastv:
                    tokmap[j] = v; lastv = v
        if not tokmap:
            raw.append(None); continue
        s0 = tokmap.get(0)
        if s0 is None:
            j0 = min(tokmap); s0 = tokmap[j0] - min(j0, 5)
        raw.append(atime[max(0, min(s0, len(atime)-1))])
    shift = [None if raw[i] is None else round(raw[i]-items[i]["start"], 2) for i in range(n)]
    sm = A.smooth([None if x is None else x for x in shift])
    matched = sum(1 for x in raw if x is not None)
    print(f"== {lang.upper()} · matched {matched}/{n} · timeline total {tl['total']}")
    print(f"   drift(raw): đầu {shift[0]} · 1/4 {shift[n//4]} · giữa {shift[n//2]} · 3/4 {shift[3*n//4]} · cuối {shift[-1]}")
    print(f"   drift(sm) : đầu {sm[0] and round(sm[0],2)} · 1/4 {sm[n//4] and round(sm[n//4],2)} · giữa {sm[n//2] and round(sm[n//2],2)} · 3/4 {sm[3*n//4] and round(sm[3*n//4],2)} · cuối {sm[-1] and round(sm[-1],2)}")
    for act in range(1, 6):
        sel = [shift[i] for i, it in enumerate(items) if it["act"] == act and shift[i] is not None]
        selm = [sm[i] for i, it in enumerate(items) if it["act"] == act and sm[i] is not None]
        if sel:
            print(f"   act{act}: raw med {st.median(sel):+.2f} (min {min(sel):+.2f} max {max(sel):+.2f} n={len(sel)}) · sm med {st.median(selm):+.2f}")
    # worst raw shifts
    worst = sorted([(abs(s), items[i]["id"], s) for i, s in enumerate(shift) if s is not None], reverse=True)[:8]
    print("   worst:", [(i, s) for _, i, s in worst])
    first_word = min((t[1] for t in atoks if t[1] >= items[0]["start"]-1.0), default=items[0]["start"])
    last_word = max((t[2] for t in atoks), default=items[-1]["end"])
    print(f"   neo đầu: first_word {first_word:.2f} (exp {items[0]['start']}) · neo cuối: last_word {last_word:.2f} (exp end {items[-1]['end']})")

for lang in ("en", "ja"):
    report(lang)
