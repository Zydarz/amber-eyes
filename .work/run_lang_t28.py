#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuỗi sản xuất audio Tập 28 cho MỘT ngôn ngữ: sinh → QC (M3b/CER/MOS, có vòng sinh lại) → trộn master.

    python3 .work/run_lang_t28.py --lang en [--wait-existing]
    python3 .work/run_lang_t28.py --lang ja

--wait-existing : chờ tiến trình sinh đang chạy (AE_LANG khớp) kết thúc rồi mới làm QC —
                  dùng khi lệnh sinh đã được chạy ngoài (supervisor) và đang chạy nền.

Mọi bước đều ghi log riêng: .work/prod_t28<lang>.log · .work/qc_t28<lang>.log · .work/master_t28<lang>.log
"""
import argparse
import os
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
sys.path.insert(0, str(HERE))


def sh(cmd, log_path, env=None, timeout=None):
    env = env or dict(os.environ)
    with log_path.open("a", encoding="utf-8") as lf:
        lf.write(f"\n\n===== {time.strftime('%d/%m/%Y %H:%M:%S')} · {' '.join(str(c) for c in cmd)} =====\n")
        lf.flush()
        r = subprocess.run([str(c) for c in cmd], cwd=str(ROOT), env=env, stdout=lf,
                           stderr=subprocess.STDOUT, text=True, timeout=timeout)
    return r.returncode


def wait_existing(lang):
    r = subprocess.run(["pgrep", "-f", "generate_higgs_prod_t28.py"], capture_output=True, text=True)
    for pid in r.stdout.split():
        env = subprocess.run(["ps", "-E", "-o", "command=", "-p", pid], capture_output=True, text=True).stdout
        if f"AE_LANG={lang}" in env:
            print(f"Đang chờ tiến trình sinh PID {pid} kết thúc…", flush=True)
            while subprocess.run(["ps", "-p", pid], capture_output=True).returncode == 0:
                time.sleep(20)
            print("Tiến trình sinh đã xong.", flush=True)
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--ep", default="28")
    ap.add_argument("--wait-existing", action="store_true")
    ap.add_argument("--max-regen", type=int, default=3, help="số vòng sinh lại tối đa cho câu REGEN")
    ap.add_argument("--skip-gen", action="store_true")
    args = ap.parse_args()

    env = dict(os.environ, AE_EP=args.ep, AE_LANG=args.lang, AE_AUDIO_DIR="audio_s_higgs")
    gen_log = HERE / f"prod_t28{args.lang}.log"
    qc_log = HERE / f"qc_t28{args.lang}.log"
    ms_log = HERE / f"master_t28{args.lang}.log"

    print(f"=== CHUỖI TẬP {args.ep} · {args.lang.upper()} ===", flush=True)

    if not args.skip_gen:
        if args.wait_existing:
            wait_existing(args.lang)
        else:
            rc = sh([VENV_PY, HERE / "generate_higgs_prod_t28.py"], gen_log, env)
            if rc != 0:
                print(f"!! Sinh audio thất bại (mã {rc}) — dừng.")
                sys.exit(rc)

    # QC + vòng sinh lại câu REGEN (M3b)
    regen_file = HERE / f"audio_s_higgs_{args.lang.upper()}_t{args.ep}" if args.lang != "vi" else HERE / f"audio_s_higgs_t{args.ep}"
    regen_file = regen_file / "regen_ids.txt"
    for rnd in range(1, args.max_regen + 1):
        rc = sh([VENV_PY, HERE / "qc_t28.py"], qc_log, env)
        ids = [l.strip() for l in regen_file.read_text(encoding="utf-8").splitlines() if l.strip()] if regen_file.exists() else []
        if not ids:
            print(f"QC vòng {rnd}: không còn REGEN/TRIM → ĐẠT (mã {rc}).", flush=True)
            break
        print(f"QC vòng {rnd}: còn {len(ids)} câu REGEN → sinh lại variant {rnd}.", flush=True)
        sh([VENV_PY, HERE / "generate_higgs_prod_t28.py", "--regen", str(regen_file),
            "--variant", str(rnd)], gen_log, env)
    else:
        print("!! Vẫn còn câu REGEN sau các vòng sinh lại — cần xem log QC.", flush=True)

    # Trộn master + các cổng
    rc = sh([VENV_PY, HERE / "build_master_t28.py"], ms_log, env)
    print(f"Trộn master: mã {rc}.", flush=True)
    sys.exit(rc)


if __name__ == "__main__":
    main()
