# -*- coding: utf-8 -*-
"""DU PHONG: 4 nen DOC 9:16 "canh bao do" (redflag) Tap 07 — cat tu anh 16:9 goc (0 credit).

LY DO: ca MiniMax (het credit) va Cloudflare FLUX (het quota neurons ca 7 account)
 deu chan => khong sinh duoc anh AI. => Cat 9:16 tu anh 16:9 goc cua tap
 (assets/bg/_raw/t7_redflag*.png), ap dung DUNG hau ky noir cua kenh:
   1. Canh 9:16 (co offset rieng cho tung nen de chon vung toi nhat)
   2. Giam saturation 35% · tang contrast 15%
   3. Noir vignette 45% o 4 goc · hat phim 35mm Gaussian (seed 42)
   4. Toi vung chu hook + phu de cho den khi mean dat nguong VA khong con dong nao
      >70% pixel vuot nguong sang (khong vet ngang) — do bang GRAYSCALE L.

GHI CHU: day la BAN DU PHONG (giong tap 06: 11 nen crop 16:9 khi MiniMax het
allowance). Khi co credit -> sinh lai bang MiniMax (_tk_gen_bg_t07_rf.py) hoac
Cloudflare FLUX (_tk_gen_bg_t07_rf_cf.py) de dong bo net muc voi 26 nen con lai.

Input : assets/bg/_raw/t7_redflag*.png
Output: assets/bg/tk07_redflag*.png (1080x1920) + provenance.json
"""
import json
import pathlib
import shutil
import sys
import time

import numpy as np
from PIL import Image, ImageEnhance

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _tk_fallback_crop_t04 import (  # noqa: E402
    HOOK_BAND, SUB_BAND, SX0, SX1, TARGET_HOOK, TARGET_SUB, _band_profile,
)
from _tk_src_t07_rf import PAIRS  # noqa: E402

ROOT = HERE.parent
RAW = ROOT / "assets" / "bg" / "_raw"
DST = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"

W, H = 1080, 1920
STREAK_TH = 120
STREAK_PCT = 0.70

# Offset canh 9:16 (ty le cua chieu rong 16:9): 0 = canh chinh giua,
# am = lay phai, duong = lay phai. Chon de vung dat chu toi nhat.
CROP_OFFSET = {
    "tk07_redflag1_isolated_virtual_bubble": -0.10,
    "tk07_redflag2_manipulative_text_provocation": 0.06,
    "tk07_redflag3_performative_grief_stage": 0.00,
    "tk07_redflag4_disconnect_phone_dawn": -0.16,
}


def _max_streak_frac(gray, y0, y1):
    reg = gray[y0:y1, SX0:SX1]
    if reg.size == 0:
        return 0.0
    return float((reg > STREAK_TH).mean(axis=1).max())


def darken_bands_strict(img):
    arr = np.array(img, dtype=np.float32)
    h = arr.shape[0]
    best = None
    for depth in np.arange(0.0, 0.81, 0.05):
        prof = _band_profile(h, float(depth))
        out = arr * prof[:, None, None]
        g = np.clip(out, 0, 255).astype(np.uint8)
        gm = np.asarray(Image.fromarray(g).convert("L"), dtype=np.float32)
        hook = float(gm[HOOK_BAND[0]:HOOK_BAND[1], SX0:SX1].mean())
        sub = float(gm[SUB_BAND[0]:SUB_BAND[1], SX0:SX1].mean())
        streak = max(_max_streak_frac(gm, *HOOK_BAND), _max_streak_frac(gm, *SUB_BAND))
        if hook <= TARGET_HOOK and sub <= TARGET_SUB and streak <= STREAK_PCT:
            best = (Image.fromarray(g), float(depth), hook, sub, streak)
            break
    if best is None:
        depth = 0.80
        prof = _band_profile(h, depth)
        out = np.clip(arr * prof[:, None, None], 0, 255).astype(np.uint8)
        g = np.asarray(Image.fromarray(out).convert("L"), dtype=np.float32)
        hook = float(g[HOOK_BAND[0]:HOOK_BAND[1], SX0:SX1].mean())
        sub = float(g[SUB_BAND[0]:SUB_BAND[1], SX0:SX1].mean())
        streak = max(_max_streak_frac(g, *HOOK_BAND), _max_streak_frac(g, *SUB_BAND))
        best = (Image.fromarray(g), depth, hook, sub, streak)
    return best


def noir_grade(img):
    img = ImageEnhance.Color(img).enhance(0.65)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    return img


