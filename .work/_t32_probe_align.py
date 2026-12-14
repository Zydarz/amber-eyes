#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo khớp giữa audio master (mp3) và timeline_s_t32.json.

Cách đo: nền môi trường luôn có (âm lượng -31 dB so với giọng) nên dùng RMS
để tách giọng: giọng luôn cao hơn sàn rất nhiều. Lấy các điểm khởi động
(onset) của giọng rồi so với `start` của từng câu trong timeline.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
SR = 16000


def decode(path):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def envelope(x, hop=0.01):
    n = int(SR * hop)
    m = len(x) // n
    return np.sqrt((x[: m * n].reshape(m, n) ** 2).mean(axis=1)), hop


def onsets(env, hop):
    """Trả về các mốc bắt đầu có giọng (dùng ngưỡng theo log)."""
    db = 20 * np.log10(np.maximum(env, 1e-6))
    floor = np.percentile(db, 10)           # sàn môi trường
    peak = np.percentile(db, 99)            # đỉnh giọng
    thr = floor + 0.45 * (peak - floor)
    on, was = [], False
    for i, v in enumerate(db):
        if v > thr and not was:
            on.append(i * hop)
            was = True
        elif v <= thr - 2.0:
            was = False
    return on, floor, peak, thr


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "vi"
    suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
    ep = "32"
    mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{ep}{suf}/xuat_ban/Tap{ep}{suf}_master.mp3"
    tl = json.loads((ROOT / f".work/timeline_s{suf}_t{ep}.json").read_text(encoding="utf-8"))
    x = decode(mp3)
    print(f"[{lang}] mp3 {len(x)/SR:.2f}s · timeline total {tl['total']}s · items {len(tl['items'])}")
    env, hop = envelope(x)
    on, floor, peak, thr = onsets(env, hop)
    print(f"  sàn {floor:.1f} dB · đỉnh {peak:.1f} dB · ngưỡng {thr:.1f} dB · {len(on)} onset")
    starts = [i["start"] for i in tl["items"]]
    print(f"  timeline: lời đầu {starts[0]:.2f}s · lời cuối {tl['items'][-1]['end']:.2f}s")
    # so 1-1 các onset đầu với start của câu đầu
    print("  12 câu đầu — timeline start vs onset gần nhất:")
    for i in range(min(12, len(starts))):
        cand = [o for o in on if abs(o - starts[i]) < 1.2]
        best = min(cand, key=lambda o: abs(o - starts[i])) if cand else None
        d = f"{best - starts[i]:+.2f}" if best is not None else "  --"
        print(f"    {tl['items'][i]['id']:<8} start={starts[i]:8.2f}  onset={('%.2f' % best) if best else '  --':>8}  Δ={d}")
    # TRƯỢT: mỗi câu -> onset gần nhất; xem lệch phân bố theo thời gian
    on = np.array(on)
    deltas, miss = [], 0
    for k, st in enumerate(starts):
        j = np.searchsorted(on, st)
        cand = on[max(0, j - 40): j + 40]
        if len(cand) == 0:
            miss += 1
            continue
        b = cand[np.argmin(np.abs(cand - st))]
        if abs(b - st) > 1.2:
            miss += 1
            continue
        deltas.append((st, b - st))
    d = np.array([x[1] for x in deltas])
    t = np.array([x[0] for x in deltas])
    print(f"  khớp {len(d)}/{len(starts)} câu (không khớp {miss})")
    if len(d):
        print(f"    Δ trung bình {d.mean():+.3f}s · trung vị {np.median(d):+.3f}s · max|Δ| {np.abs(d).max():.2f}s")
        for lab, sel in (("1/3 đầu", t < t[-1] / 3), ("giữa", (t >= t[-1] / 3) & (t < 2 * t[-1] / 3)), ("1/3 cuối", t >= 2 * t[-1] / 3)):
            if sel.sum():
                print(f"    {lab:<9} n={int(sel.sum()):3d}  Δ trung bình {d[sel].mean():+.3f}s  max|Δ| {np.abs(d[sel]).max():.2f}s")
        # điểm trượt lớn nhất theo thời gian
        k = int(np.argmax(np.abs(d)))
        print(f"    lệch lớn nhất: câu {tl['items'][k]['id']} t={t[k]:.1f}s Δ={d[k]:+.2f}s")
    # đuôi: sau lời cuối còn bao nhiêu âm
    print(f"  lời cuối timeline {tl['items'][-1]['end']:.2f}s · mp3 dài {len(x)/SR:.2f}s · đuôi mp3 {(len(x)/SR - tl['items'][-1]['end']):.2f}s")


if __name__ == "__main__":
    main()
