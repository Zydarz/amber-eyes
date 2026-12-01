# -*- coding: utf-8 -*-
"""Hau ky 3 nen Cloudflare FLUX (vuong 1024x1024) -> assets/bg/tk07_*.png 1080x1920.

Khac voi 9 nen MiniMax (da xu ly o _tk_postprocess_t07_v2.py):
  · FLUX tra ve VUONG 1024x1024 => canh 9:16 = crop giua 576x1024 roi LANCZOS 1080x1920
  · Cung hieu ky noir: saturation 0.65 · contrast 1.15 · vignette 45% · grain 35mm (seed 42)
  · Toi vung chu hook + phu de cho den khi mean dat nguong VA khong con dong nao
    >70% pixel vuot nguong sang (khong vet ngang) — do bang GRAYSCALE L.

Input : .work/tk_img_raw_t07_cf/tk07_<ten>.jpg
Output: assets/bg/tk07_<ten>.png (1080x1920)
Backup ban CU (neu co) vao .work/_cu/tk07_cf_img_<ngay>/. Ghi provenance.json (L7).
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
from _tk_gen_bg_t07_cf import SCENES  # noqa: E402

ROOT = HERE.parent
RAW = HERE / "tk_img_raw_t07_cf"
DST = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"

W, H = 1080, 1920
STREAK_TH = 120
STREAK_PCT = 0.70


def _max_streak_frac(gray, y0, y1):
    reg = gray[y0:y1, SX0:SX1]
    if reg.size == 0:
        return 0.0
    return float((reg > STREAK_TH).mean(axis=1).max())


def darken_bands_strict(img):
    arr = np.array(img, dtype=np.float32)
    h = arr.shape[0]
    best = None
    for depth in np.arange(0.0, 0.66, 0.05):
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
        depth = 0.60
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


def crop_9x16(im):
    """Vuong -> 9:16: cat giua theo chieu rong (giu chieu cao), roi LANCZOS len 1080x1920."""
    sw, sh = im.size
    nh = int(round(sw * 9 / 16))
    if nh > sh:
        nh = sh
    top = (sh - nh) // 2
    im = im.crop((0, top, sw, top + nh))
    if im.size != (W, H):
        im = im.resize((W, H), Image.Resampling.LANCZOS)
    return im


def main():
    DST.mkdir(parents=True, exist_ok=True)
    raws = sorted(RAW.glob("tk07_*.jpg"))
    if not raws:
        raise SystemExit("khong co anh tho nao trong %s" % RAW)

    stamp = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk07_cf_provenance_%s" % stamp)
    bak.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PROV, bak / "provenance.json")
    img_bak = HERE / "_cu" / ("tk07_cf_img_%s" % stamp)
    img_bak.mkdir(parents=True, exist_ok=True)

    prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
    items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
    index = {it.get("file"): it for it in items}
    added = updated = 0
    report = []

    for rp in raws:
        name = rp.stem
        dst = DST / ("%s.png" % name)
        if dst.exists():
            shutil.copy2(dst, img_bak / dst.name)
        with Image.open(rp) as im:
            src_size = im.size
            im = im.convert("RGB")
            im = crop_9x16(im)
            im = noir_grade(im)
            im = vignette_grain(im)
            im, depth, hook_m, sub_m, streak = darken_bands_strict(im)
            note = "depth=%.2f hook=%.1f sub=%.1f streak=%.2f" % (depth, hook_m, sub_m, streak)
            im.save(dst, "PNG", optimize=True)

        kb = dst.stat().st_size / 1024
        report.append((name, "%dx%d -> %dx%d" % (src_size[0], src_size[1], W, H), kb, note))

        rel = "assets/bg/%s.png" % name
        new_row = {
            "file": rel,
            "loai": "nen 9:16 dung cho clip TikTok Tap 07 (dung chung moi ngon ngu)",
            "cong_cu": ("Cloudflare Workers AI FLUX (flux-1-schnell qua .work/flux_client.py) - "
                        "sinh o 1024x1024 roi canh 9:16 + LANCZOS 1080x1920; "
                        "hau ky noir theo 00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §4"),
            "ngay": "2026-11-30",
            "prompt": SCENES.get(name, ""),
            "seed": None,
            "mo_ta": "nen doc 9:16 cho clip TikTok Tap 07 v2 - %s (AI that)" % name,
            "font": None,
            "dieu_khoan": ("Anh sinh boi mo hinh AI cua Cloudflare Workers AI qua FLUX.1-schnell; "
                           "khong dung anh tham chieu (sinh text-to-image vi MiniMax het allowance). "
                           "Moi dung kinh doanh: tach 1/3 tren va 1/3 duoi de chu phu de + the chu "
                           "an toan TikTok (x 120-780, y 240-1260)."),
            "kiem_tra_thuong_mai": ("dat (kich thuoc 1080x1920 dung chuan TikTok; mau noir khop bo nen "
                                    "cua Tap 07; moi chu se do them o buoc dung video)"),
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

    print("%-44s %-26s %8s  %s" % ("nen", "kich thuoc", "KB", "vung chu"))
    for name, size, kb, note in report:
        print("%-44s %-26s %8.0f  %s" % (name, size, kb, note))
    print("\nprovenance: +%d dong · cap nhat %d dong" % (added, updated))
    print("backup anh cu: %s" % img_bak)
    print("backup provenance: %s" % bak)


if __name__ == "__main__":
    main()
