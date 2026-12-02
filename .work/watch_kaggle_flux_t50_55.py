#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theo dõi kernel Kaggle FLUX Tập 50-55: tối đa 2 kernel chạy cùng lúc, tự push tập kế tiếp khi 1 kernel xong,
tải output về .work/_kaggle_out/tXX (staging, CHƯA đụng assets/bg). Log mỗi 5 phút. Dùng: py -3 .work/watch_kaggle_flux_t50_55.py"""
import subprocess, sys, time, zipfile, os
from pathlib import Path
W = Path(__file__).parent
USER = "chiduong2026"
QUEUE = [int(a) for a in sys.argv[1:]] or [50, 51, 52, 53, 54, 55]
running = []
done, failed = [], []
env = dict(os.environ, PYTHONIOENCODING="utf-8")


def kg(*a):
    return subprocess.run([sys.executable, "-m", "kaggle", *a], capture_output=True, text=True, env=env, cwd=W.parent).stdout


def status(t):
    s = kg("kernels", "status", f"{USER}/amber-eyes-flux2-t{t}-r1")
    for k in ("COMPLETE", "ERROR", "CANCEL", "RUNNING", "QUEUED"):
        if k in s: return k
    return "?"


def log(m): print(time.strftime("[%H:%M:%S] ") + m, flush=True)


nxt = [t for t in QUEUE if t not in running]
while len(running) < 2 and nxt:          # khởi động tối đa 2 kernel cùng lúc
    t2 = nxt.pop(0)
    log(f"push T{t2}: {kg('kernels', 'push', '-p', str(W / '_kaggle_push' / f't{t2}')).strip()[:90]}")
    running.append(t2)
while running or nxt:
    for t in list(running):
        s = status(t)
        if s in ("COMPLETE", "ERROR", "CANCEL"):
            out = W / "_kaggle_out" / f"t{t}"; out.mkdir(parents=True, exist_ok=True)
            kg("kernels", "output", f"{USER}/amber-eyes-flux2-t{t}-r1", "-p", str(out))
            for z in out.glob("*.zip"):
                with zipfile.ZipFile(z) as zf: zf.extractall(out / "png")
            n = len(list((out / "png").glob("*.png"))) if (out / "png").exists() else 0
            log(f"T{t}: {s} · tải về {n} ảnh -> {out}")
            running.remove(t); (done if s == "COMPLETE" else failed).append(t)
            if nxt:
                t2 = nxt.pop(0)
                r = kg("kernels", "push", "-p", str(W / "_kaggle_push" / f"t{t2}"))
                log(f"push T{t2}: {r.strip()[:90]}"); running.append(t2)
        else:
            log(f"T{t}: {s}")
    if running or nxt: time.sleep(300)
log(f"XONG · done={done} failed={failed}")
