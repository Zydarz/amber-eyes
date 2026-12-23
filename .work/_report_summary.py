# -*- coding: utf-8 -*-
"""Tóm tắt report.json cua kernel (vong 1): PASS/FLAG/FAIL theo ngon ngu + liet ke FLAG."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ep = int(sys.argv[1]) if len(sys.argv) > 1 else 18
rep = json.loads((TK / ("ep%d/out/out/report.json" % ep)).read_text(encoding="utf-8"))
print("TK%d: %d dong report" % (ep, len(rep)))
for lang in ("vi", "en", "ja"):
    rows = [r for r in rep if r["lang"] == lang]
    if not rows:
        continue
    st = {}
    for r in rows:
        st[r["status"]] = st.get(r["status"], 0) + 1
    print(f"  {lang.upper()}: {len(rows)} cau | {st}")
    for r in rows:
        if r["status"] in ("FLAG", "FAIL"):
            ch = r.get("chosen") or {}
            print(f"     {r['status']:4s} {r['id']:12s} vai={r['role']:2s} cer={ch.get('err')} "
                  f"clip_frac={ch.get('clip_frac')} max_sil={ch.get('max_sil_s')} n_try={r.get('n_try')}")
            print(f"          text: {r.get('text','')[:100]}")
            print(f"          asr : {ch.get('asr','')[:100]}")
