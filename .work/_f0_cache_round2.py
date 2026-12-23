# -*- coding: utf-8 -*-
"""Do F0 YIN SONG SONG cho cac take vong 2 va ghi f0_cache.json (dung dinh dang select_g14 doc).

    py -3 .work/_f0_cache_round2.py --ep 18 [--ep 17]

select_g14.py doc doc: f0_cache.json o thu muc <src>/out/, key = "<lang>_ultimate/<ten file>".
"""
import importlib.util
import json
import os
import pathlib
import sys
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
    x, sr = sf.read(str(p), dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    f = yin(x, sr)
    return p, round(float(np.median(f)), 2) if len(f) >= 5 else 0.0


def main():
    eps = []
    for a in sys.argv[1:]:
        if a.startswith("--ep"):
            eps.append(a.split("=")[1] if "=" in a else sys.argv[sys.argv.index(a) + 1])
    for ep in eps:
        for src in ("out_g14", "out"):
            d = TK / ("ep%s" % ep) / src / "out"
            if not d.exists():
                continue
            files = [p for p in d.rglob("*.wav")]
            if not files:
                continue
            cache_path = d / "f0_cache.json"
            cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
            todo = [p for p in files if (p.parent.name + "/" + p.name) not in cache]
            print(f"ep{ep}/{src}: {len(files)} wav, can do {len(todo)}")
            if todo:
                with Pool(min(10, os.cpu_count() or 4)) as pool:
                    for p, v in pool.map(f0_of, todo, chunksize=1):
                        cache[p.parent.name + "/" + p.name] = v
            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
            print(f"  -> {cache_path} ({len(cache)} muc)")


if __name__ == "__main__":
    main()
