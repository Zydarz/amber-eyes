# -*- coding: utf-8 -*-
"""Ghép picture.mp4 + master wav -> <master>.mp4 cho Tập 29 (thay package.py CLI để KHÔNG ghi đè thumbnail/mô tả, T10/T15). py -3 _mux_t29.py vi|en|ja"""
import sys, subprocess, re, imageio_ffmpeg
from pathlib import Path
R = Path(__file__).resolve().parents[1]; FF = imageio_ffmpeg.get_ffmpeg_exe()
L = sys.argv[1]
d = {"vi": ("Tap29", "Tap29_master", "video3_t29"), "en": ("Tap29_EN", "Tap29_EN_master", "video3_EN_t29"), "ja": ("Tap29_JA", "Tap29_JA_master", "video3_JA_t29")}[L]
xb = R / "02_SAN_XUAT/Ho_So_Toi_Pham" / d[0] / "xuat_ban"; pic = R / ".work" / d[2] / "picture.mp4"
out = xb / (d[1] + ".mp4")
if out.exists():
    bak = R / ".work/_cu" / f"{d[1]}_mp4_truoc_20261202.mp4"
    if not bak.exists(): out.replace(bak); print("sao luu", bak)
subprocess.run([FF, "-y", "-v", "error", "-i", str(pic), "-i", str(xb / (d[1] + ".wav")), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
def dur(p):
    r = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r); return int(m[1])*3600+int(m[2])*60+float(m[3])
print(L, out, f"{out.stat().st_size/1048576:.1f} MB", "mp4", round(dur(out), 2), "picture", round(dur(pic), 2), "wav", round(dur(xb/(d[1]+'.wav')), 2))
r = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
print("  LUFS", re.findall(r"I:\s*(-?[\d.]+) LUFS", r)[-1], "TP", re.findall(r"Peak:\s*(-?[\d.]+) dBFS", r)[-1])
r = subprocess.run([FF, "-v", "error", "-i", str(out), "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
print("  giai ma loi:", len(r.strip().splitlines()))
