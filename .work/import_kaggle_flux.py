#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nhập ảnh Kaggle FLUX đã QC vào assets/bg/ + ghi provenance. Dùng: py -3 .work/import_kaggle_flux.py XX
Nguồn: .work/_kaggle_out/tXX/png/*.png. KHÔNG ghi đè ảnh có sẵn; sai kích thước/tên => bỏ qua và báo."""
import json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image
W = Path(__file__).parent; ROOT = W.parent
t = int(sys.argv[1])
src = W / "_kaggle_out" / f"t{t}" / "png"
jobs = {x["name"]: x for x in json.load(open(W / f"bg_jobs_tap{t}.json", encoding="utf-8"))}
ok, skip, bad, shard = 0, [], [], []
seeds = {n: t * 10000 + i for i, n in enumerate(jobs, 1)}
for f in sorted(src.glob("*.png")):
    n = f.stem
    dst = ROOT / "assets" / "bg" / f.name
    if n not in jobs: bad.append((n, "tên không có trong bg_jobs")); continue
    try:
        im = Image.open(f); im.verify(); im = Image.open(f)
        if im.size != (2112, 1188): bad.append((n, f"kích thước {im.size}")); continue
    except Exception as e:
        bad.append((n, f"lỗi file {e}")); continue
    if dst.exists(): skip.append(n); continue
    shutil.copy2(f, dst); ok += 1
    shard.append({"file": f"assets/bg/{f.name}", "loai": "nền 16:9 dùng chung các ngôn ngữ",
                  "cong_cu": "Kaggle GPU · black-forest-labs/FLUX.2-klein-4B (5 steps, guidance 2.2)",
                  "ngay": "2026-12-01", "prompt": jobs[n]["prompt"], "seed": seeds[n], "nguon_anh_tham_chieu": None,
                  "kich_thuoc_goc": [2112, 1188], "dieu_khoan": "FLUX.2-klein-4B (Apache-2.0) · Kaggle Terms of Use",
                  "kiem_tra_thuong_mai": "đạt", "ghi_chu": "Sinh bằng Kaggle FLUX, chuẩn Deep Noir H21; QC soi mắt do người dùng làm và duyệt đạt"})
(W / f"_prov_shard_t{t}.json").write_text(json.dumps(shard, ensure_ascii=False, indent=1), encoding="utf-8")
missing = [n for n in jobs if not (ROOT / "assets" / "bg" / f"{n}.png").exists()]
print(f"T{t}: nhập {ok} · đã có sẵn bỏ qua {len(skip)} · lỗi {len(bad)} · còn thiếu {len(missing)}/{len(jobs)}")
for b in bad[:20]: print("  LỖI", b)
for m in missing[:20]: print("  THIẾU", m)
