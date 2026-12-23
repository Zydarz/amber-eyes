# -*- coding: utf-8 -*-
"""Truy gia tri 'ok' cua overlay cho 1 cau theo DUNG duong code qc.py."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.path.insert(0, str(TK))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ep = "18"
TH_CER = 0.12
work_dir = TK / ("ep" + ep)
sel = work_dir / f"regen_selection_tk{ep}.json"
sel_data = json.loads(sel.read_text(encoding="utf-8"))
print("sel keys:", list(sel_data.keys()))
print("so patches:", len(sel_data.get("patches", [])), "| co 'patched'?", bool(sel_data.get("patched")))

rep_path = work_dir / "out_g14" / "out" / "report.json"
print("rep path:", rep_path, rep_path.exists())
rep = json.loads(rep_path.read_text(encoding="utf-8"))
tries = {}
for r in rep:
    for t in r.get("tries", []):
        if t.get("take_file"):
            tries[(r["lang"], r["id"], t["take_file"])] = t

todo = [(p["lang"], p["id"], p.get("take")) for p in sel_data.get("patches", [])]
for lang_, cid_, take_ in todo:
    t = tries.get((lang_, cid_, take_))
    print(f"\n{lang_} {cid_} take={take_} -> found={bool(t)}")
    if not t:
        continue
    err = t.get("err")
    cf = t.get("clip_frac")
    ms = t.get("max_sil_s")
    ok = bool(err is not None and err <= TH_CER
              and (cf if cf is not None else 1) < 0.001
              and (ms if ms is not None else 99) <= 1.3)
    print(f"   err={err} (<= {TH_CER}? {err is not None and err <= TH_CER}) "
          f"clip={cf} ({cf if cf is not None else 1} < 0.001?) "
          f"sil={ms} ({ms if ms is not None else 99} <= 1.3?) -> ok={ok}")
    print(f"   raw types: err={type(err)} clip={type(cf)} sil={type(ms)}")
