# -*- coding: utf-8 -*-
"""Giai đoạn JA của Tập 43: dựng hình (10 worker) → ghép MP4 + thumbnail.

Chạy nền, ghi log ra file (stderr của ffmpeg có thể in dòng cảnh báo — KHÔNG dùng
pipeline `2>&1 | Tee-Object` với $ErrorActionPreference='Stop' vì PowerShell sẽ
dừng cả pipeline khi gặp stderr).

    py -3 .work/_t43_stage_ja.py
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
PY = sys.executable

env = dict(os.environ)
env.update({
    "AE_EP": "43",
    "AE_LANG": "ja",
    "AE_VID": ".work/video3_JA_t43",     # tương đối so với ROOT ⇒ part nằm trong .work
    "AE_PIPE_BUF": "1048576",
    "AE_ENC_THREADS": "2",
    "PYTHONIOENCODING": "utf-8",
})

t0 = time.time()
print("=== RENDER ja -> .work/video3_JA_t43/picture.mp4 ===", flush=True)
r = subprocess.run([PY, str(WORK / "_build_video3_split.py"), "--workers", "10",
                    "--out", str(WORK / "video3_JA_t43" / "picture.mp4")],
                   env=env, cwd=str(ROOT))
print(f"=== render ja rc={r.returncode} · {time.time()-t0:.0f}s ===", flush=True)

pic = WORK / "video3_JA_t43" / "picture.mp4"
if not pic.exists():
    print("!!! thieu picture.mp4 JA — dung mux", flush=True)
    sys.exit(1)

print("=== MUX + THUMBNAIL ja ===", flush=True)
r2 = subprocess.run([PY, str(WORK / "_t43_package_one.py"), "ja"], env=env, cwd=str(ROOT))
print(f"=== mux ja rc={r2.returncode} · {time.time()-t0:.0f}s ===", flush=True)
print("CHUỖI JA XONG", flush=True)
