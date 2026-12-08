#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Multi-take TikTok Tập 13 — sinh thêm biến thể cho các câu CER cao, giữ bản TỐT NHẤT.

Chọn bản theo CER đo bằng Whisper large-v3 (cùng model với cổng chính thức), không chọn cảm tính.
Bản cũ luôn được so trên cùng thang. Bản gốc lưu `_truoc_multitake/`.

    /Users/duonganhhai/ai/.venv/bin/python .work/multitake_tk13.py --lang vi --threshold 0.05 --variants 2
    /Users/duonganhhai/ai/.venv/bin/python .work/multitake_tk13.py --lang vi --ids "TK1.01#5,TK4.01#1"
"""
import argparse
import gc
import hashlib
import json
import pathlib
import shutil
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_higgs_prod_tk13_all as G
import vi_cer
import en_cer
import ja_cer

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}


def norm_asr(asr, lang):
    """Q3a — chuẩn hoá vế ASR giống lúc đo CER chính thức (VI: 911 đọc 'chín một một')."""
    return asr.replace("911", "chín một một") if lang == "vi" else asr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--threshold", type=float, default=0.05)
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--ids", default="")
    a = ap.parse_args()
    lang = a.lang
    d = G.OUT_DIRS[lang]
    man = {x["id"]: x for x in json.loads((d / f"manifest_tk_t13_{lang}.json").read_text(encoding="utf-8"))}
    cer3 = json.loads((d / f"qc_cer3_{lang}.json").read_text(encoding="utf-8"))["items"]
    large = {r["id"]: r for r in cer3}
    if a.ids:
        ids = [s.strip() for s in a.ids.split(",") if s.strip()]
    else:
        ids = [sid for sid, r in large.items()
               if r["cer"] > a.threshold and "Amber Eyes" not in man[sid]["text"]]
    ids.sort(key=lambda s: -large[s]["cer"])
    print(f"[{lang.upper()}] {len(ids)} câu > {a.threshold*100:.0f}% (bỏ CTA): {ids}", flush=True)
    if not ids:
        return

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    from faster_whisper import WhisperModel

    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    spec = {it["id"]: it for it in G.parse_items(json.loads(G.SPEC_FILES[lang].read_text(encoding="utf-8")))}
    raw_out = HERE / "kaggle_higgs" / f"out_higgs_prod_tk13_{lang}"
    raw_out.mkdir(parents=True, exist_ok=True)
    ref_cache = {r: (model.encode_reference_audio(str(w)), t.read_text(encoding="utf-8").strip(), w.name)
                 for r, (w, t) in G.ROLE_MAPS[lang].items()}

    gens = {}
    for sid in ids:
        it = spec[sid]
        codes, ref_text, ref_name = ref_cache[it["role"]]
        text = G.spoken_text(it["text"], lang)
        for var in range(1, a.variants + 1):
            seed = int(hashlib.sha256(f"{sid}|{it['role']}|{ref_name}|0.8|mt{var}".encode()).hexdigest()[:8], 16)
            t0 = time.time()
            res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                      temperature=0.8, top_p=0.95, seed=seed,
                                      fade_in_ms=30.0, fade_out_ms=15.0))
            p = raw_out / G.raw_fname(sid, it["role"], ref_name, 10 + var)
            audio_write(str(p), res[0].audio, 24000)
            G.trim_silence_tail(p)
            gens.setdefault(sid, []).append(p)
            print(f"  {sid} v{var} -> {p.name} ({time.time()-t0:.1f}s)", flush=True)

    del model
    gc.collect()

    print("[QC] Whisper large-v3 chọn bản tốt nhất...", flush=True)
    wm = WhisperModel("large-v3", device="cpu", compute_type="int8")
    mod = MOD[lang]
    bak = d / "_truoc_multitake"
    bak.mkdir(exist_ok=True)
    log = []
    for sid in ids:
        cur = d / G.fname(sid)
        cands = [(cur, "v0")] + [(p, p.stem.split("_v")[-1]) for p in gens.get(sid, [])]
        scored = []
        for p, tag in cands:
            segs, _ = wm.transcribe(str(p), language=lang, beam_size=5)
            asr = norm_asr(" ".join(s.text for s in segs).strip(), lang)
            scored.append((mod.cer_pair(man[sid]["text"], asr), tag, p, asr))
        scored.sort(key=lambda x: x[0])
        best_cer, tag, best_path, asr = scored[0]
        if tag != "v0":
            if not (bak / cur.name).exists():
                shutil.copy2(cur, bak / cur.name)
            shutil.copyfile(best_path, cur)
        print(f"  {sid}: " + " | ".join(f"{t}={c*100:.1f}%" for c, t, _, _ in scored) + f" -> giữ {tag}", flush=True)
        log.append({"id": sid, "chosen": tag,
                    "cands": [{"tag": t, "cer": round(c, 4)} for c, t, _, _ in scored], "asr": asr})
        man[sid]["cer"] = round(best_cer, 4)
        man[sid]["multitake"] = tag

    (d / "multitake_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / f"manifest_tk_t13_{lang}.json").write_text(json.dumps(list(man.values()), ensure_ascii=False, indent=2),
                                                    encoding="utf-8")
    print("[xong] manifest đã cập nhật CER mới — nhớ chạy lại M3b + dựng lại clip bị đổi", flush=True)


if __name__ == "__main__":
    main()
