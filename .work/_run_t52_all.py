#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Driver tuần tự audio Tập 52: VI -> EN -> JA qua run_audio_qc.py (mỗi phase 1 tiến trình riêng, M2).
Chạy tiếp được: run_audio_qc tự bỏ qua bước đã xong. Exit 1 của 1 ngôn ngữ (còn lỗi cứng) KHÔNG dừng các ngôn ngữ sau."""
import subprocess, sys, time, pathlib, os, shutil
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
PY = "/Users/duonganhhai/ai/.venv/bin/python3"
codes = {}
for lang in ("vi", "en", "ja"):
    tag = {"vi": "t52", "en": "EN_t52", "ja": "JA_t52"}[lang]
    logp = HERE / "logs" / f"run_t52_{lang}_{time.strftime('%Y%m%d_%H%M%S')}.log"
    print(f"[{time.strftime('%H:%M:%S')}] === BẮT ĐẦU {lang} -> {logp.name}", flush=True)
    with open(logp, "ab") as lf:
        r = subprocess.run([PY, str(HERE / "run_audio_qc.py"), "--ep", "52", "--lang", lang, "--notify"],
                           cwd=str(ROOT), stdout=lf, stderr=lf,
                           env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
    codes[lang] = r.returncode
    free = shutil.disk_usage(ROOT).free / 2**30
    print(f"[{time.strftime('%H:%M:%S')}] === XONG {lang} exit={r.returncode} | đĩa trống {free:.1f} GiB", flush=True)
print("KET_QUA", codes, flush=True)
