#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra cac lot segN_of4.mp4 cua Tap 35: co dung do dai voi moc thoi gian cua lot khong.

Render bi cat giua chung (gioi han 4 gio cua task nen) co the de lai segN_of4.mp4 DUNG 1 MB
=> driver _render_t35.py se BO QUA lot do (check size > 1_000_000) => video hong.
Script nay do lai tung lot bang ffprobe va bao lot nao thieu.

  py -3 .work/_chk_segs_t35.py EN
"""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / ".work"
FF = subprocess.run(["py", "-3", "-c", "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"],
                    capture_output=True, text=True).stdout.strip()
# ffprobe rieng (imageio_ffmpeg chi co ffmpeg)
FFPROBE = W / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffprobe.exe"
if not FFPROBE.exists():
    raise SystemExit("thieu ffprobe: " + str(FFPROBE))

LANG = (sys.argv[1] if len(sys.argv) > 1 else "EN").upper()
OF = 4
CFG = {
    "VI": ("video3_t35", "timeline_s_t35.json"),
    "EN": ("video3_EN_t35", "timeline_s_EN_t35.json"),
    "JA": ("video3_JA_t35", "timeline_s_JA_t35.json"),
}
vd_name, tl_name = CFG[LANG]
vd = W / vd_name
total = float(json.loads((W / tl_name).read_text(encoding="utf-8"))["total"])
step = total / OF

print(f"{LANG}: timeline.total={total:.3f}s  step={step:.3f}s  dir={vd}")
bad = []
for k in range(1, OF + 1):
    seg = vd / f"seg{k}_of{OF}.mp4"
    t0 = (k - 1) * step
    t1 = total if k == OF else k * step
    exp = t1 - t0
    if not seg.exists():
        print(f"  lot {k}: THIEU {seg.name}  (can render lai)")
        bad.append(k)
        continue
    size = seg.stat().st_size
    out = subprocess.run([str(FFPROBE), "-v", "error", "-select_streams", "v:0",
                          "-show_entries", "stream=duration,nb_frames",
                          "-of", "default=nw=1:nk=1", str(seg)],
                         capture_output=True, text=True).stdout.split()
    dur = float(out[0]) if out and out[0] not in ("N/A", "") else -1.0
    nfr = int(out[1]) if len(out) > 1 and out[1].isdigit() else -1
    exp_fr = round(exp * 30)
    ok = abs(dur - exp) <= 0.6 and nfr >= exp_fr - 3
    print(f"  lot {k}: {seg.name}  {size/1e6:6.1f} MB  dur={dur:.3f}s (can {exp:.3f}s)  "
          f"frames={nfr} (can ~{exp_fr})  {'OK' if ok else 'THIEU/SAI -> can render lai'}")
    if not ok:
        bad.append(k)

pic = vd / "picture.mp4"
if pic.exists():
    print(f"  picture.mp4: {pic.stat().st_size/1e6:.1f} MB")
print("LOT CAN RENDER LAI: " + (", ".join(str(k) for k in bad) if bad else "khong co"))
