# -*- coding: utf-8 -*-
"""Chuỗi dựng Tập 43 (VI → EN → JA) rồi đóng gói (mux + thumbnail) cho cả 3 ngôn ngữ.

Chạy nền (task bash) vì mỗi tập ~35–60 phút. Dùng _build_video3_split.py (bản sao của
build_video3.py) để có thêm patch pipe-buffer của Windows (A11 #100) — KHÔNG đổi nội dung ảnh.

    py -3 .work/_t43_render_chain.py
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
PY = sys.executable


def env(lang, vid=None):
    e = dict(os.environ)
    e["AE_EP"] = "43"
    e["AE_LANG"] = lang
    e["AE_PIPE_BUF"] = "1048576"
    e["AE_ENC_THREADS"] = "2"
    e["PYTHONIOENCODING"] = "utf-8"
    if vid:
        e["AE_VID"] = vid
    else:
        e.pop("AE_VID", None)
    return e


def wait_vi():
    p = WORK / "video3_t43" / "picture.mp4"
    while not p.exists():
        time.sleep(20)
    time.sleep(15)                       # đợi ffmpeg flush + concat xong
    return p


def render(lang, vid):
    # 10 worker: CPU máy còn dư (6 worker chi dung ~35%), RAM trong khi render
    # EN/JA chay lien tuc nhau (khong song song) con ~3.7 GB -> 10 worker ~2.8 GB.
    cmd = [PY, str(WORK / "_build_video3_split.py"), "--workers", "10",
           "--out", str(WORK / vid / "picture.mp4")]
    print(f"=== RENDER {lang} -> {vid} ===", flush=True)
    t0 = time.time()
    r = subprocess.run(cmd, env=env(lang, vid), cwd=str(ROOT))
    print(f"=== {lang} xong rc={r.returncode} · {time.time()-t0:.0f}s ===", flush=True)
    return r.returncode


def mux(lang):
    print(f"=== MUX + THUMBNAIL {lang} ===", flush=True)
    r = subprocess.run([PY, str(WORK / "_t43_package_one.py"), lang],
                       env=env(lang), cwd=str(ROOT))
    return r.returncode


if __name__ == "__main__":
    wait_vi()
    print("VI picture.mp4 có mặt — bắt đầu EN", flush=True)
    render("en", "video3_EN_t43")
    mux("en")
    render("ja", "video3_JA_t43")
    mux("ja")
    mux("vi")
    print("CHUỖI XONG", flush=True)
