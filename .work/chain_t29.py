#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chờ chuỗi VI của Tập 29 xong rồi chạy tiếp chuỗi EN + JA.

    nohup python3 .work/chain_t29.py > .work/chain_t29.log 2>&1 &

Mục đích: không để máy đứng yên giữa các ngôn ngữ (giám sát L11/M6 vẫn do
supervisor_t29.py + run_all_t29.py đảm nhiệm trong từng chuỗi).
"""
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"


def vi_running():
    r = subprocess.run(["pgrep", "-f", "run_all_t29.py --langs vi"], capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    print("=== CHỜ chuỗi VI Tập 29 kết thúc ===", flush=True)
    waited = 0
    while vi_running():
        time.sleep(30)
        waited += 30
        if waited % 600 == 0:
            n = len(list((HERE / "audio_s_higgs_t29").glob("*.wav")))
            print(f"[{time.strftime('%H:%M:%S')}] vẫn chạy VI · {n} câu đã sinh · đã chờ {waited//60} phút",
                  flush=True)
    print(f"[{time.strftime('%H:%M:%S')}] Chuỗi VI đã kết thúc (chờ {waited//60} phút).", flush=True)

    print(f"[{time.strftime('%H:%M:%S')}] → chạy chuỗi EN + JA", flush=True)
    r = subprocess.run([VENV_PY, str(HERE / "run_all_t29.py"), "--langs", "en", "ja"], cwd=str(ROOT))
    print(f"[{time.strftime('%H:%M:%S')}] Chuỗi EN + JA kết thúc, mã {r.returncode}.", flush=True)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
