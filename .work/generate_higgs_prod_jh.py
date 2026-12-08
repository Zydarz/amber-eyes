#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Higgs Audio v3 production for the Jensen Huang special (AE_EP=70), Mac/MLX.

Follows 00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md:
  M1  pre-encode the 5 reference voices exactly once
  M2  TTS only here; Whisper / UTMOS run in a separate process afterwards
  M3  trim silent tail > 0.8 s at -45 dBFS
  M4  no <|emotion:...|> tags (payload carries none)
  M6  progress JSON written after every sentence for hourly supervision

Usage:
  AE_EP=70 AE_LANG=vi /Users/duonganhhai/ai/.venv/bin/python .work/generate_higgs_prod_jh.py
  ... en / ja

Outputs:
  .work/audio_s_higgs_jh_<lang>/sA_B_KK.wav
  .work/tts_manifest[_<LANG>]_t70.json
  .work/jh_progress_<lang>.json
"""
import gc
import hashlib
import json
import os
import pathlib
import sys
import time
import wave

import numpy as np

os.environ.setdefault("AE_EP", "70")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
if LANG not in ("vi", "en", "ja"):
    raise SystemExit("AE_LANG must be vi|en|ja")
os.environ["AE_LANG"] = LANG

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import edition as ED  # noqa: E402

LS = "" if LANG == "vi" else "_" + LANG.upper()
PAYLOAD = HERE / "kaggle_higgs" / ("higgs_payload%s_t70.json" % LS)
AUDIO_OUT = HERE / ("audio_s_higgs_jh_%s" % LANG)
RAW_OUT = HERE / "kaggle_higgs" / ("out_higgs_jh_%s" % LANG)
MANIFEST = HERE / ("tts_manifest%s_t70.json" % LS)
PROGRESS = HERE / ("jh_progress_%s.json" % LANG)
LOG = HERE / ("jh_gen_%s.log" % LANG)
AUDIO_OUT.mkdir(parents=True, exist_ok=True)
RAW_OUT.mkdir(parents=True, exist_ok=True)

REF = {
    "vi": {
        "H": (ROOT / "assets/voice_ref_voxcpm2/H.wav", ROOT / "assets/voice_ref_voxcpm2/H.txt"),
        "D": (ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.wav", ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.txt"),
        "C": (ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.wav", ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.txt"),
        "N1": (ROOT / "assets/voice_ref_voxcpm2_g9/W6_LOW.wav", ROOT / "assets/voice_ref_voxcpm2_g9/W6_LOW.txt"),
        "N2": (ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.wav", ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.txt"),
    },
    "en": {
        "H": (ROOT / "assets/voice_ref_voxcpm2_en/H.wav", ROOT / "assets/voice_ref_voxcpm2_en/H.txt"),
        "D": (ROOT / "assets/voice_ref_voxcpm2_en/D.wav", ROOT / "assets/voice_ref_voxcpm2_en/D.txt"),
        "C": (ROOT / "assets/voice_ref_voxcpm2_en/C.wav", ROOT / "assets/voice_ref_voxcpm2_en/C.txt"),
        "N1": (ROOT / "assets/voice_ref_voxcpm2_en/W6_LOW_EN.wav", ROOT / "assets/voice_ref_voxcpm2_en/W6_LOW_EN.txt"),
        "N2": (ROOT / "assets/voice_ref_voxcpm2_en/W5_HIGH_EN.wav", ROOT / "assets/voice_ref_voxcpm2_en/W5_HIGH_EN.txt"),
    },
    "ja": {
        "H": (ROOT / "assets/voice_ref_voxcpm2_ja/H.wav", ROOT / "assets/voice_ref_voxcpm2_ja/H.txt"),
        "D": (ROOT / "assets/voice_ref_voxcpm2_ja/D.wav", ROOT / "assets/voice_ref_voxcpm2_ja/D.txt"),
        "C": (ROOT / "assets/voice_ref_voxcpm2_ja/C.wav", ROOT / "assets/voice_ref_voxcpm2_ja/C.txt"),
        "N1": (ROOT / "assets/voice_ref_voxcpm2_ja/W6_LOW_JA.wav", ROOT / "assets/voice_ref_voxcpm2_ja/W6_LOW_JA.txt"),
        "N2": (ROOT / "assets/voice_ref_voxcpm2_ja/W5_HIGH_JA.wav", ROOT / "assets/voice_ref_voxcpm2_ja/W5_HIGH_JA.txt"),
    },
}[LANG]


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def raw_fname(sid, role, ref, var):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"{a}_{b}_{k}_{role}_{pathlib.Path(ref).stem}_v{var}.wav"


def estimate_f0(wav_path):
    try:
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        frame_len, hop_len = int(sr * 0.04), int(sr * 0.01)
        f0_list = []
        min_lag, max_lag = int(sr / 450), int(sr / 60)
        for i in range(0, len(data) - frame_len, hop_len):
            frame = data[i:i + frame_len]
            if np.std(frame) < 0.01:
                continue
            corr = np.correlate(frame, frame, mode="full")[len(frame) - 1:]
            if len(corr) <= max_lag:
                continue
            peak_idx = np.argmax(corr[min_lag:max_lag]) + min_lag
            if corr[0] > 0 and corr[peak_idx] / corr[0] > 0.4:
                f0_list.append(sr / peak_idx)
        return float(np.median(f0_list)) if f0_list else 0.0
    except Exception:
        return 0.0


def trim_silence_tail(wav_path, threshold_db=-45.0, min_tail_sec=0.8):
    """M3: prune silent tail > 0.8 s below -45 dBFS, keep 0.3 s + 30 ms fade."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    total_dur = len(data) / sr
    hop = int(sr * 0.02)
    thresh = 10.0 ** (threshold_db / 20.0)
    last_active = len(data)
    for i in range(len(data) - hop, 0, -hop):
        chunk = data[i:i + hop]
        if np.sqrt(np.mean(chunk ** 2) + 1e-9) >= thresh:
            last_active = i + hop
            break
    tail_dur = (len(data) - last_active) / sr
    if tail_dur > min_tail_sec:
        keep = int(last_active + 0.3 * sr)
        if keep < len(data):
            trimmed = data[:keep].copy()
            fade = int(0.03 * sr)
            if len(trimmed) > fade:
                trimmed[-fade:] *= np.linspace(1.0, 0.0, fade)
            int_data = (np.clip(trimmed, -1.0, 1.0) * 32767.0).astype(np.int16)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(int_data.tobytes())
            print("      [TRIM] tail %.2fs -> %.2fs" % (tail_dur, len(trimmed) / sr), flush=True)


