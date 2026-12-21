# -*- coding: utf-8 -*-
"""So sanh nhanh 1 file ngan: yin vector hoa vs yin_ref (co flush)."""
import importlib.util
import pathlib
import sys
import time

import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

_spec = importlib.util.spec_from_file_location("voxcpm_yin_f0", ROOT / ".work/voxcpm_yin_f0.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
yin, yin_ref = _mod.yin, _mod.yin_ref

p = pathlib.Path(sys.argv[1])
x, sr = sf.read(str(p), dtype="float32")
if x.ndim > 1:
    x = x.mean(1)
print(f"file={p.name} dur={len(x)/sr:.2f}s", flush=True)

t0 = time.time(); g = yin(x, sr); tf = time.time() - t0
print(f"fast : {tf:6.2f}s  n={len(g):4d}  median={np.median(g):.4f}", flush=True)

t0 = time.time(); f = yin_ref(x, sr); tr = time.time() - t0
print(f"ref  : {tr:6.2f}s  n={len(f):4d}  median={np.median(f):.4f}", flush=True)

if len(f) != len(g):
    print(f"!! LEN KHAC ref={len(f)} fast={len(g)}", flush=True)
else:
    d = np.abs(f - g)
    print(f"max|dF0| = {d.max():.6f} Hz · median|dF0| = {np.median(d):.6f} Hz · "
          f"|d median| = {abs(np.median(f)-np.median(g)):.6f} Hz", flush=True)
    if d.max() > 0.05:
        k = int(np.argmax(d))
        print(f"  worst idx {k}: ref={f[k]:.4f} fast={g[k]:.4f}", flush=True)
