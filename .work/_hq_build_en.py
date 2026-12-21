# -*- coding: utf-8 -*-
"""Kiem hoi quy L9 cho build.py: so loi 'text' payload EN voi BaoCao_QC_TK{ep}_3NN.json
(cau da cong bo). Tap15/16/17 phai khop 100% — neu khong, do la bi lech do sua script.

Chay:  py -3 .work/_hq_build_en.py
"""
import json
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
TK = ROOT / ".work" / "kaggle_voxcpm" / "tk"

ok = True
for ep in ["15", "16", "17"]:
    qc_path = TIK / ("BaoCao_QC_TK%s_3NN.json" % ep)
    if not qc_path.exists():
        print("TK%s: KHONG CO QC (bo qua)" % ep)
        continue
    # build payload moi (ghi de thu muc ep{ep}/payload — file tao, khong phai thanh pham)
    r = subprocess.run([sys.executable, "build.py", "--ep", ep], cwd=str(TK),
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print("TK%s: build.py LOI\n%s" % (ep, (r.stdout or "") + (r.stderr or "")))
        ok = False
        continue
    qc = json.loads(qc_path.read_text(encoding="utf-8"))
    published = {}
    for lg in ("vi", "en", "ja"):
        for row in qc["langs"][lg]["rows"]:
            published[(lg, row["id"])] = row["text"]

    for suf, lg in [("", "vi"), ("_EN", "en"), ("_JA", "ja")]:
        p = TK / ("ep" + ep) / "payload" / ("higgs_payload%s_tk%s.json" % (suf, ep))
        pl = json.loads(p.read_text(encoding="utf-8"))
        diff = []
        for it in pl["items"]:
            ref = published.get((lg, it["id"]))
            if ref is None:
                diff.append((it["id"], "KHONG CO TRONG BAO CAO DA CONG BO", it["text"]))
            elif ref != it["text"]:
                diff.append((it["id"], ref, it["text"]))
        print("TK%s %s: %d cau · %d lech" % (ep, lg.upper(), len(pl["items"]), len(diff)))
        for d in diff[:6]:
            print("   ", d[0])
            print("      cong bo:", (d[1] or "")[:100])
            print("      moi    :", (d[2] or "")[:100])
        if diff:
            ok = False
print()
print("HOI QUY:", "OK — payload khop 100% voi bao cao da cong bo" if ok else "LOI — co lech")
sys.exit(0 if ok else 1)
