#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Supervisor sản xuất Tập 30 — chạy script sinh Higgs và GIÁM SÁT định kỳ (M6 / L11).

    python3 .work/supervisor_t30.py --lang en

- Log đầy đủ: .work/prod_t30<lang>.log
- Cứ 2 phút in trạng thái (tiến độ câu, tốc độ gen, cảnh báo).
- Phát hiện KẸT: không có câu mới trong 15 phút ⇒ dừng tiến trình và báo (không để chạy thả nổi).
- Thoát với mã của tiến trình con.
"""
import argparse
import os
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"

STALL_SEC = 900        # 15 phút không sinh câu mới ⇒ coi là kẹt
POLL_SEC = 30          # kiểm tra tiến trình mỗi 30 s
REPORT_EVERY = 120     # in trạng thái mỗi 2 phút

LINE_GEN = re.compile(r"\[(\d+)/(\d+)\]")


def find_running(lang):
    """PID của tiến trình sinh đang chạy (chế độ --attach) — lọc theo AE_LANG trong môi trường."""
    r = subprocess.run(["pgrep", "-f", "generate_higgs_prod_t30.py"], capture_output=True, text=True)
    for pid in r.stdout.split():
        env = subprocess.run(["ps", "-E", "-o", "command=", "-p", pid],
                             capture_output=True, text=True).stdout
        if f"AE_LANG={lang}" in env:
            return int(pid)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--ep", default="30")
    ap.add_argument("--variant", default=None)
    ap.add_argument("--regen", default=None)
    ap.add_argument("--attach", action="store_true", help="chỉ giám sát tiến trình đang chạy, không khởi chạy")
    args = ap.parse_args()

    log = WORK / f"prod_t30{args.lang}.log"
    cmd = [VENV_PY, str(WORK / "generate_higgs_prod_t30.py")]
    if args.regen:
        cmd += ["--regen", args.regen]
    if args.variant:
        cmd += ["--variant", args.variant]
    env = dict(os.environ, AE_EP=args.ep, AE_LANG=args.lang)

    print(f"=== SUPERVISOR T30 {args.lang.upper()} ===")
    print(f"Lệnh : {' '.join(cmd)}")
    print(f"Log  : {log}\n", flush=True)

    proc = None
    if args.attach:
        pid = find_running(args.lang)
        if not pid:
            print("!! Không thấy tiến trình sinh đang chạy.")
            sys.exit(4)
        print(f"Gắn vào tiến trình PID {pid} (chỉ giám sát).", flush=True)
        proc = subprocess.Popen(["true"])   # giữ cấu trúc proc.poll() == None
        proc = None
        while True:
            time.sleep(POLL_SEC)
            alive = subprocess.run(["ps", "-p", str(pid)], capture_output=True).returncode == 0
            _report(log, pid, args.lang, t0=time.time())
            if not alive:
                break
        print("\n=== Tiến trình sinh đã kết thúc ===", flush=True)
        _tail(log)
        sys.exit(0)

    with log.open("a", encoding="utf-8") as lf:
        lf.write(f"\n\n===== CHẠY {time.strftime('%d/%m/%Y %H:%M:%S')} · {' '.join(cmd)} =====\n")
        lf.flush()
        proc = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, env=env,
                                cwd=str(ROOT), text=True)
        t0 = time.time()
        last_gen = time.time()
        last_n = 0
        n = 0
        while proc.poll() is None:
            time.sleep(POLL_SEC)
            n += 1
            done, cur = _read_progress(log)
            if done > last_n:
                last_n = done
                last_gen = time.time()
            if n * POLL_SEC % REPORT_EVERY == 0:
                _report(log, proc.pid, args.lang, t0, done=last_n)
            if time.time() - last_gen > STALL_SEC:
                print(f"!! KẸT {(time.time()-last_gen)/60:.0f} phút — dừng tiến trình để kiểm tra (M6/L11).", flush=True)
                proc.terminate()
                try:
                    proc.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    proc.kill()
                sys.exit(3)

    el = time.time() - t0
    print(f"=== KẾT THÚC sau {el/60:.1f} phút · mã thoát {proc.returncode} ===", flush=True)
    _tail(log)
    sys.exit(proc.returncode or 0)


def _read_progress(log):
    """(số câu đã sinh, dòng log cuối) — regex bắt [đã sinh/tổng]."""
    try:
        txt = log.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return 0, ""
    gen = [l for l in txt.splitlines() if LINE_GEN.search(l)]
    if not gen:
        return 0, ""
    m = LINE_GEN.search(gen[-1])
    return int(m.group(1)), gen[-1]


def _report(log, pid, lang, t0, done=None):
    d, cur = _read_progress(log)
    el = time.time() - t0
    mem = ""
    try:
        out = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
        mem = f" · RSS {int(out)/1048576:.1f} GB" if out else ""
    except Exception:
        pass
    print(f"[{time.strftime('%H:%M:%S')}] [{lang.upper()}] chạy · câu {d}/240 · "
          f"đã chạy {el/60:.0f} phút{mem}", flush=True)
    print("   | " + cur.strip()[:150], flush=True)


def _tail(log, n=25):
    try:
        print("\n".join(log.read_text(encoding="utf-8", errors="replace").splitlines()[-n:]))
    except OSError:
        pass


if __name__ == "__main__":
    main()
