#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi mục provenance cho thành phẩm audio Tập 36 (Quái Vật Florence) — VI/EN/JA.

Chạy SAU khi cả 3 master đã dựng xong. Idempotent: mục đã có thì không nhân đôi.

    /Users/duonganhhai/ai/.venv/bin/python .work/_provenance_t36.py
"""
import json
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "provenance.json"
NGAY = "2026-12-08"
CASE = "tập 36 — Quái Vật Florence (Ý, 1968–1985)"
CONG_CU = ("Higgs Audio v3 (bosonai/higgs-audio-v3-tts-4b, MLX) clone giọng từ clip VoxCPM2; "
           "QC bằng faster-whisper (CER) + UTMOSv2 (MOS); trộn bằng .work/build_audio3.py")
DIEU_KHOAN = ("Giọng tổng hợp từ mô tả văn bán (VoxCPM2), không clone giọng người thật; Apache-2.0, "
              "thương mại tự do; nhạc/SFX kho của dự án")


def master_seconds(p: pathlib.Path) -> float | None:
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "csv=p=0", str(p)], capture_output=True, text=True, timeout=60)
        return round(float(out.stdout.strip()), 1)
    except Exception:
        return None


def main() -> None:
    rows = json.loads(PROV.read_text(encoding="utf-8"))
    have = {r.get("file") for r in rows}
    added = 0
    for suf, lang in (("", "Tiếng Việt"), ("_EN", "Tiếng Anh"), ("_JA", "Tiếng Nhật")):
        base = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap36{suf}" / "xuat_ban"
        for ext, kind in (("mp3", "master audio"), ("wav", "master audio (WAV 44,1 kHz stereo)")):
            f = base / f"Tap36{suf}_master.{ext}"
            if not f.exists():
                print(f"BỎ QUA (chưa có): {f.name}")
                continue
            key = f.relative_to(ROOT).as_posix()
            if key in have:
                continue
            dur = master_seconds(f)
            rows.append({
                "file": key,
                "loai": (f"{kind} {CASE} · {lang} · 237 câu"
                         + (f" · {dur}s" if dur else "") + " · Higgs Audio v3 + giọng mẫu VoxCPM2"),
                "cong_cu": CONG_CU,
                "ngay": NGAY,
                "prompt": None,
                "seed": None,
                "font": None,
                "dieu_khoan": DIEU_KHOAN,
                "kiem_tra_thuong_mai": "đạt",
            })
            added += 1
            print(f"+ {key}")
        # phụ đề + bảng nghe
        for name, loai in ((f"Tap36{suf}.srt", f"phụ đề {CASE} · {lang}"),
                           (f"CanNghe_Tap36{suf}_higgs.md",
                            f"bảng nghe kiểm tra (CER/MOS từng câu) {CASE} · {lang}")):
            f = base / name
            if not f.exists():
                continue
            key = f.relative_to(ROOT).as_posix()
            if key in have:
                continue
            rows.append({
                "file": key, "loai": loai, "cong_cu": "sinh tự động từ timeline + kết quả QC",
                "ngay": NGAY, "prompt": None, "seed": None, "font": None,
                "dieu_khoan": DIEU_KHOAN, "kiem_tra_thuong_mai": "đạt",
            })
            added += 1
            print(f"+ {key}")

    if added:
        PROV.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"provenance.json: +{added} mục · tổng {len(rows)}")
    else:
        print(f"provenance.json: không có mục mới (tổng {len(rows)})")


if __name__ == "__main__":
    main()
