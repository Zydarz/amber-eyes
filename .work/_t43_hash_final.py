# -*- coding: utf-8 -*-
"""Tính SHA-256 3 MP4 thành phẩm Tập 43 và đối chiếu dòng trong provenance.json."""
import hashlib
import json
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
prov = json.loads((ROOT / "provenance.json").read_text(encoding="utf-8"))
idx = {e["file"]: e for e in prov}

FILES = [
    "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.mp4",
    "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/Tap43_EN_master.mp4",
    "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/Tap43_JA_master.mp4",
]

for f in FILES:
    p = ROOT / f
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for blk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(blk)
    s = h.hexdigest()
    st = p.stat()
    rec = idx.get(f, {})
    ok = rec.get("sha256") == s
    print("%-22s %11d B  %s  sha=%s...  match_provenance=%s" % (
        p.name, st.st_size,
        time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
        s[:16], ok))
