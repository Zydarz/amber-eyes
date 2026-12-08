# -*- coding: utf-8 -*-
"""QC sau dong goi Tap 34 (VI/EN/JA): lech hinh-tieng, LUFS, true peak, giai ma, the ket."""
import json
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / ".work"
P = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham"
(W / "_t34").mkdir(exist_ok=True)


def run(args):
    return subprocess.run([FF, "-hide_banner"] + args, capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stderr


for lang, d, m, tl in (("VI", "Tap34", "Tap34_master", "timeline_s_t34.json"),
                       ("EN", "Tap34_EN", "Tap34_EN_master", "timeline_s_EN_t34.json"),
                       ("JA", "Tap34_JA", "Tap34_JA_master", "timeline_s_JA_t34.json")):
    mp4 = P / d / "xuat_ban" / (m + ".mp4")
    total = json.loads((W / tl).read_text(encoding="utf-8"))["total"]
    info = run(["-i", str(mp4)])
    vd = ad = None
    # thoi luong tung luong: giai ma nhanh bang -c copy
    for kind in ("v", "a"):
        s = run(["-i", str(mp4), "-map", f"0:{kind}:0", "-c", "copy", "-f", "null", "-"])
        t = re.findall(r"time=(\d+):(\d+):([\d.]+)", s)
        h, mi, se = t[-1]
        val = int(h) * 3600 + int(mi) * 60 + float(se)
        if kind == "v":
            vd = val
        else:
            ad = val
    e = run(["-i", str(mp4), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"])
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    dec = run(["-v", "error", "-i", str(mp4), "-f", "null", "-"]).strip()
    nerr = len(dec.splitlines()) if dec else 0
    png = W / "_t34" / f"qc_endcard_{lang}.png"
    run(["-y", "-v", "error", "-ss", f"{total - 7:.2f}", "-i", str(mp4), "-frames:v", "1",
         "-vf", "scale=960:-1", str(png)])
    res = re.search(r"Video: (\w+).*?(\d{3,4}x\d{3,4}).*?([\d.]+) fps", info)
    ok = (abs(vd - ad) <= 0.05 and abs(vd - total) <= 0.05 and -17 <= lufs <= -15
          and tp <= -1.5 and nerr == 0)
    print(f"{lang}: {res.groups() if res else '?'} | video {vd:.3f}s audio {ad:.3f}s timeline {total:.2f}s"
          f" | lech V-A {abs(vd - ad) * 1000:.0f} ms | {lufs} LUFS | TP {tp} dBTP | loi giai ma {nerr}"
          f" | {mp4.stat().st_size / 1e6:.0f} MB | {'DAT' if ok else 'TRUOT'}")
