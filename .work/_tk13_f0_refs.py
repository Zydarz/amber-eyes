#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo F0 trung vị có sửa lỗi quãng tám (sub-harmonic check) — dùng cho cổng G9 TikTok Tập 13.

Vì sao cần: bộ đo tự tương quan ngây thơ hay chọn nhầm HARMONIC BẬC 2 của giọng nam trầm
⇒ F0 đo được gấp đôi (vd D 82 Hz báo thành 161 Hz) ⇒ G9 báo sai. Cách sửa: sau khi chọn
lag tốt nhất, nếu tương quan tại 2×lag còn ≥ 0.85 × tương quan tại lag thì nhân đôi lag
(hạ F0 xuống quãng dưới). Lặp tối đa 2 lần.

    python3 .work/_tk13_f0_refs.py <file.wav> [file2.wav ...]
    python3 .work/_tk13_f0_refs.py --role vi .work/audio_s_tk_t13_vi
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

SR = 16000
FRAME = int(0.04 * SR)
HOP = int(0.01 * SR)
FMIN, FMAX = 60.0, 420.0


def load_mono(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR),
                        "-f", "s16le", "-"], capture_output=True)
    if not r.stdout:
        return None
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def f0_track(x):
    out = []
    if x is None or len(x) < FRAME * 3:
        return out
    x = x - x.mean()
    win = np.hanning(FRAME).astype(np.float32)
    lo = int(SR / FMAX)
    hi = int(SR / FMIN)
    for i in range(0, len(x) - FRAME, HOP):
        fr = x[i:i + FRAME] * win
        if np.sqrt(np.mean(fr ** 2)) < 0.012:
            continue
        ac = np.correlate(fr, fr, mode="full")[FRAME - 1:]
        if ac[0] <= 0 or hi >= len(ac) - 1:
            continue
        seg = ac[lo:hi]
        k = int(np.argmax(seg))
        lag = lo + k
        best = seg[k]
        if best / ac[0] < 0.30:
            continue
        # sửa lỗi quãng tám: nếu 2×lag vẫn còn tương quan mạnh ⇒ chọn quãng dưới
        for _ in range(2):
            l2 = lag * 2
            if l2 >= len(ac) - 2:
                break
            w = max(2, lag // 8)
            j = l2 - w + int(np.argmax(ac[l2 - w:l2 + w + 1]))
            if ac[j] / ac[lag] >= 0.85:
                lag = j
            else:
                break
        out.append(SR / lag)
    return out


def summarize(p):
    f = f0_track(load_mono(p))
    if not f:
        return {"file": str(p), "n": 0}
    a = np.array(f)
    med = float(np.median(a))
    # loại khung lệch quá 1 quãng tám so với trung vị (nhịễu đo)
    keep = a[(a > med / 1.9) & (a < med * 1.9)]
    return {"file": pathlib.Path(p).name, "n": len(f), "median_hz": round(float(np.median(keep)), 1),
            "p10": round(float(np.percentile(keep, 10)), 1),
            "p90": round(float(np.percentile(keep, 90)), 1)}


def main():
    args = sys.argv[1:]
    if args and args[0] == "--role":
        root = pathlib.Path(args[2])
        man = json.loads((root / f"manifest_tk_t13_{args[1]}.json").read_text(encoding="utf-8"))
        per = {}
        for it in man:
            p = root / it["file"]
            f = f0_track(load_mono(p))
            if f:
                per.setdefault(it["vai"], []).extend(f)
        base = {}
        for r, v in sorted(per.items()):
            a = np.array(v)
            med = float(np.median(a))
            keep = a[(a > med / 1.9) & (a < med * 1.9)]
            base[r] = float(np.median(keep))
            print(f"  {r:3s} n={len(v):5d} median={base[r]:6.1f} Hz  p10={np.percentile(keep,10):6.1f} p90={np.percentile(keep,90):6.1f}")
        print("\n  Cặp vai (nửa cung):")
        rl = sorted(base)
        for i in range(len(rl)):
            for j in range(i + 1, len(rl)):
                st = 12 * abs(np.log2(base[rl[i]] / base[rl[j]]))
                print(f"    {rl[i]:3s} ↔ {rl[j]:3s}: {st:5.2f} st  {'OK' if st >= 4 else 'FAIL'}")
        return

    for p in args:
        print(json.dumps(summarize(p), ensure_ascii=False))


if __name__ == "__main__":
    main()
