# -*- coding: utf-8 -*-
import re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FF = str(ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe")
R = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham"
for lg, f in {"vi": R/"Tap55/xuat_ban/Tap55_master.mp3",
              "en": R/"Tap55_EN/xuat_ban/Tap55_EN_master.mp3",
              "ja": R/"Tap55_JA/xuat_ban/Tap55_JA_master.mp3"}.items():
    r = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(f), "-vn",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    s = r.stderr[r.stderr.rfind("Summary"):]
    I = re.search(r"I:\s+(-?[\d.]+)", s); P = re.search(r"Peak:\s+(-?[\d.]+)", s)
    print(lg, "LUFS", I.group(1) if I else "?", "TP", P.group(1) if P else "?", "dBFS")
