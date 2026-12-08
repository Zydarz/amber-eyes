#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh ảnh nền cho tin nóng Jensen Huang bằng Cloudflare Workers AI (FLUX.1 schnell).

Dùng lại .work/flux_client.py (pool tài khoản + tự chuyển khi HTTP 429), KHÔNG sửa client dùng chung.
  --set long : 81 nền 16:9 -> assets/bg/jh_*.png      (2112x1188)  từ .work/bg_jobs_jh.json
  --set tk   : 64 nền 9:16 -> assets/bg/jhtk_*.png    (1080x1920)  từ .work/bg_jobs_jh_tk.json
Prompt dùng khoá "prompt_full" (STYLE + cảnh + MOOD corporate noir + NEG), không dùng ATMOSPHERE_CORE
mặc định của client vì nó ghi "hidden crime scene" — không hợp tin nóng doanh nghiệp.
Ảnh gốc của schnell là 1024x1024: 16:9 cắt dải ngang, 9:16 cắt dải dọc giữa rồi Lanczos lên.
Ghi provenance.json (L7). Ảnh sinh xong PHẢI soi mắt 100 % (H2/H19/H20) trước khi dùng.
"""
import argparse, json, sys, time
from datetime import date
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))
import flux_client as fc  # noqa: E402

OUT = ROOT / "assets" / "bg"
PROV = ROOT / "provenance.json"
SETS = {
    "long": {"jobs": WORK / "bg_jobs_jh.json", "size": (2112, 1188), "loai": "nền 16:9 tin nóng Jensen Huang"},
    "tk": {"jobs": WORK / "bg_jobs_jh_tk.json", "size": (1080, 1920), "loai": "nền dọc 9:16 TikTok tin nóng Jensen Huang"},
}


def grade(img, size):
    """Cắt đúng tỉ lệ từ giữa ảnh rồi chỉnh màu noir giống fc.post_process_noir (§4 QUY_TAC_TAO_ANH_KAGGLE_FLUX)."""
    w, h = img.size
    tw, th = size
    ar = tw / th
    if ar >= w / h:                       # ngang hơn ảnh gốc: cắt bớt chiều cao
        nh = int(round(w / ar)); top = (h - nh) // 2
        img = img.crop((0, top, w, top + nh))
    else:                                 # dọc hơn ảnh gốc: cắt bớt chiều rộng
        nw = int(round(h * ar)); left = (w - nw) // 2
        img = img.crop((left, 0, left + nw, h))
    img = img.resize(size, Image.Resampling.LANCZOS)
    img = ImageEnhance.Color(img).enhance(0.65)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    arr = np.array(img, dtype=np.float32)
    hh, ww, _ = arr.shape
    y, x = np.ogrid[:hh, :ww]
    dist = np.sqrt((x - ww / 2) ** 2 + (y - hh / 2) ** 2)
    vig = np.clip(1.0 - 0.45 * (dist / np.sqrt((ww / 2) ** 2 + (hh / 2) ** 2)) ** 2.2, 0.40, 1.0)
    arr = arr * vig[..., None] + np.random.normal(0, 5.0, arr.shape)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def sync_provenance(records, loai, size):
    prov = json.loads(PROV.read_text(encoding="utf-8"))
    idx = {r["file"]: i for i, r in enumerate(prov)}
    add = upd = 0
    for rec in records:
        e = {"file": rec["file"], "loai": loai, "cong_cu": f"Cloudflare Workers AI ({fc.DEFAULT_MODEL})",
             "ngay": str(date.today()), "prompt": rec["prompt"], "seed": None, "nguon_anh_tham_chieu": None,
             "kich_thuoc_goc": list(size), "dieu_khoan": "Cloudflare Workers AI Terms of Service",
             "kiem_tra_thuong_mai": "chưa kiểm — cần soi mắt H2/H19/H20 + đối chiếu điều khoản",
             "ghi_chu": "Tin nóng Jensen Huang; prompt_full (corporate noir); crop từ 1024x1024; chưa duyệt mắt"}
        if rec["file"] in idx:
            prov[idx[rec["file"]]] = e; upd += 1
        else:
            prov.append(e); idx[rec["file"]] = len(prov) - 1; add += 1
    PROV.write_text(json.dumps(prov, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"-> provenance.json: +{add} mới, ~{upd} cập nhật")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=SETS, required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", default="", help="danh sách tên ảnh (phẩy) — chỉ sinh các ảnh này, ngầm --force")
    a = ap.parse_args()
    cfg = SETS[a.set]
    jobs = json.loads(cfg["jobs"].read_text(encoding="utf-8"))
    if a.only:
        want = set(x.strip() for x in a.only.split(",") if x.strip())
        jobs = [j for j in jobs if j["name"] in want]
        a.force = True
    if a.limit:
        jobs = jobs[: a.limit]
    OUT.mkdir(parents=True, exist_ok=True)
    total, ok, fail, recs, t0 = len(jobs), 0, [], [], time.perf_counter()
    print(f"[{a.set}] {total} ảnh -> {cfg['size'][0]}x{cfg['size'][1]}", flush=True)
    for i, j in enumerate(jobs, 1):
        path = OUT / f"{j['name']}.png"
        rel = f"assets/bg/{j['name']}.png"
        if path.exists() and path.stat().st_size > 100_000 and not a.force:
            print(f"[{i:03d}/{total}] ĐÃ CÓ {j['name']}", flush=True); recs.append({"file": rel, "prompt": j["prompt_full"]}); ok += 1
            continue
        t = time.perf_counter()
        try:
            raw = fc.generate_image(j["prompt_full"], steps=4)
            grade(raw, cfg["size"]).save(path, format="PNG")
            recs.append({"file": rel, "prompt": j["prompt_full"]}); ok += 1
            print(f"[{i:03d}/{total}] OK {j['name']} ({time.perf_counter()-t:.1f}s, {path.stat().st_size//1024} KB)", flush=True)
        except Exception as ex:  # ghi lỗi, đi tiếp
            fail.append(j["name"]); print(f"[{i:03d}/{total}] LỖI {j['name']}: {str(ex)[:160]}", flush=True)
    if recs:
        sync_provenance(recs, cfg["loai"], (1024, 1024))
    print(f"XONG [{a.set}]: {ok}/{total} OK, {len(fail)} lỗi, {time.perf_counter()-t0:.0f}s", flush=True)
    if fail:
        print("LỖI:", ", ".join(fail))
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
