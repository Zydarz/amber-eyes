#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo TIẾNG NGÂN NGA (ambient floor) ở đầu master — cổng kiểm "bg không mất lúc đầu tiên".

Vì sao cần: lượt sản xuất trước Tập 30 bị mất nền ở đầu file. Nền "ngân nga" là
ambient floor V4 của build_audio3.py: lặp đoạn 0,5–13,4 s của `bgm_ambient_deep.mp3`
ở −31 dB dưới giọng đọc, chạy XUYÊN SUỐT tập (kể cả lúc không lời). Master làm chuẩn
(Tập 43, đo 08/12/2026): 0–2 s = −43,2 dBFS · 2–10 s = −47,7 · 10–20 s = −46,4 ·
20–23 s = −41,9 dBFS (trước câu đầu lúc 23,0 s).

Cách dùng:
  /Users/duonganhhai/ai/.venv/bin/python .work/_qc_bg_head_t30.py \
      --master 02_SAN_XUAT/Ho_So_Toi_Pham/Tap30/xuat_ban/Tap30_master.mp3 \
      --ref    02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.mp3

Exit 0 nếu đầu master có nền (nằm trong dải −52…−38 dBFS, tức KHÔNG phải im lặng
và không lấn át lời đọc), 1 nếu mất nền.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess

import numpy as np

FFMPEG = "/opt/homebrew/bin/ffmpeg"
SR = 44100
WINDOWS = [(0.0, 2.0), (2.0, 10.0), (10.0, 20.0), (20.0, 23.0),
           (23.0, 40.0), (300.0, 320.0), (900.0, 920.0)]
# Dải "có nền, không lấn át" ở phần đầu (trước lời đọc) — tham chiếu Tap43
BAND_LO, BAND_HI = -52.0, -38.0


def decode(path, start=None, dur=None):
    cmd = [FFMPEG, "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start}"]
    cmd += ["-i", str(path)]
    if dur is not None:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 or not r.stdout:
        return np.zeros(0, np.float32)
    return np.frombuffer(r.stdout, np.float32)


def rms_db(x):
    if len(x) == 0:
        return None
    return float(20.0 * np.log10(max(np.sqrt(np.mean(x ** 2)), 1e-12)))


def measure(path):
    out = {}
    for a, b in WINDOWS:
        x = decode(path, a, b - a)
        out[f"{a:.0f}-{b:.0f}s"] = round(rms_db(x), 1) if len(x) else None
    # sàn nền: RMS của 1 s giữa các khoảng trống (đo ở 0,5–1,5 s và 15–16 s)
    out["_sanh_dau"] = round(rms_db(decode(path, 0.5, 1.0)), 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--master", required=True)
    ap.add_argument("--ref")
    ap.add_argument("--json-out")
    a = ap.parse_args()

    m = pathlib.Path(a.master)
    if not m.exists():
        raise SystemExit(f"Thiếu master: {m}")
    res = {"master": str(m), "windows": measure(m)}
    print(f"=== {m.name} ===")
    for k, v in res["windows"].items():
        print(f"  {k:>12s}: {v} dBFS")

    head = [res["windows"][k] for k in ("0-2s", "2-10s", "10-20s", "20-23s")]
    head = [v for v in head if v is not None]
    ok = bool(head) and all(BAND_LO <= v <= BAND_HI for v in head)
    res["dau_co_nen"] = ok
    res["dai"] = [BAND_LO, BAND_HI]

    if a.ref:
        rp = pathlib.Path(a.ref)
        if rp.exists():
            res["ref"] = {"file": str(rp), "windows": measure(rp)}
            print(f"=== THAM CHIẾU {rp.name} ===")
            for k, v in res["ref"]["windows"].items():
                print(f"  {k:>12s}: {v} dBFS")

    print(f"\nKẾT LUẬN đầu master: {'ĐẠT — có nền ngân nga' if ok else 'TRƯỢT — MẤT NỀN đầu file'} "
          f"(dải {BAND_LO}…{BAND_HI} dBFS)")
    if a.json_out:
        pathlib.Path(a.json_out).write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                             encoding="utf-8")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
