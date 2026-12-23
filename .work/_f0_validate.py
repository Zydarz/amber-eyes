# -*- coding: utf-8 -*-
"""Kiem chung L9: YIN vector hoa (voxcpm_yin_f0.yin) vs BAN GOC (yin_ref).

So sanh tung phan tu F0 + thoi gian chay. Dung file that su co trong workspace.
"""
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
yin, yin_ref = _mod.yin, _mod.yin_ref

FILES = [
    "02_SAN_XUAT/TIKTOK/Tap15/master_audio_TK1.wav",
    "02_SAN_XUAT/TIKTOK/Tap16_EN/master_audio_TK3.wav",
    ".work/kaggle_voxcpm/tk/ep15/out/out/vi_ultimate/TK1_01.wav",
    ".work/kaggle_voxcpm/tk/ep17/out/out/ja_ultimate/TK3_01.wav",
    ".work/kaggle_voxcpm/tk/ep18/out/out/en_ultimate/TK5_02.wav",
]


def pick_extra(n):
    """them file wav ngau nhien tu cac thu muc san xuat."""
    import random
    roots = [
        ROOT / ".work/kaggle_voxcpm/tk/ep17/out_g14/out",
        ROOT / ".work/kaggle_voxcpm/tk/ep18/out_g14/out",
        ROOT / ".work/kaggle_voxcpm/tk/ep17/out/out",
    ]
    pool = []
    for r in roots:
        if r.exists():
            pool += sorted(r.rglob("*.wav"))
    random.seed(17)
    random.shuffle(pool)
    return pool[:n]


def run(path, do_ref=True):
    x, sr = sf.read(str(path), dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    t0 = time.time()
    g = yin(x, sr)
    tf = time.time() - t0
    if not do_ref:
        print(f"  {path.name:28s} fast {tf:5.2f}s  n={len(g):4d}  med={np.median(g):8.3f}")
        return
    t0 = time.time()
    f = yin_ref(x, sr)
    tr = time.time() - t0
    if len(f) != len(g):
        print(f"  {path.name:28s} LEN KHAC ref={len(f)} fast={len(g)}  (ref {tr:.1f}s / fast {tf:.1f}s)")
        return
    d = np.abs(f - g)
    md = float(np.median(f)); mg = float(np.median(g))
    print(f"  {path.name:28s} ref {tr:6.1f}s / fast {tf:5.2f}s  n={len(f):4d}  "
          f"max|dF0|={d.max():.6f} Hz  med|dF0|={np.median(d):.6f}  "
          f"med ref={md:.4f} fast={mg:.4f} dmed={abs(md-mg):.6f}")


def main():
    print("== file co san ==")
    for rel in FILES:
        p = ROOT / rel
        if p.exists():
            run(p)
        else:
            print(f"  (thieu) {rel}")
    print("== file ngau nhien (vong 2 + vong 1) ==")
    for p in pick_extra(5):
        run(p)
    print("== THOI GIAN: 1 file voi YIN thuan de so sanh them ==")


if __name__ == "__main__":
    main()
