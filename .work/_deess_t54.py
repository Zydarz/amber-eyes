# Tập 54: dịu âm s/x quá gắt (đỉnh 4–11 kHz > −15 dB so với lời). Chỉ hạ đúng khung gắt; bản gốc lưu trong _truoc_deess/.
import sys, json, shutil, wave
import numpy as np
from pathlib import Path
s = {"vi": "", "en": "_EN", "ja": "_JA"}[sys.argv[1]]; D = Path(__file__).parent / f"audio_s_higgs{s}_t54"; B = D / "_truoc_deess"; B.mkdir(exist_ok=True)
for p in sorted(D.glob("s*.wav")):
    w = wave.open(str(p)); par = w.getparams(); sr = w.getframerate(); assert par.nchannels == 1 and par.sampwidth == 2
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768; W, hop = 960, 240
    n = 1 + max(0, (len(x) - 1) // hop); y = np.zeros(len(x) + 2 * W); nrm = np.zeros_like(y); X = np.pad(x, (W, W)); h = np.hanning(W)
    y = np.zeros(len(X)); nrm = np.zeros(len(X)); c = int(4000 * W / sr)
    Fr = np.lib.stride_tricks.sliding_window_view(X, W)[::hop] * h; Z = np.fft.rfft(Fr); P2 = np.abs(Z) ** 2
    ref = np.percentile(10 * np.log10(P2.sum(1) + 1e-9), 95); hf = 10 * np.log10(P2[:, c:].sum(1) + 1e-9) - ref
    if hf.max() <= -15: continue
    g = 10 ** (-np.maximum(0, hf + 20) / 20); g = np.minimum.reduce([np.roll(g, k) for k in (-1, 0, 1)]); Z[:, c:] *= g[:, None]
    fr = np.fft.irfft(Z, W) * h
    for i in range(len(fr)): y[i * hop:i * hop + W] += fr[i]; nrm[i * hop:i * hop + W] += h * h
    out = (y / np.maximum(nrm, 1e-6))[W:W + len(x)]
    if not (B / p.name).exists(): shutil.copy2(p, B / p.name)
    o = wave.open(str(p), "wb"); o.setparams(par); o.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
    print(p.name, f"đỉnh s/x {hf.max():.0f} dB → ≤ −20 dB")
