#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đặt giọng mẫu cho vai N2 của Tập 28 trong bảng gán vai (L4 — chỉ chạy sau khi người dùng chốt).

    python3 .work/set_voice_t28.py --lang vi --n2 M_MID.wav --note "..."
    python3 .work/set_voice_t28.py --lang vi --n2 M_LOW.wav

Lưu bản gốc vào .work/_cu/t28_20261126/ trước khi ghi (L5) và ghi lại lý do trong bảng gán vai (L6).
"""
import argparse
import datetime
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
BACKUP = WORK / "_cu" / "t28_20261126"
MAPS = {"vi": "g9_role_map.json", "en": "g9_role_map_EN.json", "ja": "g9_role_map_JA.json"}
DIRS = {
    "vi": [ROOT / "assets" / "voice_ref_voxcpm2", ROOT / "assets" / "voice_ref_voxcpm2_dc2",
           ROOT / "assets" / "voice_ref_voxcpm2_dc3", ROOT / "assets" / "voice_ref_voxcpm2_g9",
           ROOT / "assets" / "voice_ref_voxcpm2_extra"],
    "en": [WORK / "kaggle_higgs" / "dataset_voxcpm2_en"],
    "ja": [WORK / "kaggle_higgs" / "dataset_voxcpm2_ja"],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--role", default="N2")
    ap.add_argument("--n2", required=True, help="tên file giọng mẫu, ví dụ M_MID.wav")
    ap.add_argument("--note", default="")
    args = ap.parse_args()

    mp = WORK / MAPS[args.lang]
    d = json.loads(mp.read_text(encoding="utf-8"))
    old = d.get(args.role)
    hit = None
    for base in DIRS[args.lang]:
        c = base / args.n2
        if c.exists():
            hit = c
            break
    if hit is None:
        raise SystemExit(f"Không tìm thấy file giọng mẫu {args.n2} trong {DIRS[args.lang]}")
    if not hit.with_suffix(".txt").exists():
        raise SystemExit(f"Thiếu file .txt kèm theo: {hit.with_suffix('.txt')}")

    BACKUP.mkdir(parents=True, exist_ok=True)
    bak = BACKUP / (mp.name + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
    shutil.copy2(mp, bak)

    d[args.role] = args.n2
    d["_t28_" + datetime.date.today().isoformat()] = (
        f"Vai {args.role} (Tập 28) đổi từ '{old}' sang '{args.n2}' — {args.note}. "
        f"Bản gốc: {bak.relative_to(ROOT)}")
    mp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{mp.name}: {args.role} {old} → {args.n2}")
    print(f"  file: {hit}")
    print(f"  sao lưu: {bak}")


if __name__ == "__main__":
    main()
