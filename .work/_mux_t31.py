# -*- coding: utf-8 -*-
"""Ghép picture.mp4 + master wav (trong xuat_ban) -> <master>.mp4 cho Tập 31, 3 ngôn ngữ. Chỉ mux (không thumbnail/mô tả). Đo A7 trên mp4."""
import subprocess, re, sys, glob
from pathlib import Path
R = Path(__file__).resolve().parent.parent; W = R/".work"
FF = glob.glob(str(W/"ffmpeg/*/bin/ffmpeg.exe"))[0]
def run(a): return subprocess.run([FF, "-hide_banner", "-nostats"]+a, capture_output=True, text=True, encoding="utf-8", errors="replace")
CFG = {"vi": ("Tap31", "Tap31_master", W/"video3_t31/picture.mp4", "alimiter=limit=0.7943:attack=5:release=50:level=disabled:latency=1"),
       "en": ("Tap31_EN", "Tap31_EN_master", W/"video3_EN_t31/picture.mp4", "alimiter=limit=0.63:attack=5:release=50:level=disabled:latency=1"),
       "ja": ("Tap31_JA", "Tap31_JA_master", W/"video3_JA_t31/picture.mp4", "alimiter=limit=0.63:attack=5:release=50:level=disabled:latency=1")}
for lang in (sys.argv[1:] or CFG):
    d, m, pic, af = CFG[lang]; xb = R/f"02_SAN_XUAT/Ho_So_Toi_Pham/{d}/xuat_ban"; wav = xb/f"{m}.wav"; out = xb/f"{m}.mp4"
    vd = run(["-i", str(wav), "-af", "volumedetect", "-f", "null", "-"]).stderr
    mx = re.findall(r"max_volume: (-?[\d.]+) dB", vd)
    print(f"[{lang}] đỉnh mẫu master wav: {mx} dB (trần limiter {af.split('limit=')[1].split(':')[0]})", flush=True)
    r = run(["-y", "-v", "error", "-i", str(pic), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
             "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)])
    if r.returncode: print("LỖI", r.stderr[-500:]); sys.exit(1)
    e = run(["-i", str(out), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = re.findall(r"I:\s*(-?[\d.]+) LUFS", e); TP = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", e)
    dur = re.findall(r"Duration: (\S+),", run(["-i", str(out)]).stderr)
    print(f"[{lang}] {out.name} {out.stat().st_size/1e6:.0f} MB · dài {dur[0]} · I {I[-1]} LUFS · TP {TP[-1]} dBFS", flush=True)
