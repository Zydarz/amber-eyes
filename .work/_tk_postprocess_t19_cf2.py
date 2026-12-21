# -*- coding: utf-8 -*-
"""Hau ky 46 nen CF FLUX.2 Tap 19 -> assets/bg/tk19_*.png 1080x1920 + provenance."""
import json
import pathlib
import shutil
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from PIL import Image  # noqa: E402

from _tk_postprocess_t18 import (  # noqa: E402
    PROV, W, H, crop_9x16, darken_bands_strict, noir_grade, vignette_grain, _gen_date,
)
from _tk_gen_bg_t19_cf2 import spec_names, prompt_for  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = HERE / "tk_img_raw_t19_cf2"
DST = ROOT / "assets" / "bg"


def main():
    DST.mkdir(parents=True, exist_ok=True)
    names = spec_names()
    jobs = [n for n in names if (RAW / (n + ".jpg")).exists() and not (DST / (n + ".png")).exists()]
    print("can hau ky: %d nen" % len(jobs))
    stamp = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk19_cf2_provenance_%s" % stamp)
    bak.mkdir(parents=True, exist_ok=True)
    if PROV.exists():
        shutil.copy2(PROV, bak / "provenance.json")

    prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
    items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
    index = {it.get("file"): it for it in items}
    added = updated = 0
    report = []
    for name in jobs:
        rp = RAW / (name + ".jpg")
        dst = DST / ("%s.png" % name)
        with Image.open(rp) as im:
            src_size = im.size
            im = im.convert("RGB")
            im = crop_9x16(im)
            if im.size != (W, H):
                im = im.resize((W, H), Image.Resampling.LANCZOS)
            im = noir_grade(im)
            im = vignette_grain(im)
            im, depth, hook_m, sub_m, streak = darken_bands_strict(im)
            note = "depth=%.2f hook=%.1f sub=%.1f streak=%.2f" % (depth, hook_m, sub_m, streak)
            im.save(dst, "PNG", optimize=True)
        report.append((name, "%dx%d" % src_size, dst.stat().st_size // 1024, note))
        rel = "assets/bg/%s.png" % name
        new_row = {
            "file": rel,
            "loai": "nen 9:16 dung cho clip TikTok Tap 19 (dung chung moi ngon ngu VI/EN/JA)",
            "cong_cu": ("Cloudflare Workers AI @cf/black-forest-labs/flux-2-klein-4b (multipart/form-data, "
                        "768x1365 doc, steps co dinh 4) qua .work/_tk_gen_bg_t19_cf2.py — SINH THUAN "
                        "text-to-image, KHONG dung anh tham chieu; prompt lam sach tu bg_jobs_tap19*.json "
                        "theo H26 §6.1 + 4 tang H21 (_tk_src_t18 STYLE/FRAME/NEG); hau ky noir §4"),
            "ngay": _gen_date(rp),
            "prompt": prompt_for(name),
            "seed": None,
            "nguon_anh_tham_chieu": None,
            "kich_thuoc_goc": list(src_size),
            "mo_ta": "nen doc 9:16 cho clip TikTok Tap 19 - %s (AI that)" % name,
            "font": None,
            "dieu_khoan": ("Anh sinh boi mo hinh FLUX.2 [klein] 4B cua Black Forest Labs tren Cloudflare "
                           "Workers AI (dieu khoan BFL qua Cloudflare); KHONG dung anh tham chieu. "
                           "Moi dung kinh doanh tren kenh YouTube/TikTok; tach 1/3 tren va 1/3 duoi "
                           "de chu phu de + the chu an toan TikTok (x 120-780)."),
            "kiem_tra_thuong_mai": "kich thuoc 1080x1920 dung chuan TikTok; noi dung anh do nguoi dung tu QC",
        }
        if rel in index:
            index[rel].update({k: v for k, v in new_row.items() if k != "file"})
            updated += 1
        else:
            items.append(new_row)
            index[rel] = new_row
            added += 1

    if jobs:
        if isinstance(prov, list):
            out = items
        else:
            out = prov
            for k in ("tai_san", "items"):
                if k in out:
                    out[k] = items
        PROV.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    for name, sz, kb, note in report:
        print("%-58s %-12s %6d KB  %s" % (name, sz, kb, note))
    print("\nprovenance: +%d dong · cap nhat %d dong · backup: %s" % (added, updated, bak))
    missing = [n for n in names if not (DST / ("%s.png" % n)).exists()]
    print("CHUA CO (%d): %s" % (len(missing), ", ".join(missing)) if missing else "DA DU %d/%d nen" % (len(names), len(names)))


if __name__ == "__main__":
    main()
