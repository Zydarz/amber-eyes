# -*- coding: utf-8 -*-
"""Tom tat ket qua kernel (report.json) cho TK15/TK16 — doc nhanh, khong do F0."""
import json
import pathlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE / "kaggle_voxcpm" / "tk"

for ep in ("15", "16"):
    p = BASE / f"ep{ep}" / "out" / "out" / "report.json"
    print("=" * 78)
    print("TAP", ep, "|", p.exists())
    if not p.exists():
        continue
    rep = json.loads(p.read_text(encoding="utf-8"))
    print("  tong dong report:", len(rep))
    for lang in ("vi", "en", "ja"):
        rows = [r for r in rep if r["lang"] == lang]
        if not rows:
            continue
        c = Counter(r["status"] for r in rows)
        ntry = Counter(r.get("n_try") for r in rows)
        cers = [r.get("chosen", {}).get("err") for r in rows if r.get("chosen")]
        durs = [r.get("chosen", {}).get("dur") for r in rows if r.get("chosen")]
        flag = [r for r in rows if r["status"] in ("FLAG", "FAIL")]
        print(f"  {lang.upper()}: {len(rows)} cau · {dict(c)} · so take {dict(ntry)}")
        if cers:
            print(f"        CER median {sorted(cers)[len(cers)//2]*100:.1f}% · max {max(cers)*100:.1f}% "
                  f"· >12%: {sum(1 for x in cers if x > 0.12)}")
        if durs:
            print(f"        thoi luong median {sorted(durs)[len(durs)//2]:.1f}s · tong {sum(durs):.0f}s")
        for r in flag:
            ch = r.get("chosen", {})
            print(f"        {r['status']:4s} {r['id']:11s} vai {r['role']:2s} "
                  f"CER {ch.get('err', 0)*100:5.1f}% · take {r.get('n_try')} · sil {ch.get('max_sil_s')}s "
                  f"· clip {ch.get('clip_frac')}")
            print(f"              ASR: {(ch.get('asr') or '')[:110]}")
