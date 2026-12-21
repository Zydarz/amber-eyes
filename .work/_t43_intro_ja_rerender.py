# -*- coding: utf-8 -*-
"""Dựng lại ĐẦU video JA Tập 43 sau khi sửa asset intro (font CJK cho nhãn tiếng Nhật).

Vì renderer tất định (H15) và intro chỉ chiếm 0–22,4 s, chỉ cần dựng lại part_00
(khung 0–6786) rồi nối (concat -c copy) với part_01..part_09 cũ (khung 6787–67865).

    py -3 .work/_t43_intro_ja_rerender.py
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FF = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"
FP = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffprobe.exe"

OLD = WORK / "video3_JA_t43"          # part_00..part_09 của lần dựng 22:02
NEW = WORK / "video3_JA_t43_intro"     # part mới (chỉ part_00 cần đổi)

# 6787 khung = 226,2333 s -> dùng 226,24 để int(226.24*30) = 6787 (không lỗi làm tròn)
FROM, TO = 0.0, 226.24
NFRAMES_NEW = 6787                    # part_00 gốc có đúng 6787 khung

env = dict(os.environ)
env.update({
    "AE_EP": "43",
    "AE_LANG": "ja",
    "AE_VID": ".work/video3_JA_t43_intro",   # tương đối so với ROOT => part nằm trong .work
    "AE_PIPE_BUF": "1048576",
    "AE_ENC_THREADS": "2",
    "PYTHONIOENCODING": "utf-8",
})

NEW.mkdir(parents=True, exist_ok=True)
t0 = time.time()
print("=== 1) render part dau (khung 0-6786) voi intro moi ===", flush=True)
r = subprocess.run([sys.executable, str(WORK / "_build_video3_split.py"),
                    "--from", str(FROM), "--to", str(TO), "--workers", "10",
                    "--out", str(NEW / "picture_intro.mp4")],
                   env=env, cwd=str(ROOT))
print(f"=== render rc={r.returncode} · {time.time()-t0:.0f}s ===", flush=True)
if r.returncode != 0:
    raise SystemExit("render fail")

new_parts = sorted(NEW.glob("part_*.mp4"))
old_parts = sorted(OLD.glob("part_*.mp4"))
if len(new_parts) != 10 or len(old_parts) != 10:
    raise SystemExit(f"so part khong dung: new={len(new_parts)} old={len(old_parts)}")

lst = NEW / "parts_full.txt"
lines = [f"file '{p.relative_to(NEW).as_posix()}'" for p in new_parts]
lines += [f"file '{(OLD / p.name).relative_to(NEW).as_posix()}'" for p in old_parts[1:]]
lst.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"concat: {len(new_parts)} part moi + {len(old_parts)-1} part cu", flush=True)

out = NEW / "picture_new.mp4"
t1 = time.time()
subprocess.run([str(FF), "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", str(lst), "-c", "copy", str(out)], check=True)
print(f"=== concat rc ok · {time.time()-t1:.0f}s -> {out} ===", flush=True)

p = subprocess.run([str(FP), "-v", "error", "-select_streams", "v:0",
                    "-count_frames", "-show_entries", "stream=nb_read_frames,avg_frame_rate",
                    "-of", "csv=p=0", str(out)], capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print("frames:", p.stdout.strip(), "· expect 67866")
print("DONE", flush=True)
