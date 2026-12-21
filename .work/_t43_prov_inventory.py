# -*- coding: utf-8 -*-
"""Kiểm kê dòng provenance.json cho Tập 43 (L7) — chỉ đọc, in ra danh sách.

    py -3 .work/_t43_prov_inventory.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance.json"

d = json.loads(PROV.read_text(encoding="utf-8"))
have = {e.get("file", "") for e in d}
print(f"provenance: {len(d)} dong · {len(have)} file duy nhat")

# 1) dong dang co lien quan Tap43
rel = sorted(f for f in have if re.search(r"tap43|t43", f, re.I))
print(f"\n[A] Dong hien co lien quan Tap43: {len(rel)}")
for f in rel:
    print("   ", f)

# 2) tai san thuc te cua Tap43 tren dia ma chua co dong
BG = ROOT / "assets" / "bg"
bg43 = sorted(p.name for p in BG.glob("t43_*.png"))
print(f"\n[B] Nen Tap43 tren dia: {len(bg43)}")

prod = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
missing = []
for sub in ("Tap43", "Tap43_EN", "Tap43_JA"):
    out = prod / sub / "xuat_ban"
    if not out.exists():
        continue
    for p in sorted(out.iterdir()):
        if not p.is_file():
            continue
        rel_p = p.relative_to(ROOT).as_posix()
        if rel_p not in have:
            missing.append(rel_p)
print(f"\n[C] File ban giao Tap43 CHUA co dong trong provenance ({len(missing)}):")
for f in missing:
    print("   ", f)

bg_missing = [f"assets/bg/{n}" for n in bg43 if f"assets/bg/{n}" not in have]
print(f"\n[D] Nen Tap43 CHUA co dong ({len(bg_missing)}):")
for f in bg_missing[:20]:
    print("   ", f)
if len(bg_missing) > 20:
    print(f"    ... va {len(bg_missing)-20} nen nua")
