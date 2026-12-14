#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chờ các chuỗi dựng Tập 32 chạy xong (theo file master mp4 + log), rồi báo cáo."""
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve("D:/TEST/Gax/amber-eyes")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
LANGS = sys.argv[1:] or ["vi", "en", "ja"]
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
DEADLINE = time.time() + 4 * 3600

done = set()
while time.time() < DEADLINE:
    for l in LANGS:
        if l in done:
            continue
        suf = SUF[l]
        mp4 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban/Tap32{suf}_master.mp4"
        log = ROOT / f".work/_chain_{l}.log"
        tail = ""
        if log.exists():
            try:
                tail = log.read_text(encoding="utf-8", errors="replace")[-4000:]
            except Exception:
                tail = ""
        if mp4.exists() and "HOÀN TẤT" in tail:
            done.add(l)
            print(f"[{l}] XONG · {mp4.name} · {mp4.stat().st_size/1e6:.0f} MB", flush=True)
        elif "THẤT BẠI" in tail or "Traceback" in (ROOT / f".work/_chain_{l}.err").read_text(encoding="utf-8", errors="replace") if (ROOT / f".work/_chain_{l}.err").exists() else False:
            print(f"[{l}] LỖI — xem .work/_chain_{l}.log", flush=True)
            done.add(l)
    if len(done) == len(LANGS):
        break
    time.sleep(30)

for l in LANGS:
    if l not in done:
        print(f"[{l}] CHƯA XONG (hết thời gian chờ)", flush=True)
print("WATCHER KẾT THÚC", flush=True)
