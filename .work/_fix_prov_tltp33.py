#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sửa ghi_chu provenance của ảnh tltp33_* từ 'TLHTP Tập 01' (hardcode trong script dùng chung) thành 'TLHTP Tập 33'."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance.json"
prov = json.loads(PROV.read_text(encoding="utf-8"))
n = 0
for r in prov:
    if r.get("file", "").startswith("assets/bg/tltp33_"):
        g = r.get("ghi_chu", "")
        if "TLHTP Tập 01" in g:
            r["ghi_chu"] = g.replace("TLHTP Tập 01", "TLHTP Tập 33")
            n += 1
PROV.write_text(json.dumps(prov, ensure_ascii=False, indent=2), encoding="utf-8")
print("patched", n)
