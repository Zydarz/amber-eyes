#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuỗi sản xuất Tập 28: chờ EN xong → QC + trộn master EN → sinh + QC + trộn master JA.

    nohup python3 .work/run_all_t28.py > .work/run_all_t28.log 2>&1 &

KHÔNG chạy bản VI trong chuỗi này: vai N2 bản tiếng Việt cần người dùng chốt giọng mẫu (L4).
"""
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"


def wait_gen(lang, timeout=4 * 3600):
    t0 = time.time()
    while time.time() - t0 < timeout:
        r = subprocess.run(["pgrep", "-f", "generate_higgs_prod_t28.py"], capture_output=True, text=True)
        alive = False
        for pid in r.stdout.split():
            env = subprocess.run(["ps", "-E", "-o", "command=", "-p", pid], capture_output=True, text=True).stdout
            if f"AE_LANG={lang}" in env:
                alive = True
        if not alive:
            return True
        time.sleep(30)
    return False


def main():
    print("=== CHUỖI TẬP 28 (EN → JA) ===", flush=True)
    print("Chờ lượt sinh EN kết thúc…", flush=True)
    wait_gen("en")
    print(f"[{time.strftime('%H:%M:%S')}] Lượt sinh EN đã xong.", flush=True)

    print(f"[{time.strftime('%H:%M:%S')}] → QC + trộn master EN", flush=True)
    r = subprocess.run([VENV_PY, str(HERE / "run_lang_t28.py"), "--lang", "en", "--skip-gen"], cwd=str(ROOT))
    print(f"[{time.strftime('%H:%M:%S')}] master EN: mã {r.returncode}", flush=True)

    print(f"[{time.strftime('%H:%M:%S')}] → sinh + QC + trộn master JA", flush=True)
    r = subprocess.run([VENV_PY, str(HERE / "run_lang_t28.py"), "--lang", "ja"], cwd=str(ROOT))
    print(f"[{time.strftime('%H:%M:%S')}] master JA: mã {r.returncode}", flush=True)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
