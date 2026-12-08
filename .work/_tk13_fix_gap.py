#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rút ngắn khoảng câm GIỮA CÂU quá dài (giữ nguyên lời) — dùng cho câu TikTok bị M3b kết luận
REGEN chỉ vì "câm giữa" trong khi độ dài/độ có lời đều ổn và sinh lại nhiều biến thể vẫn vậy.

Cách làm: tìm các đoạn câm giữa (ngưỡng max(-45 dBFS, mức nói trung vị − 30 dB), cửa sổ 20 ms),
nếu đoạn dài > `--max-gap` thì cắt phần GIỮA (giữ 0,22 s mỗi đầu) + crossfade 25 ms chống "tách".
Không đổi chữ (G6). Bản gốc sao lưu `_truoc_trim_gap/`.

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_fix_gap.py --lang vi TK5.01#4 [--max-gap 0.5] [--dry]
"""
import argparse
import pathlib
import shutil
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
DIRS = {"vi": HERE / "audio_s_tk_t13_vi", "en": HERE / "audio_s_tk_t13_en", "ja": HERE / "audio_s_tk_t13_ja"}


def read_wav(p):
    with wave.open(str(p), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def write_wav(p, x, sr):
    with wave.open(str(p), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=list(DIRS))
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--max-gap", type=float, default=0.50)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()

    d = DIRS[a.lang]
    bak = d / "_truoc_trim_gap"
    bak.mkdir(exist_ok=True)

    for sid in a.ids:
        ma, k = sid.split("#")
        p = d / f"{ma}_{int(k):02d}.wav"
        x, sr = read_wav(p)
        hop = int(0.02 * sr)
        n = len(x) // hop
        rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
        db = 20 * np.log10(rms + 1e-12)
        speech = db[db > -60]
        thr = max(-45.0, (float(np.median(speech)) - 30.0) if len(speech) else -45.0)
        mask = db < thr
        runs = []
        i = 0
        while i < n:
            if mask[i]:
                j = i
                while j < n and mask[j]:
                    j += 1
                if i > 2 and j < n - 2 and (j - i) * 0.02 > a.max_gap:   # chỉ câm GIỮA
                    runs.append((i * hop, j * hop))
                i = j
            else:
                i += 1
        if not runs:
            print(f"  {sid}: không có khoảng câm giữa > {a.max_gap}s → bỏ qua")
            continue

        keep_head = int(0.22 * sr)
        fade = int(0.025 * sr)
        cuts = []
        for s, e in runs:
            gap = np.arange(s, e)
            if len(gap) <= keep_head * 2 + fade:
                continue
            c0 = int(s + keep_head)                     # cắt từ đây
            c1 = int(e - keep_head)                     # tới đây
            cuts.append((c0, c1))
        if not cuts:
            print(f"  {sid}: khoảng câm quá ngắn để cắt (đã giữ 0,22 s mỗi đầu)")
            continue

        y = x.copy()
        for c0, c1 in sorted(cuts, reverse=True):
            seg_a = y[:c0 - fade].copy()
            tail = y[c0 - fade:c0]
            head = y[c1:c1 + fade]
            if len(head) < fade or len(tail) < fade:
                y = np.concatenate([y[:c0], y[c1:]])
                continue
            w = np.linspace(0, 1, fade, dtype=np.float32)
            blend = tail * (1 - w) + head * w
            y = np.concatenate([seg_a, blend, y[c1 + fade:]])

        if a.dry:
            print(f"  {sid}: [DRY] {len(cuts)} khoảng → {len(y)/sr:.2f}s (gốc {len(x)/sr:.2f}s)")
            continue

        shutil.copy2(p, bak / p.name)
        write_wav(p, y, sr)
        print(f"  {sid}: cắt {len(cuts)} khoảng câm giữa {[round(((c[1]-c[0])/sr),2) for c in cuts]}s · "
              f"{len(x)/sr:.2f}s → {len(y)/sr:.2f}s (bản gốc: {bak/p.name})")


if __name__ == "__main__":
    main()
