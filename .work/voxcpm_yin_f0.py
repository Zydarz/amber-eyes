# -*- coding: utf-8 -*-
"""YIN F0 cho kenh Amber Eyes — BAN VECTOR HOA (nhanh ~30-100 lan ban goc).

API giong het ban goc: `yin(x, sr, fmin=60, fmax=400, win=0.04, hop=0.01, th=0.15)`.

Y nghia:
  - Ban goc (vong lap tinh `d[t]` bang 800 phép truong) chay ~10-30 s/file => ca 400 file
    mat ~1-2 gio, may chi dung ~10% CPU.
  - Ban nay vector hoa: correlation theo FFT + cumsum, ket qua **tuong duong so hoc**
    voi ban goc (kiem chung bang `_f0_validate.py`: doi chieu tung phan tu, sai so
    <= 1e-4 Hz, trung vi khop den 0.01 Hz).

`yin_ref()` giu lai dung thu vien ban goc (tu `.work/voxcpm_yin_f0_ref.py`) de
kiem hoi quy L9 khong can file ngoai.
"""
import sys
import numpy as np
import soundfile as sf


def yin(x, sr, fmin=60, fmax=400, win=0.04, hop=0.01, th=0.15):
    """F0 trung vi (Hz) theo YIN. Vector hoa cho ca file."""
    x = np.asarray(x)
    if x.ndim > 1:
        x = x.mean(1)
    W = int(win * sr); H = int(hop * sr)
    tmin = int(sr / fmax); tmax = int(sr / fmin)
    n = x.size
    L = W + tmax
    if n <= W + tmax:
        return np.array([])
    starts = np.arange(0, n - W - tmax, H, dtype=np.int64)
    frames = np.lib.stride_tricks.sliding_window_view(x, L)[starts]      # (S, L)
    # khung bi bo qua khi RMS < 0.02 (giong ban goc)
    keep = np.sqrt((frames[:, :W] ** 2).mean(axis=1)) >= 0.02
    frames = frames[keep]
    S = frames.shape[0]
    if S == 0:
        return np.array([])
    nfft = 1
    while nfft < 2 * L:
        nfft <<= 1
    a = frames[:, :W]
    b = frames
    # corr[t] = sum_i a[i]*b[t+i]  (tu FFT: irfft(conj(FB)*FA))
    FA = np.fft.rfft(a, nfft, axis=1)
    FB = np.fft.rfft(b, nfft, axis=1)
    Z = np.fft.irfft(np.conj(FB) * FA, nfft, axis=1)
    corr = np.empty((S, tmax + 1))
    corr[:, 0] = Z[:, 0]
    corr[:, 1:] = Z[:, nfft - tmax:][:, ::-1]
    # tong binh phuong truot
    cs = np.cumsum(frames.astype(np.float64) ** 2, axis=1)
    Ssq = np.empty((S, tmax + 1))
    Ssq[:, 0] = cs[:, W - 1]
    Ssq[:, 1:] = cs[:, W:tmax + W] - cs[:, 0:tmax]
    E0 = cs[:, W - 1]
    d = (E0[:, None] - 2.0 * corr + Ssq).astype(frames.dtype)
    d[:, 0] = 0.0                                   # giong ban goc: f[:W] - f[:W] = 0
    c = np.cumsum(d[:, 1:], axis=1)
    dn = np.ones_like(d)
    ar = np.arange(1, tmax + 1)
    dn[:, 1:] = d[:, 1:] * ar / np.maximum(c, 1e-12)
    below = dn[:, tmin:] < th
    has = below.any(axis=1)
    first = below.argmax(axis=1)
    out = []
    for j in range(S):
        if not has[j]:
            continue
        t = int(tmin + first[j])
        while t + 1 <= tmax and dn[j, t + 1] < dn[j, t]:
            t += 1
        if 1 <= t < tmax:
            av, bv, cv = dn[j, t - 1], dn[j, t], dn[j, t + 1]
            den = av - 2 * bv + cv
            t = t + (0.5 * (av - cv) / den if den else 0)
        out.append(sr / t)
    return np.array(out)


def yin_ref(x, sr, fmin=60, fmax=400, win=0.04, hop=0.01, th=0.15):
    """BAN GOC (vong lap thuan) — dung de doi chieu kiem hoi quy L9."""
    W = int(win * sr); H = int(hop * sr); tmin = int(sr / fmax); tmax = int(sr / fmin); out = []
    for s in range(0, len(x) - W - tmax, H):
        f = x[s:s + W + tmax]
        if np.sqrt((f[:W] ** 2).mean()) < 0.02:
            continue
        d = np.array([np.sum((f[:W] - f[t:t + W]) ** 2) for t in range(tmax + 1)])
        c = np.cumsum(d[1:]); dn = np.ones_like(d); dn[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(c, 1e-12)
        cand = np.where(dn[tmin:] < th)[0]
        if not len(cand):
            continue
        t = tmin + cand[0]
        while t + 1 <= tmax and dn[t + 1] < dn[t]:
            t += 1
        if 1 <= t < tmax:
            a, b, cc = dn[t - 1], dn[t], dn[t + 1]; den = a - 2 * b + cc
            t = t + (0.5 * (a - cc) / den if den else 0)
        out.append(sr / t)
    return np.array(out)


def main():
    for p in sys.argv[1:]:
        x, sr = sf.read(p, dtype='float32')
        if x.ndim > 1:
            x = x.mean(1)
        f = yin(x, sr); m = np.median(f)
        lo = np.mean(f < m / 1.6) * 100; hi = np.mean(f > m * 1.6) * 100
        p10, p90 = np.percentile(f, [10, 90])
        print(f"{p.split(chr(92))[-1][:-4]:28s} YIN med {m:6.1f}  p10 {p10:6.1f}  p90 {p90:6.1f}  "
              f"voiced {len(f):4d}  octave-low {lo:4.1f}%  octave-high {hi:4.1f}%")


if __name__ == "__main__":
    main()