def build_manifest(items):
    """Build/refresh the tts manifest (file, role, display, emotion, speed)."""
    import tts_sentences as TS
    planned = {p["id"]: p for p in TS.plan_items()}
    script = json.loads(ED.SCRIPT_JSON.read_text(encoding="utf-8"))
    disp = {s["id"]: s["text"] for e in script if e["kind"] == "LOI" for s in e["sentences"]}
    man = []
    for it in items:
        p = planned.get(it["id"], {})
        man.append({
            "id": it["id"], "role": it["role"], "file": fname(it["id"]),
            "text": it["text"], "display": disp.get(it["id"], it["text"]),
            "emotion": p.get("emotion", "neutral"), "speed": p.get("speed", 0.95),
            "voice": p.get("voice", ""), "pitch": p.get("pitch", 0),
        })
    MANIFEST.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    return man


def log(msg):
    print(msg, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(msg + "\n")


def main():
    payload = json.loads(PAYLOAD.read_text(encoding="utf-8"))
    items = payload["items"]
    man = {m["id"]: m for m in build_manifest(items)}
    print("=" * 78, flush=True)
    print("HIGGS v3 · JENSEN HUANG · %s · %d câu" % (LANG.upper(), len(items)), flush=True)
    print("=" * 78, flush=True)

    print("\n[1/4] Loading Higgs Audio v3 (MLX)...", flush=True)
    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    t0 = time.time()
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    print("  model loaded %.1fs" % (time.time() - t0), flush=True)

    print("\n[2/4] Pre-encoding %d reference voices (M1)..." % len(REF), flush=True)
    ref_cache = {}
    for role, (wpath, tpath) in REF.items():
        codes = model.encode_reference_audio(str(wpath))
        ref_cache[role] = (codes, tpath.read_text(encoding="utf-8").strip(), wpath.name)
        print("  %-2s <- %s" % (role, wpath.name), flush=True)

    print("\n[3/4] Synthesis...", flush=True)
    done = sum(1 for it in items if (AUDIO_OUT / fname(it["id"])).exists())
    start = time.time()
    times = []
    for idx, it in enumerate(items):
        sid, role, text = it["id"], it["role"], it["text"]
        dst = AUDIO_OUT / fname(sid)
        if dst.exists() and dst.stat().st_size > 4000:
            if idx % 25 == 0:
                print("  [%03d/%d] %s -> skip (exists)" % (idx + 1, len(items), sid), flush=True)
            continue
        codes, ref_text, ref_name = ref_cache[role]
        seed = int(hashlib.sha256(("%s|%s|%s|%s|0" % (sid, role, ref_name, LANG)).encode()).hexdigest()[:8], 16)
        t1 = time.time()
        res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                  temperature=0.8, top_p=0.95, seed=seed,
                                  fade_in_ms=30.0, fade_out_ms=15.0))
        gen = time.time() - t1
        audio_write(str(dst), res[0].audio, res[0].sample_rate)
        raw = RAW_OUT / raw_fname(sid, role, ref_name, 0)
        audio_write(str(raw), res[0].audio, res[0].sample_rate)
        trim_silence_tail(dst)
        trim_silence_tail(raw)
        dur = len(res[0].audio) / res[0].sample_rate
        del res
        f0 = estimate_f0(dst)
        man[sid].update({"seed": seed, "variant": 0, "f0": round(f0, 1),
                         "gen_time": round(gen, 1), "dur": round(dur, 2), "ref_wav": ref_name})
        times.append(gen)
        MANIFEST.write_text(json.dumps(list(man.values()), ensure_ascii=False, indent=1), encoding="utf-8")
        done += 1
        elapsed = time.time() - start
        avg = elapsed / max(len(times), 1)
        eta = avg * (len(items) - done)
        PROGRESS.write_text(json.dumps({
            "lang": LANG, "done": done, "total": len(items), "current": sid,
            "last_gen_s": round(gen, 1), "avg_s": round(avg, 1), "eta_min": round(eta / 60, 1),
            "elapsed_min": round(elapsed / 60, 1), "updated": time.strftime("%Y-%m-%d %H:%M:%S"),
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        if idx % 10 == 0 or gen > 30:
            print("  [%03d/%d] %s (%s) %.1fs · dur %.1fs · F0 %.0fHz · ETA %.0f min"
                  % (idx + 1, len(items), sid, role, gen, dur, f0, eta / 60), flush=True)
        if done % 12 == 0:
            gc.collect()
            try:
                import mlx.core as mx
                mx.clear_cache()
            except Exception:
                pass

    print("\n[4/4] Done %d/%d in %.1f min" % (done, len(items), (time.time() - start) / 60), flush=True)
    PROGRESS.write_text(json.dumps({
        "lang": LANG, "done": done, "total": len(items), "state": "generated",
        "elapsed_min": round((time.time() - start) / 60, 1),
        "updated": time.strftime("%Y-%m-%d %H:%M:%S"),
    }, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
