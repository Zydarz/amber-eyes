# -*- coding: utf-8 -*-
"""Đo master Tap55 x3 ngon ngu: LUFS/TP (loudnorm measure), khoang cam >0.3s @-60dB (silencedetect)."""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
R = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham"
FILES = {
    "vi": R / "Tap55/xuat_ban/Tap55_master.mp3",
    "en": R / "Tap55_EN/xuat_ban/Tap55_EN_master.mp3",
    "ja": R / "Tap55_JA/xuat_ban/Tap55_JA_master.mp3",
}
for lg, f in FILES.items():
    r = subprocess.run([str(FF), "-hide_banner", "-i", str(f), "-vn", "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
    vals = {}
    if m:
        for k in ("input_i", "input_tp", "input_lra"):
            mm = re.search(rf'"{k}"\s*:\s*(-?[\d.]+)', m.group(0))
            vals[k] = float(mm.group(1)) if mm else None
    r2 = subprocess.run([str(FF), "-hide_banner", "-i", str(f), "-vn", "-af",
                         "silencedetect=noise=-60dB:d=0.3", "-f", "null", "-"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    sil = re.findall(r"silence_(?:start|end):\s*([\d.]+)", r2.stderr)
    ends = re.findall(r"silence_end:\s*([\d.]+)\s*\|[^|]*silence_duration:\s*([\d.]+)", r2.stderr)
    worst = max((float(d) for _, d in ends), default=0.0)
    print(f"[{lg}] I={vals.get('input_i')} LUFS · TP={vals.get('input_tp')} dBFS · LRA={vals.get('input_lra')} · "
          f"cam>-60dB/0.3s: {len(ends)} khoang, dai nhat {worst:.2f}s")
