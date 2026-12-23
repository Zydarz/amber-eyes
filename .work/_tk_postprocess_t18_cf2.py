# -*- coding: utf-8 -*-
"""Hau ky nen Tap 18 con thieu: 2 JPG MiniMax tho + cac JPG Cloudflare FLUX.2.

Chi xu ly ten nao CHUA co assets/bg/tk18_<ten>.png (khong ghi de 8 nen MiniMax da co).
Dung lai ham hau ky cua _tk_postprocess_t18 (noir grade + vignette/grain seed 42 +
toi vung chu hook/sub), chi them provenance dung cong cu theo nguon anh.
Backup provenance truoc khi ghi (L5).
"""
import json
import pathlib
import shutil
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from PIL import Image  # noqa: E402

from _tk_postprocess_t18 import (  # noqa: E402
    DST, PROV, W, H, crop_9x16, darken_bands_strict, noir_grade, vignette_grain, _gen_date,
)
from _tk_src_t18 import PAIRS, prompt_for  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
RAW_MM = HERE / "tk_img_raw_t18"
RAW_CF = HERE / "tk_img_raw_t18_cf2"


def collect():
    out = []  # (path, cong_cu)
    for rp in sorted(RAW_MM.glob("tk18_*.jpg")):
        if not (DST / (rp.stem + ".png")).exists():
            out.append((rp, "MiniMax"))
    for rp in sorted(RAW_CF.glob("tk18_*.jpg")):
        if not (DST / (rp.stem + ".png")).exists():
            out.append((rp, "Cloudflare FLUX.2"))
    return out


def main():
    DST.mkdir(parents=True, exist_ok=True)
    jobs = collect()
    print("can hau ky: %d nen" % len(jobs))
    if not jobs:
        missing = [n for n, _ in PAIRS if not (DST / ("%s.png" % n)).exists()]
        print("CHUA CO (%d): %s" % (len(missing), ", ".join(missing)))
        return

    stamp = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk18_cf2_provenance_%s" % stamp)
    bak.mkdir(parents=True, exist_ok=True)
    if PROV.exists():
        shutil.copy2(PROV, bak / "provenance.json")

    ref_of = {n: r for n, r in PAIRS}
    prov = json.loads(PROV.read_text(encoding="utf-8-sig"))
    items = prov if isinstance(prov, list) else prov.get("tai_san", prov.get("items", []))
    index = {it.get("file"): it for it in items}
    added = updated = 0
    report = []

    for rp, source in jobs:
        name = rp.stem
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
        report.append((name, source, "%dx%d" % src_size, dst.stat().st_size // 1024, note))

        rel = "assets/bg/%s.png" % name
        if source == "Cloudflare FLUX.2":
            cong_cu = ("Cloudflare Workers AI @cf/black-forest-labs/flux-2-klein-4b (multipart/form-data, "
                       "768x1365 doc, steps co dinh 4) qua .work/_tk_gen_bg_t18_cf2.py — SINH THUAN "
                       "text-to-image, KHONG dung anh tham chieu; prompt 4 tang _tk_src_t18.py "
                       "(H19/H21/H26/V5/V9); hau ky noir theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §4")
            dieu_khoan = ("Anh sinh boi mo hinh FLUX.2 [klein] 4B cua Black Forest Labs tren Cloudflare "
                          "Workers AI (dieu khoan BFL qua Cloudflare); KHONG dung anh tham chieu. "
                          "Moi dung kinh doanh tren kenh YouTube/TikTok; tach 1/3 tren va 1/3 duoi "
                          "de chu phu de + the chu an toan TikTok (x 120-780).")
        else:
            cong_cu = ("MiniMax image-generation (mcode-tools connector__matrix__generate_image) - "
                       "SINH THUAN (text-to-image, KHONG dung anh tham chieu); aspect_ratio 9:16, area 2K; "
                       "hau ky noir theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §4")
            dieu_khoan = ("Anh sinh boi mo hinh AI cua MiniMax qua mcode-tools; KHONG dung anh tham "
                          "chieu vi bo nen 16:9 Tap 18 khong con tren dia. Moi dung kinh doanh tren "
                          "kenh YouTube/TikTok; tach 1/3 tren va 1/3 duoi de chu phu de + the chu "
                          "an toan TikTok (x 120-780, y 240-1260).")
        new_row = {
            "file": rel,
            "loai": "nen 9:16 dung cho clip TikTok Tap 18 (dung chung moi ngon ngu VI/EN/JA)",
            "cong_cu": cong_cu,
            "ngay": _gen_date(rp),
            "prompt": prompt_for(name),
            "seed": None,
            "nguon_anh_tham_chieu": None,
            "kich_thuoc_goc": list(src_size),
            "mo_ta": "nen doc 9:16 cho clip TikTok Tap 18 - %s (AI that)" % name,
            "font": None,
            "dieu_khoan": dieu_khoan,
            "kiem_tra_thuong_mai": ("kich thuoc 1080x1920 dung chuan TikTok; noi dung anh do nguoi dung tu QC"),
        }
        if rel in index:
            index[rel].update({k: v for k, v in new_row.items() if k != "file"})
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

    for name, source, sz, kb, note in report:
        print("%-58s %-18s %-12s %6d KB  %s" % (name, source, sz, kb, note))
    print("\nprovenance: +%d dong · cap nhat %d dong · backup: %s" % (added, updated, bak))
    missing = [n for n, _ in PAIRS if not (DST / ("%s.png" % n)).exists()]
    print("CHUA CO (%d): %s" % (len(missing), ", ".join(missing)) if missing else "DA DU %d/%d nen" % (len(PAIRS), len(PAIRS)))


if __name__ == "__main__":
    main()
