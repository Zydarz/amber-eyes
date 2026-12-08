#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate sentences flagged REGEN by qc_voice_sentence.py (M3b) for AE_EP=70.

  AE_EP=70 AE_LANG=vi python3 .work/jh_regen.py

Reads .work/audio_s_higgs_jh_<lang>/regen_ids.txt, generates variant 1 with a
fresh seed, trims tail (M3), refreshes the manifest. Run qc_voice_sentence.py
again afterwards.
"""
import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("AE_EP", "70")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
os.environ["AE_LANG"] = LANG
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_higgs_prod_jh as G  # noqa: E402


def main():
    ids_p = G.AUDIO_OUT / "regen_ids.txt"
    ids = [x.strip() for x in ids_p.read_text(encoding="utf-8").splitlines() if x.strip()] if ids_p.exists() else []
    if not ids:
        print("No REGEN ids."); return
    man = {m["id"]: m for m in json.loads(G.MANIFEST.read_text(encoding="utf-8"))}
    print("%d câu REGEN: %s" % (len(ids), ", ".join(ids)), flush=True)

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    import hashlib

    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    refs = {}
    for role, (w, t) in G.REF.items():
        refs[role] = (model.encode_reference_audio(str(w)), t.read_text(encoding="utf-8").strip(), w.name)

    for sid in ids:
        m = man[sid]
        role, text = m["role"], m["text"]
        codes, ref_text, ref_name = refs[role]
        seed = int(hashlib.sha256(("%s|%s|%s|%s|1" % (sid, role, ref_name, LANG)).encode()).hexdigest()[:8], 16)
        t0 = time.time()
        res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                  temperature=0.8, top_p=0.95, seed=seed,
                                  fade_in_ms=30.0, fade_out_ms=15.0))
        dst = G.AUDIO_OUT / G.fname(sid)
        audio_write(str(dst), res[0].audio, res[0].sample_rate)
        raw = G.RAW_OUT / G.raw_fname(sid, role, ref_name, 1)
        audio_write(str(raw), res[0].audio, res[0].sample_rate)
        G.trim_silence_tail(dst)
        G.trim_silence_tail(raw)
        m.update({"seed": seed, "variant": 1, "f0": round(G.estimate_f0(dst), 1),
                  "gen_time": round(time.time() - t0, 1)})
        print("  %s (%s) -> %s %.1fs" % (sid, role, dst.name, time.time() - t0), flush=True)
        G.MANIFEST.write_text(json.dumps(list(man.values()), ensure_ascii=False, indent=1), encoding="utf-8")
        del res
    print("done", flush=True)


if __name__ == "__main__":
    main()
