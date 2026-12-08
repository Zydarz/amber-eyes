#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng picture.mp4 Tập 35 cho VI / EN / JA — chia lô để tránh vượt giới hạn 3600 s
của một lệnh nền (mô hình .work/_render_t24.py).

  py -3 .work/_render_t35.py                # cả 3 ngôn ngữ, 4 lô/lô
  py -3 .work/_render_t35.py --lang vi      # chỉ 1 ngôn ngữ

BỎ QUA lô đã có (segN_of4.mp4 tồn tại) và bỏ qua concat nếu picture.mp4 đã có ⇒
chạy lại được an toàn sau khi lệnh nền bị chặn bởi giới hạn thời gian.

Môi trường: AE_WORKERS (mặc định 4 — máy chỉ còn ~1,7 GB RAM trống, 8 worker làm tràn).
Ghi log .work/_render_t35.log.
"""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
LOG = WORK / "_render_t35.log"
WORKERS = int(os.environ.get("AE_WORKERS", "4"))
OF = 4
LANGS = ["vi", "en", "ja"]


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(lang, args):
    env = dict(os.environ)
    env["AE_EP"] = "35"
    env["AE_LANG"] = lang
    env["AE_WORKERS"] = str(WORKERS)
    cmd = [sys.executable, str(WORK / "_render_t24.py")] + args
    log(f"{lang} {' '.join(args)} rc=")
    r = subprocess.run(cmd, env=env)
    log(f"{lang} {' '.join(args)} -> rc={r.returncode}")
    if r.returncode != 0:
        raise SystemExit(f"render fail: {lang} {args} rc={r.returncode}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default=None)
    a = ap.parse_args()
    langs = [a.lang] if a.lang else LANGS
    for lang in langs:
        vd = WORK / ("video3_t35" if lang == "vi" else f"video3_{lang.upper()}_t35")
        for p in range(1, OF + 1):
            seg = vd / f"seg{p}_of{OF}.mp4"
            if seg.exists() and seg.stat().st_size > 1_000_000:
                log(f"{lang} part {p}/{OF} — ĐÃ CÓ {seg.name} ({seg.stat().st_size / 1e6:.0f} MB) · bỏ qua")
                continue
            run(lang, ["--part", str(p), "--of", str(OF)])
        pic = vd / "picture.mp4"
        if pic.exists() and pic.stat().st_size > 1_000_000:
            log(f"{lang} concat — ĐÃ CÓ picture.mp4 ({pic.stat().st_size / 1e6:.0f} MB) · bỏ qua")
        else:
            run(lang, ["--concat", "--of", str(OF)])
    log("VIDONE")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
