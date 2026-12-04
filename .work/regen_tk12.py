#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh lại (variant 1) các câu TikTok Tập 12 bị cổng M3b kết luận REGEN.

    /Users/duonganhhai/ai/.venv/bin/python .work/regen_tk12.py \
        --langs vi: "TK1.01#1,TK4.01#8" ja:"TK2.01#1"
"""
import argparse
import hashlib
import json
import pathlib
import shutil
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_higgs_prod_tk12_all as G


def parse_pairs(items):
    out = {}
    for raw in items:
        lang, ids = raw.split(":", 1)
        out[lang] = [x.strip() for x in ids.split(",") if x.strip()]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", nargs="+", required=True)
    a = ap.parse_args()
    jobs = parse_pairs(a.items)

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write

    print("[PHA 1] Loading Higgs...", flush=True)
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")

    for lang, ids in jobs.items():
        spec = json.loads(G.SPEC_FILES[lang].read_text(encoding="utf-8"))
        items = {it["id"]: it for it in G.parse_items(spec)}
        out_dir = G.OUT_DIRS[lang]
        raw_out = HERE / "kaggle_higgs" / f"out_higgs_prod_tk12_{lang}"
        raw_out.mkdir(parents=True, exist_ok=True)
        ref_cache = {r: (model.encode_reference_audio(str(w)), t.read_text(encoding="utf-8").strip(), w.name)
                     for r, (w, t) in G.ROLE_MAPS[lang].items()}
        for sid in ids:
            it = items[sid]
            role, text = it["role"], it["text"]
            codes, ref_text, ref_name = ref_cache[role]
            seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|1".encode()).hexdigest()[:8], 16)
            print(f"  [{lang.upper()}] {sid} ({role}) variant=1 seed={seed}", flush=True)
            t0 = time.time()
            res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                      temperature=0.8, top_p=0.95, seed=seed,
                                      fade_in_ms=30.0, fade_out_ms=15.0))
            raw = raw_out / G.raw_fname(sid, role, ref_name, 1)
            audio_write(str(raw), res[0].audio, 24000)
            G.trim_silence_tail(raw)
            dst = out_dir / G.fname(sid)
            bak = out_dir / "_truoc_regen"
            bak.mkdir(exist_ok=True)
            if dst.exists() and not (bak / dst.name).exists():
                shutil.copy2(dst, bak / dst.name)
            shutil.copyfile(str(raw), str(dst))
            print(f"      -> {dst.name} in {time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
