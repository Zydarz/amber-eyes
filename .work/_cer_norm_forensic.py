# -*- coding: utf-8 -*-
"""Phap y: bao cao da cong bo (TK13-TK16) co dung VOI ban cer_norm hien tai khong?

So 3 phien ban cho VI:
  A) ban hien tai (vi_expand: "8/11/2010" -> "tu ngay muoi mot nam khong tram muoi")
  B) ban don gian (chi bo digit)
  C) raw
va gan voi gia tri da cong bo trong BaoCao_QC_*.json.
=> Xac dinh bao cao duoc sinh bang phien ban nao (va phien ban nao "truoc" thay doi hom nay).
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cer_norm as CN  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"


def cer_b(lang, ref, hyp):
    """Ban don gian: chi bo digit (khong mo rong so tieng Viet)."""
    r, h = CN.norm(ref), CN.norm(hyp)
    if lang == "ja":
        return CN.lev(r.replace(" ", ""), h.replace(" ", "")) / max(1, len(r.replace(" ", "")))
    rw, hw = r.split(), h.split()
    return CN.lev(rw, hw) / max(1, len(rw))


def cer_b_nonum(lang, ref, hyp):
    return min(cer_b(lang, ref, hyp),
               cer_b(lang, CN.nonum(lang, ref), CN.nonum(lang, hyp)))


def cer_c(lang, ref, hyp):
    return cer_b(lang, ref, hyp)


for ep in ("13", "14", "15", "16"):
    f = TIK / f"BaoCao_QC_TK{ep}_3NN.json"
    if not f.exists():
        continue
    rep = json.loads(f.read_text(encoding="utf-8"))
    for lang in ("vi", "ja"):
        d = rep["langs"].get(lang)
        if not d:
            continue
        match = {"A_hien_tai": 0, "B_don_gian": 0, "C_raw": 0}
        n = 0
        for r in d["rows"]:
            ref, hyp, pub = r.get("text") or "", r.get("asr") or "", r.get("cer_norm")
            if not ref or not hyp or pub is None:
                continue
            n += 1
            if abs(CN.cer_norm(lang, ref, hyp) - pub) < 1e-9:
                match["A_hien_tai"] += 1
            if abs(cer_b_nonum(lang, ref, hyp) - pub) < 1e-9:
                match["B_don_gian"] += 1
            if abs(cer_c(lang, ref, hyp) - pub) < 1e-9:
                match["C_raw"] += 1
        print(f"TK{ep} {lang}: n={n} | khop A(hien tai)={match['A_hien_tai']} "
              f"B(chi bo digit)={match['B_don_gian']} C(raw)={match['C_raw']}")
print("=> phan lon dong A = bao cao sinh bang ban cer_norm hien tai; "
      "B/C = bao cao cu sinh bang ban khac (truoc do).")
