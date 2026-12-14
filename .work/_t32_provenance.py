#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thêm dòng provenance cho sản phẩm Tập 32 (L7). Chạy lại được — bỏ qua mục đã có.

    py -3 .work/_t32_provenance.py
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance.json"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
LAB = {"vi": "Tiếng Việt", "en": "Tiếng Anh", "ja": "Tiếng Nhật"}
TOOL = ("Higgs Audio v3 clone giọng từ clip giọng mẫu VoxCPM2; bản VI có thêm lượt sinh lại "
        "bằng VoxCPM2 trên Kaggle (dataset amber-eyes-voxcpm-full-vi); trộn bằng "
        ".work/build_audio3.py; timeline dựng lại bằng ASR cửa sổ ngắn (H30) trên chính file mp3")
TERMS = ("Giọng tổng hợp từ mô tả văn bản (VoxCPM2), không clone giọng người thật; Apache-2.0, "
         "thương mại tự do; nhạc/SFX kho của dự án")


def dur(p):
    FP = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
    r = subprocess.run([str(FP), "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip()) if r.stdout.strip() else 0.0


def main():
    prov = json.loads(PROV.read_text(encoding="utf-8"))
    have = {r.get("file") for r in prov}
    add = []
    for lang in ("vi", "en", "ja"):
        suf = SUF[lang]
        d = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban"
        mp3 = d / f"Tap32{suf}_master.mp3"
        mp4 = d / f"Tap32{suf}_master.mp4"
        if mp3.exists():
            f = f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp3"
            if f not in have:
                add.append({"file": f,
                            "loai": f"master audio tập 32 — {LAB[lang]} · 240 câu · {dur(mp3):.0f}s",
                            "cong_cu": TOOL, "ngay": "2026-12-10", "prompt": None, "seed": None,
                            "font": None, "dieu_khoan": TERMS, "kiem_tra_thuong_mai": "đạt"})
        if mp4.exists():
            f = f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp4"
            if f not in have:
                add.append({"file": f,
                            "loai": f"video master tập 32 — {LAB[lang]} · 1920x1080@30 · {dur(mp4):.0f}s",
                            "cong_cu": "hình dựng bằng .work/build_video3.py (144 shot, nền assets/bg/t32_*) "
                                       "+ ghép audio master bằng .work/package.py --mux",
                            "ngay": "2026-12-11", "prompt": None, "seed": None, "font": None,
                            "dieu_khoan": "nền do kho dự án sinh bằng Cloudflare Workers AI FLUX "
                                          "(xem dòng provenance của từng ảnh nền); audio master ở trên",
                            "kiem_tra_thuong_mai": "đạt"})
    if not add:
        print("provenance: không có mục mới cần thêm")
        return
    prov.extend(add)
    PROV.write_text(json.dumps(prov, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"đã thêm {len(add)} mục vào provenance.json (tổng {len(prov)})")
    for a in add:
        print("   +", a["file"])


if __name__ == "__main__":
    main()