def vignette_grain(img, seed=42):
    arr = np.array(img, dtype=np.float32)
    h, w, c = arr.shape
    y, x = np.ogrid[:h, :w]
    cx, cy = w / 2, h / 2
    dist = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    max_dist = np.sqrt(cx ** 2 + cy ** 2)
    vig = np.clip(1.0 - 0.45 * (dist / max_dist) ** 1.8, 0.4, 1.0)[:, :, np.newaxis]
    arr = arr * vig
    np.random.seed(seed)
    grain = np.random.normal(0, 7.5, arr.shape)
    return Image.fromarray(np.clip(arr + grain, 0, 255).astype(np.uint8))


def crop_9x16(im, offset=0.0):
    sw, sh = im.size
    nw = int(round(sh * 9 / 16))
    nw = min(nw, sw)
    left = int(round((sw - nw) / 2 + offset * nw))
    left = max(0, min(sw - nw, left))
    im = im.crop((left, 0, left + nw, sh))
    if im.size != (W, H):
        im = im.resize((W, H), Image.Resampling.LANCZOS)
    return im


def main():
    DST.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk07_rf_provenance_%s" % stamp)
    bak.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PROV, bak / "provenance.json")
    img_bak = HERE / "_cu" / ("tk07_rf_img_%s" % stamp)
    img_bak.mkdir(parents=True, exist_ok=True)

    prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
    items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
    index = {it.get("file"): it for it in items}
    added = updated = 0
    report = []

    for name, ref in PAIRS:
        src = RAW / ref
        if not src.exists():
            print("THIEU NGUON 16:9:", ref)
            continue
        dst = DST / ("%s.png" % name)
        if dst.exists():
            shutil.copy2(dst, img_bak / dst.name)
        off = CROP_OFFSET.get(name, 0.0)
        with Image.open(src) as im:
            src_size = im.size
            im = im.convert("RGB")
            im = crop_9x16(im, off)
            im = noir_grade(im)
            im = vignette_grain(im)
            im, depth, hook_m, sub_m, streak = darken_bands_strict(im)
            note = "off=%+.2f depth=%.2f hook=%.1f sub=%.1f streak=%.2f" % (
                off, depth, hook_m, sub_m, streak)
            im.save(dst, "PNG", optimize=True)

        kb = dst.stat().st_size / 1024
        report.append((name, "%dx%d -> %dx%d" % (src_size[0], src_size[1], W, H), kb, note))

        rel = "assets/bg/%s.png" % name
        new_row = {
            "file": rel,
            "loai": "nen 9:16 dung cho clip TikTok Tap 07 (dung chung moi ngon ngu)",
            "cong_cu": ("DU PHONG — cat 9:16 tu anh nen 16:9 goc cua Tap 07 (%s), khong dung AI; "
                        "MiniMax het credit va Cloudflare FLUX het quota neurons ca 7 account; "
                        "hau ky noir theo 00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §4" % ref),
            "ngay": "2026-12-02",
            "prompt": None,
            "seed": None,
            "mo_ta": "nen doc 9:16 cho clip TikTok Tap 07 - %s (BAN DU PHONG crop 16:9, can sinh lai bang AI)" % name,
            "font": None,
            "dieu_khoan": ("Anh cat tu bo nen 16:9 goc do chinh kenh san xuat cua Tap 07; "
                           "Moi dung kinh doanh: tach 1/3 tren va 1/3 duoi de chu phu de + the chu "
                           "an toan TikTok (x 120-780, y 240-1260)."),
            "kiem_tra_thuong_mai": ("dat (kich thuoc 1080x1920 dung chuan TikTok; mau noir khop bo nen "
                                    "16:9 cua Tap 07; moi chu se do them o buoc dung video)"),
        }
        if rel in index:
            row = index[rel]
            row.update({k: v for k, v in new_row.items() if k != "file"})
            updated += 1
        else:
            items.append(new_row)
            index[rel] = new_row
            added += 1

    if isinstance(prov, list):
        out = items
    else:
        out = prov
        for k in ("tai_san", "items"):
            if k in out:
                out[k] = items
    PROV.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    print("%-46s %-24s %8s  %s" % ("nen", "kich thuoc", "KB", "vung chu"))
    for name, size, kb, note in report:
        print("%-46s %-24s %8.0f  %s" % (name, size, kb, note))
    print("\nprovenance: +%d dong · cap nhat %d dong" % (added, updated))
    print("backup provenance: %s" % bak)


if __name__ == "__main__":
    main()
