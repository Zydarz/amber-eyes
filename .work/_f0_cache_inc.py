# -*- coding: utf-8 -*-
"""Do F0 YIN cho take vong 2 — GHI TANG DAN (checkpoint) de khong mat cong khi bi dung.

    py -3 .work/_f0_cache_inc.py --ep 17 [--src=out_g14] [--workers=6]

Key giong voi select_g14.py: "<lang>_ultimate/<ten file>" -> F0 trung vi.
Chi do cac file CHUA co trong cache.
"""
import importlib.util
import json
import os
import pathlib
import sys
import time
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import numpy as np
import soundfile as sf

_spec = importlib.util.spec_from_file_location("voxcpm_yin_f0", ROOT / ".work/voxcpm_yin_f0.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
yin = _mod.yin


def f0_of(p):
    try:
        x, sr = sf.read(str(p), dtype="float32")
        if x.ndim > 1:
            x = x.mean(1)
        f = yin(x, sr)
        v = round(float(np.median(f)), 2) if len(f) >= 5 else 0.0
    except Exception as e:  # noqa: BLE001
        v = 0.0
        print("   LOI", p.name, repr(e)[:80], flush=True)
    return p, v


def main():
    ep = None
    src = "out_g14"
    workers = 6
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--ep":
            ep = args[i + 1]
        elif a.startswith("--src="):
            src = a.split("=", 1)[1]
        elif a.startswith("--workers="):
            workers = int(a.split("=", 1)[1])
    d = TK / ("ep%s" % ep) / src / "out"
    cache_path = d / "f0_cache.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    files = sorted(d.rglob("*.wav"))
    todo = [p for p in files if (p.parent.name + "/" + p.name) not in cache]
    print(f"ep{ep}/{src}: {len(files)} wav · can do {len(todo)} · workers={workers}", flush=True)
    t0 = time.time()
    done = 0
    with Pool(workers) as pool:
        for p, v in pool.imap_unordered(f0_of, todo, chunksize=1):
            cache[p.parent.name + "/" + p.name] = v
            done += 1
            if done % 20 == 0 or done == len(todo):
                cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
                el = time.time() - t0
                print(f"  {done}/{len(todo)} · {el:.0f}s · {el/max(done,1):.1f}s/file · "
                      f"cache={len(cache)}", flush=True)
    cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"-> {cache_path} ({len(cache)} muc, {time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
