# -*- coding: utf-8 -*-
"""Kiem thu cer_norm EN (chu so) + KIEM HOI QUY L9 tren bao cao da cong bo TK15/TK16."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import cer_norm as CN  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

# ---------------------------------------------------------------- 1) don vi
UNIT = [
    # (ref, hyp, ky vong: so co khop khong, gia tri so doc duoc)
    ("On June ninth, twenty twenty, law enforcement acted.",
     "On June 9th, 2020, law enforcement acted.", True),
    ("On May twelfth, twenty twenty three, a jury found her guilty.",
     "On May 12th, 2023, a jury found her guilty.", True),
    ("on may thirtieth twenty twenty four the trial ended",
     "on may 30th, 2024 the trial ended", True),
    ("She dialed nine-one-one.", "She dialed 911.", True),
    ("two hundred thousand dollars", "$200,000", True),
    ("the nineteen sixties", "the 1960s", True),
    ("Episode seventeen of Amber Eyes.", "Episode 17 of Amber Eyes.", True),
    ("twelve brothers and sisters", "12 brothers and sisters", True),
    ("fifty-six-year-old David Turpin", "56-year-old David Turpin", True),
    ("one hundred and forty-four thousand souls", "144,000 souls", True),
    # KHAC gia tri => phai giu so trong ca hai ve (loi doc sai so van lo)
    ("Episode eighteen of Amber Eyes.", "Episode 17 of Amber Eyes.", False),
    ("on may twelfth the jury met", "on may thirteenth the jury met", False),
    ("She dialed nine-one-one.", "She dialed nine-one-two.", False),
    ("twelve brothers and sisters", "13 brothers and sisters", False),
]
ok = True
for ref, hyp, want_align in UNIT:
    _, rn = CN.en_canonical(ref)
    _, hn = CN.en_canonical(hyp)
    align = (rn == hn)
    cer_n = CN.cer_norm("en", ref, hyp)
    cer_o = CN.cer("en", ref, hyp)
    flag = "OK " if align == want_align else "SAI"
    if align != want_align:
        ok = False
    print(f"  [{flag}] align={str(align):5s} (mong doi {want_align})  cn={cer_n:.3f} old={cer_o:.3f} "
          f"| nums ref={rn} hyp={hn}")
    print(f"         REF: {ref}")
    print(f"         HYP: {hyp}")
print("=> don vi:", "DAT" if ok else "TRUOT")

# ------------------------------------------------- 2) hoi quy TK15/TK16 (L9)
print("\n=== KIEM HOI QUY L9 — bao cao da cong bo TK15/TK16 (chi EN) ===")
for ep in ("15", "16"):
    f = TIK / f"BaoCao_QC_TK{ep}_3NN.json"
    rep = json.loads(f.read_text(encoding="utf-8"))
    d = rep["langs"]["en"]
    n_diff = n_cls = 0
    for r in d["rows"]:
        ref, hyp = r.get("text") or "", r.get("asr") or ""
        if not ref or not hyp:
            continue
        old_cn = r.get("cer_norm")
        new_cn = CN.cer_norm("en", ref, hyp)
        raw = r.get("cer")
        old_art = bool(r.get("asr_artifact"))
        new_art = bool(raw is not None and raw > CN.TH_CER and new_cn <= CN.TH_CER)
        old_real = (r.get("status") in ("FLAG", "FAIL")) and not old_art
        new_real = (r.get("status") in ("FLAG", "FAIL")) and not new_art
        if old_cn is not None and abs(old_cn - new_cn) > 1e-9:
            n_diff += 1
        if old_real != new_real or old_art != new_art:
            n_cls += 1
            print(f"  [{ep}] {r['id']} PHAN LOAI DOI: real {old_real}->{new_real} | artifact {old_art}->{new_art}")
    print(f"  TK{ep} EN: {len(d['rows'])} cau | cer_norm doi: {n_diff} | phan loai doi: {n_cls} "
          f"| FLAG {d['flag']} (that {d.get('flag_real')}) | artifact {d.get('asr_artifact')}")
print("=> phan loai phai KHONG doi (gia tri cer_norm co the giam).")
