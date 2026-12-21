# -*- coding: utf-8 -*-
"""Dung danh sach muc tieu vong 2 cho Tap XX tu QC that.

- Vai phu (N1/N2/N): can cho G14/G9 (vong 2 chon take F0 cao hon, KHONG doi vai).
- Cau loi doc that (FLAG/FAIL khong phai artifact).
- Cau lech F0 > 2 nc so voi trung vi vai MA VAN con CER > 0 (take moi chi duoc va
  khi CER thap hon ban goc nen CER = 0 thi vo dung).
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ep = sys.argv[1] if len(sys.argv) > 1 else "17"
qc = json.loads((ROOT / "02_SAN_XUAT" / "TIKTOK" / f"BaoCao_QC_TK{ep}_3NN.json").read_text(encoding="utf-8"))

targets = []
for lang in ("vi", "en", "ja"):
    d = qc["langs"].get(lang, {})
    med = d.get("f0_median", {})
    for r in d.get("rows", []):
        role = r.get("role")
        why = None
        if role in ("N1", "N2", "N"):
            why = "vai phu (G14/G9)"
        elif r.get("status") in ("FLAG", "FAIL") and not r.get("asr_artifact"):
            why = "loi doc that"
        else:
            f0 = r.get("f0") or 0
            m = med.get(role) or 0
            if f0 and m and abs(12 * math.log2(f0 / m)) > 2.0 and (r.get("cer") or 0) > 0:
                why = f"lech F0 {(r['cer'] or 0)*100:.1f}% CER"
        if why:
            targets.append((lang, r["id"], role, why))
for t in targets:
    print(f"  {t[0]}:{t[1]:12s} {t[2]:3s} {t[3]}")
print("\nTARGETS =", ",".join(f"{l}:{i}" for l, i, _, _ in targets))
print("so muc tieu:", len(targets), "| so take x8 =", len(targets) * 8)
