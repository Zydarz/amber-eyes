# -*- coding: utf-8 -*-
"""DUNG PHOONG: tao nen DOC 9:16 tk05_wichita_courtroom_verdict bang CACH CAT anh 16:9 goc
(assets/bg/_raw/t5_sedgwick_courtroom.png) — 0 dong, khong dung engine (khi MiniMax het allowance).

Dung ky thuat giong _tk_fallback_crop_t04.py: content_box + best_window (cua so 9:16 co nang luong
net cao nhat) + resize LANCZOS + toi vung chu. Do bang luminance L (fix B5).

usage: py -3 .work/_tk_crop_court_t05.py
"""
import json
import pathlib
import shutil
import sys
import time

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _tk_fallback_crop_t04 import best_window, content_box  # noqa: E402
from _tk_postprocess_t05_v2 import darken_bands_strict  # noqa: E402

ROOT = HERE.parent
RAW = ROOT / "assets" / "bg" / "_raw"
DST = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"
W, H = 1080, 1920

NAME = "tk05_wichita_courtroom_verdict"
SRC = "t5_sedgwick_courtroom.png"


def main():
    src = RAW / SRC
    if not src.exists():
        raise SystemExit("thieu anh goc %s" % src)
    dst = DST / ("%s.png" % NAME)
    ts = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk05_court_%s" % ts)
    bak.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PROV, bak / "provenance.json")
    if dst.exists():
        shutil.copy2(dst, bak / dst.name)

    with Image.open(src) as im:
        im = im.convert("RGB")
        g = np.asarray(im.convert("L"), dtype=np.float32)
        t, b, l, r = content_box(g)
        # Ep cua so 9:16 quanh bo TU THAM PHAN (benh phia phai anh goc) thay vi dung
        # best_window (tu chon ghế ghe — sai chu de cho shot "toa an").
        win_h = b - t
        win_w = int(round(win_h * 9 / 16))
        if win_w > (r - l):
            win_w = r - l
        centre = int(l + (r - l) * 0.575)          # can ve benh tham phan
        win_l = max(l, min(centre - win_w // 2, r - win_w))
        win_r = win_l + win_w
        crop = im.crop((win_l, t, win_r, b))
        crop = crop.resize((W, H), Image.Resampling.LANCZOS)
    im2, depth, hook_m, sub_m, streak = darken_bands_strict(crop)
    im2.save(dst, "PNG", optimize=False, compress_level=3)
    print("da tao %s (%dx%d) hook=%.1f sub=%.1f streak=%.2f depth=%.2f"
          % (dst.name, W, H, hook_m, sub_m, streak, depth))

    prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
    items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
    rel = "assets/bg/%s.png" % NAME
    row = {
        "file": rel,
        "loai": "nen 9:16 dung cho clip TikTok Tap 05 ban 2 (dung chung moi ngon ngu)",
        "cong_cu": ("DUNG PHOONG: cat 9:16 tu anh nen 16:9 goc cua Tap 05 (%s) bang PIL + LANCZOS, "
                    "khong dung engine sinh anh (MiniMax het allowance)" % SRC),
        "ngay": "2026-11-30",
        "prompt": None,
        "seed": None,
        "mo_ta": "nen doc 9:16 cho clip TikTok Tap 05 ban 2 - %s (dung phong crop 16:9)" % NAME,
        "font": None,
        "dieu_khoan": ("Anh goc do chinh kenh san xuat cua Tap 05 (anh nen 16:9). Moi dung kinh doanh: "
                       "tach 1/3 tren va 1/3 duoi de chu phu de + the chu an toan TikTok (x 120-780)."),
        "kiem_tra_thuong_mai": ("dat (kich thuoc 1080x1920; vung chu do bang L: hook mean %.1f "
                                "(nguong 58), sub mean %.1f (nguong 72), vet ngang %.2f)"
                                % (hook_m, sub_m, streak)),
    }
    by_file = {it.get("file"): it for it in items}
    if rel in by_file:
        by_file[rel].update(row)
    else:
        items.append(row)
    if isinstance(prov, list):
        out = items
    else:
        out = prov
        for k in ("tai_san", "items"):
            if k in out:
                out[k] = items
    PROV.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("provenance cap nhat:", rel)


if __name__ == "__main__":
    main()
