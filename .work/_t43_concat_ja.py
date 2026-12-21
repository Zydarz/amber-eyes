# -*- coding: utf-8 -*-
"""Nối 10 part mới (0–6786) + 9 part cũ (6787–67865) thành picture.mp4 cho video JA Tập 43."""
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FF = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"
FP = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffprobe.exe"

OLD = WORK / "video3_JA_t43"
NEW = WORK / "video3_JA_t43_intro"

new_parts = sorted(NEW.glob("part_*.mp4"))
old_parts = sorted(OLD.glob("part_*.mp4"))
assert len(new_parts) == 10 and len(old_parts) == 10, (len(new_parts), len(old_parts))

lst = NEW / "parts_full.txt"
lines = [f"file '{p.as_posix()}'" for p in new_parts]
lines += [f"file '{p.as_posix()}'" for p in old_parts[1:]]
lst.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"concat: {len(new_parts)} part moi + {len(old_parts)-1} part cu", flush=True)

out = NEW / "picture_new.mp4"
t1 = time.time()
subprocess.run([str(FF), "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", str(lst), "-c", "copy", str(out)], check=True)
print(f"=== concat ok · {time.time()-t1:.0f}s -> {out} ===", flush=True)

p = subprocess.run([str(FP), "-v", "error", "-select_streams", "v:0", "-count_frames",
                    "-show_entries", "stream=nb_read_frames", "-show_entries", "format=duration",
                    "-of", "csv=p=0", str(out)], capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print("ket qua:", p.stdout.strip(), "· expect 67866 khung / 2262.200 s")
