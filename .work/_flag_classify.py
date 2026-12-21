# -*- coding: utf-8 -*-
"""Phan loai FLAG thuc (loi doc that) vs artifact ASR cho report kernel da tai ve."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.path.insert(0, str(TK))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cer_norm as CN  # noqa: E402

ep = int(sys.argv[1]) if len(sys.argv) > 1 else 18
rep = json.loads((TK / ("ep%d/out/out/report.json" % ep)).read_text(encoding="utf-8"))
for lang in ("vi", "en", "ja"):
    rows = [r for r in rep if r["lang"] == lang]
    real, art = [], []
    for r in rows:
        if r["status"] not in ("FLAG", "FAIL"):
            continue
        ch = r.get("chosen") or {}
        ref, hyp, raw = r.get("text", ""), ch.get("asr", ""), ch.get("err")
        cn = CN.cer_norm(lang, ref, hyp) if (ref and hyp) else None
        is_art = bool(raw is not None and raw > CN.TH_CER and cn is not None and cn <= CN.TH_CER)
        line = (r["id"], r["role"], r["status"], raw, round(cn, 4) if cn is not None else None,
                ref[:80], hyp[:80])
        (art if is_art else real).append(line)
    print(f"=== TK{ep} {lang.upper()}: {len(real)} loi doc THAT · {len(art)} artifact ASR")
    for t in real:
        print(f"  THAT   {t[0]:12s} vai={t[1]:2s} cer={t[3]} cn={t[4]}")
        print(f"         ref: {t[5]}")
        print(f"         hyp: {t[6]}")
    for t in art:
        print(f"  ARTIF  {t[0]:12s} vai={t[1]:2s} cer={t[3]} cn={t[4]}")
        print(f"         ref: {t[5]}")
        print(f"         hyp: {t[6]}")
