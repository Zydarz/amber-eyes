# -*- coding: utf-8 -*-
"""Liet ke cac cau FLAG THAT (khong phai artifact ASR) cua TK15/TK16."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]

for ep in ("15", "16"):
    p = ROOT / "02_SAN_XUAT" / "TIKTOK" / f"BaoCao_QC_TK{ep}_3NN.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    print("== TAP", ep)
    for lang, v in d["langs"].items():
        for r in v["rows"]:
            if r["status"] in ("FLAG", "FAIL") and not r.get("asr_artifact"):
                print(f"   THAT {lang} {r['id']:11s} vai {r['role']} CER {r['cer']*100:.1f}% "
                      f"sil {r['max_sil_s']}s f0 {r['f0']} clip {r.get('clip_frac')}")
                print(f"        ASR : {(r.get('asr') or '')[:100]}")
                print(f"        TEXT: {(r.get('text') or '')[:100]}")
    # dong thoi cac artifact (de bao cao)
    for lang, v in d["langs"].items():
        art = [r for r in v["rows"] if r.get("asr_artifact")]
        if art:
            print(f"   artifact {lang}: " + ", ".join(r["id"] for r in art))
