#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Multi-take TikTok Tập 12: sinh thêm variant cho các câu CER cao, giữ bản TỐT NHẤT.

Chọn bản theo CER đo bằng Whisper large-v3 (cùng model với cổng chính thức),
nên không thể "chọn theo cảm tính". Bản cũ luôn được so cùng thang.

    /Users/duonganhhai/ai/.venv/bin/python .work/multitake_tk12.py --lang vi --threshold 0.04 --variants 2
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
import vi_cer
import en_cer
import ja_cer

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--threshold", type=float, default=0.04)
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--ids", default="", help="danh sách mã câu cách nhau dấu phẩy (bỏ qua ngưỡng)")
    a = ap.parse_args()
    lang = a.lang
    d = G.OUT_DIRS[lang]
    man = {x["id"]: x for x in json.loads((d / f"manifest_tk_t12_{lang}.json").read_text(encoding="utf-8"))}
    large = {r["id"]: r for r in json.loads((d / "qc_cer_large.json").read_text(encoding="utf-8"))["items"]}
    if a.ids:
        ids = [s.strip() for s in a.ids.split(",") if s.strip()]
    else:
        ids = [sid for sid, r in large.items() if r["cer"] > a.threshold and "Amber Eyes" not in man[sid]["text"]]
    ids.sort(key=lambda s: -large[s]["cer"])
    print(f"[{lang.upper()}] {len(ids)} câu > {a.threshold*100:.0f}% (bỏ câu CTA): {ids}", flush=True)
    if not ids:
        return

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    from faster_whisper import WhisperModel

    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    spec = {it["id"]: it for it in G.parse_items(json.loads(G.SPEC_FILES[lang].read_text(encoding="utf-8")))}
    raw_out = HERE / "kaggle_higgs" / f"out_higgs_prod_tk12_{lang}"
    raw_out.mkdir(parents=True, exist_ok=True)
    ref_cache = {r: (model.encode_reference_audio(str(w)), t.read_text(encoding="utf-8").strip(), w.name)
                 for r, (w, t) in G.ROLE_MAPS[lang].items()}

    gens = {}
    for sid in ids:
        it = spec[sid]
        codes, ref_text, ref_name = ref_cache[it["role"]]
        for var in range(1, a.variants + 1):
            seed = int(hashlib.sha256(f"{sid}|{it['role']}|{ref_name}|0.8|mt{var}".encode()).hexdigest()[:8], 16)
            t0 = time.time()
            res = list(model.generate(text=it["text"], ref_audio_codes=codes, ref_text=ref_text,
                                      temperature=0.8, top_p=0.95, seed=seed,
                                      fade_in_ms=30.0, fade_out_ms=15.0))
            p = raw_out / G.raw_fname(sid, it["role"], ref_name, 10 + var)
            audio_write(str(p), res[0].audio, 24000)
            G.trim_silence_tail(p)
            gens.setdefault(sid, []).append(p)
            print(f"  {sid} v{var} -> {p.name} ({time.time()-t0:.1f}s)", flush=True)

    del model
    import gc
    gc.collect()

    print("[QC] Whisper large-v3 chọn bản tốt nhất...", flush=True)
    wm = WhisperModel("large-v3", device="cpu", compute_type="int8")
    mod = MOD[lang]
    bak = d / "_truoc_multitake"
    bak.mkdir(exist_ok=True)
    chosen_log = []
    for sid in ids:
        cands = [(d / G.fname(sid), "v0")] + [(p, p.stem.split("_v")[-1]) for p in gens.get(sid, [])]
        scored = []
        for p, tag in cands:
            segs, _ = wm.transcribe(str(p), language=lang, beam_size=5)
            asr = " ".join(s.text for s in segs).strip()
            scored.append((mod.cer_pair(spec[sid]["text"], asr), tag, p, asr))
        scored.sort(key=lambda x: x[0])
        best_cer, tag, best_path, asr = scored[0]
        old = d / G.fname(sid)
        if tag != "v0":
            if not (bak / old.name).exists():
                shutil.copy2(old, bak / old.name)
            shutil.copyfile(best_path, old)
        print(f"  {sid}: " + " | ".join(f"{t}={c*100:.1f}%" for c, t, _, _ in scored) +
              f" -> giữ {tag}", flush=True)
        chosen_log.append({"id": sid, "chosen": tag,
                           "cands": [{"tag": t, "cer": round(c, 4)} for c, t, _, _ in scored],
                           "asr": asr})
        man[sid]["cer"] = round(best_cer, 4)
        man[sid]["multitake"] = tag

    (d / "multitake_log.json").write_text(json.dumps(chosen_log, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / f"manifest_tk_t12_{lang}.json").write_text(json.dumps(list(man.values()), ensure_ascii=False, indent=2),
                                                    encoding="utf-8")
    print("[xong] manifest đã cập nhật CER mới", flush=True)


if __name__ == "__main__":
    main()
