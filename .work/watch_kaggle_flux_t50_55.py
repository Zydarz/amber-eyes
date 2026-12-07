#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theo dõi kernel Kaggle FLUX: tối đa 2 kernel chạy cùng lúc, tự push tập kế tiếp.
Mọi lệnh kaggle có TIMEOUT (bài học 02/12: treo 3,5 giờ). Tải output chạy NỀN (Popen, không chặn vòng lặp, không timeout cứng
vì zip 550-760 MB tải ~150 kB/s ~ 1 giờ); xong khi tiến trình tải kết thúc + zip testzip() OK => giải nén vào .work/_kaggle_out/tXX/png.
Dùng: py -3 .work/watch_kaggle_flux_t50_55.py 59 60 61   (CHƯA đụng assets/bg)"""
import subprocess, sys, time, zipfile, os
from pathlib import Path
W = Path(__file__).parent
USER = "chiduong2026"
QUEUE = [int(a) for a in sys.argv[1:] if a.isdigit()] or [50, 51, 52, 53, 54, 55]
running, dl, done, failed = [], {}, [], []
env = dict(os.environ, PYTHONIOENCODING="utf-8")


def kg(*a, timeout=120):
    try:
        return subprocess.run([sys.executable, "-m", "kaggle", *a], capture_output=True, text=True, env=env,
                              cwd=W.parent, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def status(t):
    s = kg("kernels", "status", f"{USER}/amber-eyes-flux2-t{t}-r1")
    for k in ("COMPLETE", "ERROR", "CANCEL", "RUNNING", "QUEUED"):
        if k in s: return k
    return "?"


def log(m): print(time.strftime("[%H:%M:%S] ") + m, flush=True)


def push(t):
    log(f"push T{t}: {kg('kernels', 'push', '-p', str(W / '_kaggle_push' / f't{t}')).strip()[:90]}")
    running.append(t)


nxt = [t for t in QUEUE]
if '--running' in sys.argv: running.extend(nxt); nxt.clear()  # kernel đã push sẵn
while len(running) < 2 and nxt: push(nxt.pop(0))
while running or dl or nxt:
    for t in list(running):
        s = status(t)
        if s in ("COMPLETE", "ERROR", "CANCEL"):
            running.remove(t)
            if s == "COMPLETE":
                out = W / "_kaggle_out" / f"t{t}"; out.mkdir(parents=True, exist_ok=True)
                dl[t] = subprocess.Popen([sys.executable, "-m", "kaggle", "kernels", "output", f"{USER}/amber-eyes-flux2-t{t}-r1",
                                          "-p", str(out), "-o"], env=env, cwd=W.parent,
                                         stdout=open(W / f"_dl_t{t}.log", "w"), stderr=subprocess.STDOUT)
                log(f"T{t}: COMPLETE · bắt đầu tải nền")
            else:
                failed.append(t); log(f"T{t}: {s} (KHÔNG tải)")
            if nxt: push(nxt.pop(0))
        else:
            log(f"T{t}: {s}")
    for t, p in list(dl.items()):
        out = W / "_kaggle_out" / f"t{t}"
        part = sum(f.stat().st_size for f in out.glob("*.zip*")) // 2**20
        if p.poll() is None:
            log(f"T{t}: đang tải {part} MB"); continue
        ok = False
        for z in out.glob("*.zip"):
            try:
                zf = zipfile.ZipFile(z)
                if zf.testzip() is None: zf.extractall(out / "png"); ok = True
            except Exception as e:
                log(f"T{t}: zip lỗi {e}")
        n = len(list((out / "png").glob("*.png"))) if (out / "png").exists() else 0
        log(f"T{t}: tải xong · giải nén {n} ảnh · {'OK' if ok else 'LỖI — tải lại'}")
        del dl[t]; (done if ok else failed).append(t)
    if running or dl or nxt: time.sleep(300)
log(f"XONG · done={done} failed={failed}")
