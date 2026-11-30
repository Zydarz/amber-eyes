#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — hẹn giờ: đợi chuỗi VI xong ⇒ quét + đóng gói giọng mẫu N1 mới.

    nohup /Users/duonganhhai/ai/.venv/bin/python .work/after_vi_t30.py > .work/after_vi_t30.log 2>&1 &

Chờ khi KHÔNG còn tiến trình `run_all_t30.py --langs vi` (tức sinh + QC + master VI
đã xong) rồi chạy:
  1) .work/sweep_n1_t30.py  — quét seed VoxCPM2 cho prompt W_MALE_YOUNG (VI/EN/JA)
  2) .work/pack_n1_t30.py   — chuẩn hoá loudnorm, đo F0/CER, chép dataset EN/JA

Lý do chạy tuần tự: RAM 16 GB — không chạy VoxCPM2 song song với Higgs MLX.
"""
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"

SEEDS = "42,101,777,999,2024,8080,1234,1357,2468,5555"


def vi_running() -> bool:
    r = subprocess.run(["pgrep", "-f", "run_all_t30.py --langs vi"], capture_output=True, text=True)
    return bool(r.stdout.strip())


def main() -> int:
    print("=== CHỜ chuỗi VI Tập 30 kết thúc (sinh + QC + master) ===", flush=True)
    waited = 0
    while vi_running():
        time.sleep(30)
        waited += 30
        if waited % 600 == 0:
            n = len(list((HERE / "audio_s_higgs_t30").glob("*.wav")))
            print(f"[{time.strftime('%H:%M:%S')}] VI vẫn chạy · {n} câu · đã chờ {waited//60} phút",
                  flush=True)
    print(f"[{time.strftime('%H:%M:%S')}] Chuỗi VI xong (chờ {waited//60} phút).", flush=True)

    print(f"[{time.strftime('%H:%M:%S')}] → quét seed giọng N1 (VoxCPM2)…", flush=True)
    r1 = subprocess.run([VENV_PY, str(HERE / "sweep_n1_t30.py"), "--seeds", SEEDS], cwd=str(ROOT))
    print(f"[{time.strftime('%H:%M:%S')}] sweep xong (mã {r1.returncode}).", flush=True)
    if r1.returncode != 0:
        return r1.returncode

    print(f"[{time.strftime('%H:%M:%S')}] → đóng gói giọng N1…", flush=True)
    r2 = subprocess.run([VENV_PY, str(HERE / "pack_n1_t30.py")], cwd=str(ROOT))
    print(f"[{time.strftime('%H:%M:%S')}] đóng gói xong (mã {r2.returncode}).", flush=True)
    return r2.returncode


if __name__ == "__main__":
    sys.exit(main())
