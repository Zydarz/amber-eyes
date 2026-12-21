# -*- coding: utf-8 -*-
"""Do thoi gian yin() cho 1 file + so sanh voi ban vector hoa (xem _f0_fast.py)."""
import importlib.util
import pathlib
import sys
import time

import numpy as np
import soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_spec = importlib.util.spec_from_file_location("voxcpm_yin_f0", ROOT / ".work/voxcpm_yin_f0.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
yin = _mod.yin

p = pathlib.Path(sys.argv[1])
x, sr = sf.read(str(p), dtype="float32")
if x.ndim > 1:
    x = x.mean(1)
print(f"file={p.name} dur={len(x)/sr:.2f}s sr={sr}")

t0 = time.time()
f = yin(x, sr)
t1 = time.time()
print(f"ref  yin: {t1-t0:.1f}s  n={len(f)} median={np.median(f):.3f}")

try:
    import importlib.util as iu
    s2 = iu.spec_from_file_location("f0_fast", ROOT / ".work/_f0_fast.py")
    m2 = iu.module_from_spec(s2)
    s2.loader.exec_module(m2)
    t0 = time.time()
    g = m2.yin(x, sr)
    t1 = time.time()
    print(f"fast yin: {t1-t0:.1f}s  n={len(g)} median={np.median(g):.3f}")
    if len(f) == len(g):
        d = np.abs(f - g)
        print(f"max abs diff = {d.max():.6f} Hz · median diff = {np.median(d):.6f} Hz")
    else:
        print(f"LEN KHAC: ref={len(f)} fast={len(g)}")
except FileNotFoundError:
    print("chua co _f0_fast.py")
