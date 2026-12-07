# -*- coding: utf-8 -*-
"""Thumbnail 1280x720 cho Tin nóng Jensen Huang (VI/EN/JA) — chỉ gọi package.thumbnail(), KHÔNG chạy package.py --mux. py -3 .work/jh_thumb.py"""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / ".work"))
B = ROOT / "02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JensenHuang"
for code, lang, d in (("vi", None, "TinNong_JensenHuang"), ("en", "en", "TinNong_JensenHuang_EN"), ("ja", "ja", "TinNong_JensenHuang_JA")):
    os.environ["AE_EP"] = "JH"
    if lang: os.environ["AE_LANG"] = lang
    else: os.environ.pop("AE_LANG", None)
    for m in ("edition", "package"): sys.modules.pop(m, None)
    import edition as ED, package as P
    P.OUT_DIR = B / d / "xuat_ban"; P.thumbnail()
    t = P.OUT_DIR / "thumbnail.png"; print(code, t, t.stat().st_size, ED.EP["thumb"], ED.EP["thumb_bg"])
