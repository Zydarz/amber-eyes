#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích khung hình bằng chứng từ file master Tập 32:
  · 3 khung LIÊN TIẾP ở 1 câu thoại (H24: sóng badge phải đổi hình giữa các khung)
  · khung thẻ kết (H12: phải có chữ)
  · khung đầu hồi (đối chiếu mốc chương trong mô tả)
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("D:/TEST/Gax/amber-eyes")
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def grab(mp4, t, dst):
    subprocess.run([str(FF), "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(mp4),
                    "-frames:v", "1", str(dst)], check=True)
    return dst


def main():
    for lang in (sys.argv[1:] or ["vi", "en", "ja"]):
        suf = SUF[lang]
        mp4 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp4"
        if not mp4.exists():
            print(f"[{lang}] chưa có {mp4.name}")
            continue
        out = ROOT / f".work/_t32_frames_{lang}"
        out.mkdir(exist_ok=True)
        tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8"))
        # 1 câu thoại ở giữa hồi 2 (có vai đang nói)
        cand = [i for i in tl["items"] if i["act"] == 2 and i["end"] - i["start"] > 6]
        it = cand[len(cand) // 2]
        t = (it["start"] + it["end"]) / 2
        print(f"[{lang}] câu {it['id']} ({it['start']:.2f}–{it['end']:.2f}s) → 3 khung liên tiếp tại {t:.2f}s")
        for k, dt in enumerate((0.0, 0.2, 0.4)):
            grab(mp4, t + dt, out / f"wave_{k}_{t + dt:.1f}.png")
        # thẻ kết
        total = tl["total"]
        grab(mp4, total - 5, out / f"endcard_{total-5:.0f}.png")
        grab(mp4, total - 2, out / f"endcard_{total-2:.0f}.png")
        # đầu mỗi hồi
        for a, (s, e) in tl["acts"].items():
            grab(mp4, s + 1.0, out / f"act{a}_start.png")
        print(f"   → {out}")


if __name__ == "__main__":
    main()
