# -*- coding: utf-8 -*-
"""Phap y 2: so cer_norm da cong bo voi ban hien tai, LAM TRON 4 chu so (nhu report.py luu)."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cer_norm as CN  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"


def cer_b(lang, ref, hyp):
    r, h = CN.norm(ref), CN.norm(hyp)
    if lang == "ja":
        return CN.lev(r.replace(" ", ""), h.replace(" ", "")) / max(1, len(r.replace(" ", "")))
    rw, hw = r.split(), h.split()
    return CN.lev(rw, hw) / max(1, len(rw))


def cer_b_nonum(lang, ref, hyp):
    return min(cer_b(lang, ref, hyp),
               cer_b(lang, CN.nonum(lang, ref), CN.nonum(lang, hyp)))


for ep in ("13", "14", "15", "16"):
    rep = json.loads((TIK / f"BaoCao_QC_TK{ep}_3NN.json").read_text(encoding="utf-8"))
    for lang in ("vi", "en", "ja"):
        d = rep["langs"].get(lang)
        if not d:
            continue
        m = {"A": 0, "B": 0, "C": 0}
        n = 0
        for r in d["rows"]:
            ref, hyp, pub = r.get("text") or "", r.get("asr") or "", r.get("cer_norm")
            if not ref or not hyp or pub is None:
                continue
            n += 1
            if round(CN.cer_norm(lang, ref, hyp), 4) == pub:
                m["A"] += 1
            if round(cer_b_nonum(lang, ref, hyp), 4) == pub:
                m["B"] += 1
            if round(cer_b(lang, ref, hyp), 4) == pub:
                m["C"] += 1
        print(f"TK{ep} {lang}: n={n} | A(hien tai)={m['A']} B(chi bo digit)={m['B']} C(raw)={m['C']}")
print("=> A = n/100 nghia bao cao sinh bang ban cer_norm hien tai (khong co drift).")
