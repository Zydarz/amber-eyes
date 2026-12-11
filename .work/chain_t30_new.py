#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 30 — chuỗi EN → JA sau khi VI xong (mỗi ngôn ngữ 1 tiến trình, tuần tự — M7).

    nohup /Users/duonganhhai/ai/.venv/bin/python .work/chain_t30_new.py >> .work/logs/chain_t30.log 2>&1 &

Cách chạy lại = chạy tiếp: run_audio_qc.py giữ state theo từng ngôn ngữ
(.work/run_audio_qc_<TAG>.state.json) ⇒ lệnh bị cắt thì chạy lại là tiếp tục,
không sinh lại từ đầu.

Chuỗi này dùng bảng gán vai RIÊNG của Tập 30 theo trạng thái hiện tại
(g9_role_map{,_EN,_JA}_t30.json). Nếu người dùng đổi giọng N1 (EN) / N2 (JA)
sau đó ⇒ sinh lại đúng các câu của vai đó bằng giọng mới, đo lại G9 và trộn lại
master (xem .work/prepare_t30_voices.py).
"""
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
LOG = HERE / "logs"


def running(tag):
    r = subprocess.run(["pgrep", "-f", f"run_audio_qc.py --ep 30 --lang {tag}"],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    LOG.mkdir(exist_ok=True)
    for lang in ("en", "ja"):
        # chờ ngôn ngữ trước kết thúc (và chờ không còn tiến trình Higgs nào — M7)
        waited = 0
        while running(lang) or running("vi"):
            time.sleep(30)
            waited += 30
            if waited % 1800 == 0:
                print(f"[{time.strftime('%H:%M:%S')}] đang chờ ({waited//60} phút)…", flush=True)
        print(f"[{time.strftime('%H:%M:%S')}] bắt đầu {lang.upper()}", flush=True)
        env = {"AE_EP": "30", "AE_LANG": lang, "PATH": "/opt/homebrew/bin:/usr/bin:/bin"}
        r = subprocess.run([VENV_PY, str(HERE / "run_audio_qc.py"), "--ep", "30",
                            "--lang", lang, "--rounds", "3", "--notify"],
                           cwd=str(ROOT), env={**dict(__import__("os").environ), **env})
        print(f"[{time.strftime('%H:%M:%S')}] {lang.upper()} xong, mã {r.returncode}", flush=True)
    print(f"[{time.strftime('%H:%M:%S')}] chuỗi EN+JA kết thúc", flush=True)
    sys.exit(0)


if __name__ == "__main__":
    main()
