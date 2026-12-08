#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghép 6 clip của một ngôn ngữ thành 1 file nghe duyệt liền mạch (có 0,8 s nghỉ giữa clip).

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_make_review.py
"""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "02_SAN_XUAT/TIKTOK"
ORDER = ["TK1", "TK2", "TK3", "TK4", "TK5", "TK6"]   # theo thứ tự clip, không theo thứ tự đăng
DIRS = {"VI": BASE / "Tap13", "EN": BASE / "Tap13_EN", "JA": BASE / "Tap13_JA"}

for lang, d in DIRS.items():
    out_dir = d / "thu_giong"
    out_dir.mkdir(exist_ok=True)
    parts, filters = [], []
    for i, cid in enumerate(ORDER):
        p = d / f"master_audio_{cid}.mp3"
        parts.append(f"-i \"{p}\"")
        filters.append(f"[{i}:a]aresample=48000,apad=pad_dur=0.8[a{i}]")
    fc = ";".join(filters) + ";" + "".join(f"[a{i}]" for i in range(len(ORDER))) + \
         f"concat=n={len(ORDER)}:v=0:a=1[out]"
    out = out_dir / f"Tap13_TK_all_{lang}.mp3"
    cmd = f'ffmpeg -y {" ".join(parts)} -filter_complex "{fc}" -map "[out]" -c:a libmp3lame -b:a 192k "{out}"'
    subprocess.run(cmd, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                        "-of", "json", str(out)], capture_output=True, text=True)
    j = json.loads(r.stdout)["format"]
    print(f"{lang}: {out}  {float(j['duration']):.2f}s  {int(j['size'])/1048576:.1f} MB")
