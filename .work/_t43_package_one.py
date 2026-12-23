# -*- coding: utf-8 -*-
"""Đóng gói MỘT ngôn ngữ Tập 43: mux picture.mp4 + master wav (limiter theo edition) + thumbnail.

Tách riêng khỏi package.py vì package.py --mux luôn sinh description() (cần nguồn tham khảo
+ act_titles chưa có cho Tập 43) — gọi trực tiếp hàm mux()/thumbnail() để không ghi đè
mô tả bằng khung rỗng (T13/T15).

    AE_EP=43 AE_LANG=en py -3 .work/_t43_package_one.py en
"""
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import edition as ED  # noqa: E402
import package as PK  # noqa: E402

LANG = (sys.argv[1] if len(sys.argv) > 1 else ED.LANG).lower()
if LANG != ED.LANG:
    raise SystemExit(f"cần chạy lại với AE_LANG={LANG} (đang là {ED.LANG})")

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FF = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"

pic = ED.w("video3") / "picture.mp4"
audio = ED.w("audio_master.wav")          # .work/audio_master[_EN|_JA]_t43.wav
out = ED.OUT_DIR / (ED.MASTER + ".mp4")

if not pic.exists():
    raise SystemExit(f"thiếu picture: {pic}")
if not audio.exists():
    raise SystemExit(f"thiếu audio master: {audio}")

# A11 #117: in hash/mtime ngay trước khi ghép
for p in (ED.w("timeline_s.json"), ED.w("shots.json"), WORK / "build_video3.py",
          WORK / "edition.py", WORK / "package.py", pic, audio):
    if p.exists():
        import hashlib
        h = hashlib.sha256(p.read_bytes()).hexdigest()[:12]
        print(f"  {p.name:26s} {p.stat().st_size:>12d}  {time.strftime('%H:%M:%S', time.localtime(p.stat().st_mtime))}  {h}")

backup = ED.OUT_DIR / (ED.MASTER + ".mp4.bak_" + time.strftime("%Y%m%d_%H%M%S"))
if out.exists():
    shutil.copy(out, backup)
    print("sao lưu mp4 cũ ->", backup.name)

mux_af = ED.EP.get("mux_af", "alimiter=limit=0.7943:attack=5:release=50:level=disabled:latency=1")
cmd = [str(FF), "-y", "-v", "error", "-i", str(pic), "-i", str(audio),
       "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", mux_af,
       "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
print("mux:", " ".join(cmd))
subprocess.run(cmd, check=True)
print("->", out)

# thumbnail (dùng đúng EP["thumb_bg"]/EP["thumb"] của tập)
PK.thumbnail()
print("->", ED.OUT_DIR / "thumbnail.png")
