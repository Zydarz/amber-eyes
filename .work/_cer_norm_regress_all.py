# -*- coding: utf-8 -*-
"""Hoi quy L9 day du: VI/EN/JA tren bao cao da cong bo TK13-TK16 sau khi sua cer_norm."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cer_norm as CN  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
TH = CN.TH_CER

for ep in ("13", "14", "15", "16"):
    f = TIK / f"BaoCao_QC_TK{ep}_3NN.json"
    if not f.exists():
        continue
    rep = json.loads(f.read_text(encoding="utf-8"))
    for lang, d in rep["langs"].items():
        n_diff = n_cls = 0
        for r in d["rows"]:
            ref, hyp, raw = r.get("text") or "", r.get("asr") or "", r.get("cer")
            if not ref or not hyp:
                continue
            new_cn = CN.cer_norm(lang, ref, hyp)
            old_cn = r.get("cer_norm")
            old_art = bool(r.get("asr_artifact"))
            new_art = bool(raw is not None and raw > TH and new_cn <= TH)
            old_real = (r.get("status") in ("FLAG", "FAIL")) and not old_art
            new_real = (r.get("status") in ("FLAG", "FAIL")) and not new_art
            if old_cn is not None and abs(old_cn - new_cn) > 1e-9:
                n_diff += 1
            if old_real != new_real:
                n_cls += 1
                print(f"  !! TK{ep} {lang} {r['id']} DOI PHAN LOAI: real {old_real}->{new_real} "
                      f"artifact {old_art}->{new_art} (old_cn={old_cn} new_cn={round(new_cn,4)})")
        print(f"TK{ep} {lang}: {len(d['rows'])} cau | cer_norm doi {n_diff} | PHAN LOAI doi {n_cls} "
              f"| FLAG {d.get('flag')} that {d.get('flag_real')} artifact {d.get('asr_artifact')}")
print("=> neu khong co dong '!!' thi phan loai khong doi tren toan bo TK13-TK16.")
