# -*- coding: utf-8 -*-
"""Watcher: canh 5 nen Tap 10 con lai, hoan tat pipeline tu dong khi allowance MiniMax mo.

Vong lap:
  1. Neu tien trinh generator (PID) da chet -> khoi dong lai.
  2. Khi .work/tk_img_raw_t10 co du 28 file doc duoc -> chay:
        _tk_postprocess_t10.py -> assets/bg/tk10_*.png (1080x1920) + provenance.json
        _tk_montage_all_t10.py   -> 2 contact sheet
        _tk_deliver_qc_t10.py    -> 02_SAN_XUAT/TIKTOK/Tap10/QC_NEN_9x16/ + BANG_KIEM_TRA.md
  3. Do lai chi so may (kich thuoc / mean vung chu / vet ngang) roi ket thuc.

usage: py -3 .work/_tk_finish_t10.py [gen_pid] [poll_sec]
"""
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _tk_gen_bg_t10 import todo_list, have_count  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
PY = sys.executable

GEN_PID = int(sys.argv[1]) if len(sys.argv) > 1 else 0
POLL = int(sys.argv[2]) if len(sys.argv) > 2 else 120
DONE_MARK = os.path.join(HERE, "_t10_done.flag")


def gen_alive(pid):
    if not pid:
        return False
    try:
        out = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/NH"],
                             capture_output=True, text=True, errors="replace").stdout
    except Exception:  # noqa: BLE001
        return True
    return ("%d" % pid) in out


def restart_gen():
    log = open(os.path.join(HERE, "_gen_t10_detached2.log"), "a", encoding="utf-8", errors="replace")
    p = subprocess.Popen([PY, os.path.join(HERE, "_tk_gen_bg_t10.py"), "1", "300"],
                         cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
    print(">> da khoi dong lai generator, PID moi = %d" % p.pid, flush=True)
    return p.pid


def run(script):
    print("\n=== chay %s ===" % script, flush=True)
    r = subprocess.run([PY, os.path.join(HERE, script)], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout or "", flush=True)
    if r.returncode != 0:
        print("!! %s rc=%d\n%s" % (script, r.returncode, (r.stderr or "")[-1500:]), flush=True)
    return r.returncode


def verify():
    import numpy as np
    from PIL import Image
    sys.path.insert(0, HERE)
    from _tk_src_t10 import PAIRS
    bg = os.path.join(ROOT, "assets", "bg")
    ok, bad = [], []
    for n, _ in PAIRS:
        p = os.path.join(bg, n + ".png")
        if not os.path.exists(p):
            bad.append((n, "THIEU FILE"))
            continue
        with Image.open(p) as im:
            size = im.size
            g = np.asarray(im.convert("L"), dtype=np.float32)
        hook = float(g[270:730, 120:780].mean())
        sub = float(g[996:1254, 120:780].mean())
        streak = 0.0
        for y0, y1 in ((270, 730), (996, 1254)):
            reg = g[y0:y1, 120:780]
            if reg.size:
                streak = max(streak, float((reg > 120).mean(axis=1).max()))
        good = (size == (1080, 1920) and hook <= 58 and sub <= 72 and streak <= 0.70)
        (ok if good else bad).append((n, "%dx%d hook=%.1f sub=%.1f streak=%.2f" % (size[0], size[1], hook, sub, streak)))
    return ok, bad


def main():
    print("watcher bat dau - poll %ds - generator PID %d" % (POLL, GEN_PID), flush=True)
    pid = GEN_PID
    while True:
        if os.path.exists(DONE_MARK):
            print("da co co hoan tat, tho", flush=True)
            return
        if not gen_alive(pid):
            print("!! generator PID %d khong con -> khoi dong lai" % pid, flush=True)
            pid = restart_gen()
            time.sleep(60)
            continue

        todo = todo_list()
        print("[%s] co %d/28 · thieu %d: %s" % (
            time.strftime("%H:%M:%S"), have_count(), len(todo),
            ", ".join(n for n, _ in todo) if todo else "KHONG"), flush=True)

        if not todo:
            print("\n########## DU 28/28 ANH THO -> HAU KY ##########", flush=True)
            for s in ("_tk_postprocess_t10.py", "_tk_montage_all_t10.py", "_tk_deliver_qc_t10.py"):
                if run(s) != 0:
                    print("!! %s that bai, dung lai vong sau" % s, flush=True)
                    time.sleep(120)
                    break
            else:
                ok, bad = verify()
                print("\n=== KIEM TRA MAY ===")
                print("dat: %d/28" % len(ok))
                for n, d in bad:
                    print("  KHONG DAT: %s (%s)" % (n, d))
                open(DONE_MARK, "w", encoding="utf-8").write(
                    "%s ok=%d bad=%d\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), len(ok), len(bad)))
                print("DA HOAN TAT. Co hoan tat: %s" % DONE_MARK, flush=True)
                return
        time.sleep(POLL)


if __name__ == "__main__":
    main()
