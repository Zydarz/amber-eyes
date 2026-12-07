# -*- coding: utf-8 -*-
"""Tin nóng Jensen Huang: ghép picture.mp4 + master mp3 -> <master>.mp4 (AAC 192k), đo thời lượng/LUFS/TP/lỗi giải mã. py -3 .work/jh_mux.py vi|en|ja"""
import sys, subprocess, re, json
from pathlib import Path
R = Path(__file__).resolve().parents[1]; W = R / ".work"
FF = str(W / "ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe")
L = sys.argv[1]
d = {"vi": ("TinNong_JensenHuang", "JensenHuang_master", "video3_tJH", ""), "en": ("TinNong_JensenHuang_EN", "JensenHuang_EN_master", "video3_EN_tJH", "_EN"),
     "ja": ("TinNong_JensenHuang_JA", "JensenHuang_JA_master", "video3_JA_tJH", "_JA")}[L]
xb = R / "02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JensenHuang" / d[0] / "xuat_ban"; pic = W / d[2] / "picture.mp4"; mp3 = xb / (d[1] + ".mp3"); out = xb / (d[1] + ".mp4")
if out.exists():
    bak = W / "_cu" / f"{d[1]}_mp4_truoc_20261205.mp4"
    if not bak.exists(): out.replace(bak); print("sao luu", bak)
def dur(p):
    r = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r); return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
tl = json.load(open(W / f"timeline_s{d[3]}_tJH.json", encoding="utf-8"))["total"]
dp = dur(pic); print(L, "picture", round(dp, 2), "timeline.total", tl, "mp3", round(dur(mp3), 2), "lệch hình-total", round(dp - tl, 3))
if abs(dp - tl) > 0.05: sys.exit("TRƯỢT H14: picture.mp4 không khớp timeline.total ± 0,05 s")
subprocess.run([FF, "-y", "-v", "error", "-i", str(pic), "-i", str(mp3), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
print(L, out, f"{out.stat().st_size/1048576:.1f} MB", "mp4", round(dur(out), 2))
r = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
print("  LUFS", re.findall(r"I:\s*(-?[\d.]+) LUFS", r)[-1], "TP", re.findall(r"Peak:\s*(-?[\d.]+) dBFS", r)[-1])
r = subprocess.run([FF, "-v", "error", "-i", str(out), "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
print("  giai ma loi:", len(r.strip().splitlines()))
