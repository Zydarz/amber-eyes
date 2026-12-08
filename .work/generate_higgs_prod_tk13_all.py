#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Production Audio Generator for TikTok Episode 13 (VI / EN / JA) — Higgs Audio v3 trên MLX.

Theo QUY_TAC_HIGGS_MAC.md (M1, M2, M3, M3b, M4, M6) + AGENTS.md (G1–G13):
- Pre-encode 1 lần / vai (M1); tách pha TTS (MLX) và QC (Whisper) (M2).
- Cắt đuôi câm > 0.8 s @ -45 dBFS (M3); sau đó chạy .work/qc_tk13_sentences.py --fix (M3b).
- CẤM thẻ <|emotion:...|> (M4).
- Cast đúng bản YouTube Tập 13 (xem .work/generate_higgs_prod_t13vi.py).
- G11: bản VI đổi số → chữ (vi_cer.vi_numbers) trước khi đọc, giống master YouTube Tập 13.
- Đo CER (vi_cer / en_cer / ja_cer) + F0 trung vị + G9.
- Xuất manifest (id, role, text, pause_after, dur, cer, f0) cho build master.

Dùng:
    /Users/duonganhhai/ai/.venv/bin/python .work/generate_higgs_prod_tk13_all.py --langs vi en ja
"""
import os
import sys
import gc
import json
import time
import wave
import hashlib
import pathlib
import argparse

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import vi_cer
import en_cer
import ja_cer

EP = "t13"

ROLE_MAPS = {
    "vi": {
        # Cast chuẩn YouTube Tập 13 (xem .work/generate_higgs_prod_t13vi.py)
        "H": (ROOT / "assets/voice_ref_voxcpm2/H.wav", ROOT / "assets/voice_ref_voxcpm2/H.txt"),
        "D": (ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.wav", ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.txt"),
        "C": (ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.wav", ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.txt"),
        "N1": (ROOT / "assets/voice_ref_voxcpm2_g9/W6_LOW.wav", ROOT / "assets/voice_ref_voxcpm2_g9/W6_LOW.txt"),
        "N2": (ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.wav", ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.txt"),
    },
    "en": {
        "H": (HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.txt"),
        "D": (HERE / "kaggle_higgs/dataset_voxcpm2_en/D_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/D_EN.txt"),
        "C": (HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.txt"),
        "N1": (HERE / "kaggle_higgs/dataset_voxcpm2_en/N1_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/N1_EN.txt"),
        "N2": (HERE / "kaggle_higgs/dataset_voxcpm2_en/N2_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/N2_EN.txt"),
    },
    "ja": {
        "H": (HERE / "kaggle_higgs/dataset_voxcpm2_ja/H_JA.wav", HERE / "kaggle_higgs/dataset_voxcpm2_ja/H_JA.txt"),
        "D": (HERE / "kaggle_higgs/dataset_voxcpm2_ja/D_JA.wav", HERE / "kaggle_higgs/dataset_voxcpm2_ja/D_JA.txt"),
        "C": (HERE / "kaggle_higgs/dataset_voxcpm2_ja/C_JA.wav", HERE / "kaggle_higgs/dataset_voxcpm2_ja/C_JA.txt"),
        "N1": (HERE / "kaggle_higgs/dataset_voxcpm2_ja/N1_JA.wav", HERE / "kaggle_higgs/dataset_voxcpm2_ja/N1_JA.txt"),
        "N2": (HERE / "kaggle_higgs/dataset_voxcpm2_ja/N2_JA.wav", HERE / "kaggle_higgs/dataset_voxcpm2_ja/N2_JA.txt"),
    },
}

SPEC_FILES = {
    "vi": ROOT / "02_SAN_XUAT/TIKTOK/Tap13/SPEC_AUDIO_CLIP_TAP13.json",
    "en": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_EN/SPEC_AUDIO_CLIP_TAP13.json",
    "ja": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_JA/SPEC_AUDIO_CLIP_TAP13.json",
}

OUT_DIRS = {
    "vi": HERE / "audio_s_tk_t13_vi",
    "en": HERE / "audio_s_tk_t13_en",
    "ja": HERE / "audio_s_tk_t13_ja",
}


def fname(sid):
    ma, k = sid.split("#")
    return f"{ma}_{int(k):02d}.wav"


def raw_fname(sid, role, ref, var):
    ma, k = sid.split("#")
    stem = pathlib.Path(ref).stem
    return f"{ma}_{int(k):02d}_{role}_{stem}_t0.8_v{var}.wav"


def estimate_f0(wav_path):
    try:
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            frames = wf.readframes(wf.getnframes())
            data = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        frame_len = int(sr * 0.04)
        hop_len = int(sr * 0.01)
        f0_list = []
        min_lag = int(sr / 450)
        max_lag = int(sr / 60)
        for i in range(0, len(data) - frame_len, hop_len):
            frame = data[i:i + frame_len]
            if np.std(frame) < 0.01:
                continue
            corr = np.correlate(frame, frame, mode='full')
            corr = corr[len(frame) - 1:]
            if len(corr) <= max_lag:
                continue
            peak_idx = np.argmax(corr[min_lag:max_lag]) + min_lag
            if corr[0] > 0 and corr[peak_idx] / corr[0] > 0.4:
                f0_list.append(sr / peak_idx)
        return float(np.median(f0_list)) if f0_list else 0.0
    except Exception:
        return 0.0


def trim_silence_tail(wav_path, threshold_db=-45.0, min_tail_sec=0.8):
    """M3: cắt đuôi câm < -45 dB dài > 0.8 s, giữ 0.3 s + fade 30 ms."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        frames = wf.readframes(wf.getnframes())
        data = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0

    total_dur = len(data) / sr
    hop = int(sr * 0.02)
    thresh = 10.0 ** (threshold_db / 20.0)

    last_active = len(data)
    for i in range(len(data) - hop, 0, -hop):
        chunk = data[i:i + hop]
        rms = np.sqrt(np.mean(chunk ** 2) + 1e-9)
        if rms >= thresh:
            last_active = i + hop
            break

    tail_dur = (len(data) - last_active) / sr
    if tail_dur > min_tail_sec:
        keep_samples = int(last_active + 0.3 * sr)
        if keep_samples < len(data):
            trimmed = data[:keep_samples].copy()
            fade_len = int(0.03 * sr)
            if len(trimmed) > fade_len:
                trimmed[-fade_len:] *= np.linspace(1.0, 0.0, fade_len)
            int_data = (np.clip(trimmed, -1.0, 1.0) * 32767.0).astype(np.int16)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(int_data.tobytes())
            print(f"      [TRIMMED] Tail {tail_dur:.2f}s -> {len(trimmed)/sr:.2f}s", flush=True)


def spoken_text(text, lang):
    """Lời đọc: bản VI đổi số → chữ (G11); EN/JA giữ nguyên.

    Ngoại lệ 911: `vi_numbers` đổi "911" thành "chín trăm mười một" — sai cách đọc
    số khẩn cấp. Script gốc Tập 13 (2.10#5) viết "ba con số chín một một" ⇒ đọc
    "chín một một" cho đúng; phần chữ trên hình/phụ đề vẫn giữ "911" (G6).
    """
    if lang != "vi":
        return text
    return vi_cer.vi_numbers(text.replace("911", "chín một một"))


def parse_items(spec_data):
    items = []
    clips = spec_data['clips']
    clips_iter = clips.items() if isinstance(clips, dict) else [(c.get('id'), c) for c in clips]
    for cid, clip in clips_iter:
        for l in clip.get('lines', []):
            items.append({
                'id': l.get('code') or l.get('clip_line_id') or l.get('id'),
                'role': l.get('role') or l.get('vai'),
                'clip': cid,
                'text': l['text'],
                'pause_after': l.get('pause_after_s', l.get('pause_after', 0.5)),
                'emotion': l.get('emotion', 'neutral'),
                'speed': l.get('speed_offset', l.get('speed_delta', l.get('speed', -0.02))),
            })
    return items


def compute_cer(asr_text, ref_text, lang):
    # Q3a: PHẢI chuẩn hoá HAI VẾ (số→chữ, kana) trước khi tính CER.
    if lang == "vi":
        return vi_cer.cer_pair(ref_text, asr_text)
    if lang == "en":
        return en_cer.cer_pair(ref_text, asr_text)
    if lang == "ja":
        return ja_cer.cer_pair(ref_text, asr_text)
    return 0.0


def synthesize_language_tts(lang, model):
    print("\n" + "=" * 80)
    print(f"[PHA 1] TTS SYNTHESIS — {lang.upper()}")
    print("=" * 80, flush=True)

    from mlx_audio.audio_io import write as audio_write
    import shutil

    out_dir = OUT_DIRS[lang]
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_out = HERE / "kaggle_higgs" / f"out_higgs_prod_tk13_{lang}"
    raw_out.mkdir(parents=True, exist_ok=True)

    spec_data = json.loads(SPEC_FILES[lang].read_text(encoding="utf-8"))
    items = parse_items(spec_data)
    print(f"Total lines for {lang}: {len(items)}", flush=True)

    print(f"[Step 1/2] Pre-encoding reference voices...", flush=True)
    ref_cache = {}
    for role, (wpath, tpath) in ROLE_MAPS[lang].items():
        t_ref = tpath.read_text(encoding="utf-8").strip()
        t_enc = time.time()
        codes = model.encode_reference_audio(str(wpath))
        ref_cache[role] = (codes, t_ref, wpath.name)
        print(f"  Role {role:2s} -> {wpath.name} encoded in {time.time()-t_enc:.2f}s", flush=True)

    print(f"[Step 2/2] Generating sentence audio (variant 0)...", flush=True)
    for idx, it in enumerate(items):
        sid, role = it["id"], it["role"]
        text = spoken_text(it["text"], lang)
        dst_wav = out_dir / fname(sid)

        if dst_wav.exists() and dst_wav.stat().st_size > 4000:
            print(f"  [{idx+1:02d}/{len(items)}] {sid} ({role}) EXISTS -> skip", flush=True)
            continue

        codes, ref_text, ref_name = ref_cache[role]
        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|0".encode()).hexdigest()[:8], 16)
        print(f"  [{idx+1:02d}/{len(items)}] {sid} ({role}) [seed={seed}]: '{text[:45]}...'", flush=True)
        t_start = time.time()
        res = list(model.generate(
            text=text,
            ref_audio_codes=codes,
            ref_text=ref_text,
            temperature=0.8,
            top_p=0.95,
            seed=seed,
            fade_in_ms=30.0,
            fade_out_ms=15.0,
        ))
        dur_gen = time.time() - t_start
        raw_wav = raw_out / raw_fname(sid, role, ref_name, 0)
        audio_write(str(raw_wav), res[0].audio, 24000)
        trim_silence_tail(raw_wav)
        shutil.copyfile(str(raw_wav), str(dst_wav))
        print(f"      -> {fname(sid)} in {dur_gen:.2f}s", flush=True)


def qc_and_manifest(lang, whisper_model):
    print("\n" + "=" * 80)
    print(f"[PHA 2] QC & MANIFEST — {lang.upper()}")
    print("=" * 80, flush=True)

    out_dir = OUT_DIRS[lang]
    spec_data = json.loads(SPEC_FILES[lang].read_text(encoding="utf-8"))
    items = parse_items(spec_data)

    manifest = []
    for idx, it in enumerate(items):
        sid, role = it["id"], it["role"]
        text = spoken_text(it["text"], lang)
        dst_wav = out_dir / fname(sid)
        if not dst_wav.exists():
            print(f"  WARNING: missing {dst_wav}", flush=True)
            continue
        with wave.open(str(dst_wav), "rb") as wf:
            dur = wf.getnframes() / wf.getframerate()

        segments, _ = whisper_model.transcribe(str(dst_wav), language=lang, beam_size=5)
        asr_text = " ".join([s.text for s in segments]).strip()
        cer = compute_cer(asr_text, text, lang)
        f0 = estimate_f0(dst_wav)
        print(f"  [{idx+1:02d}/{len(items)}] {sid} ({role}): CER={cer*100:5.2f}%, F0={f0:5.1f}Hz", flush=True)

        manifest.append({
            "id": sid, "vai": role, "clip": it["clip"], "file": fname(sid),
            "dur": round(dur, 3), "pause_after": it["pause_after"],
            "emotion": it["emotion"], "speed": it["speed"], "variant": 0,
            "cer": round(cer, 4), "f0": round(f0, 1),
            "text": text, "display": it["text"],
        })

    man_path = out_dir / f"manifest_tk_t13_{lang}.json"
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved manifest: {man_path}", flush=True)

    roles_f0 = {}
    for it in manifest:
        if it["f0"] > 40.0:
            roles_f0.setdefault(it["vai"], []).append(it["f0"])
    med_f0 = {r: float(np.median(v)) for r, v in roles_f0.items() if v}
    g9 = True
    rl = list(med_f0)
    pairs = []
    for i in range(len(rl)):
        for j in range(i + 1, len(rl)):
            st = 12.0 * abs(np.log2(med_f0[rl[i]] / med_f0[rl[j]]))
            pairs.append((rl[i], rl[j], round(st, 2)))
            if st < 4.0:
                g9 = False
    summary = {
        "language": lang, "total_lines": len(manifest),
        "avg_cer": float(np.mean([x["cer"] for x in manifest])) if manifest else 0.0,
        "max_cer": float(np.max([x["cer"] for x in manifest])) if manifest else 0.0,
        "n_cer_over_2pct": sum(1 for x in manifest if x["cer"] > 0.02),
        "f0_medians": med_f0, "g9_pairs_semitones": pairs, "g9_passed": g9,
    }
    (out_dir / f"qc_summary_{lang}.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Summary {lang}: avg CER={summary['avg_cer']*100:.2f}% max={summary['max_cer']*100:.2f}% "
          f"over2%={summary['n_cer_over_2pct']} G9={g9} F0={ {k: round(v,1) for k,v in med_f0.items()} }", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"], choices=["vi", "en", "ja"])
    ap.add_argument("--asr-model", default="small")
    ap.add_argument("--qc-only", action="store_true")
    a = ap.parse_args()

    print("=" * 80)
    print("HIGGS AUDIO V3 — TIKTOK TẬP 13 (6 CLIP × 3 NGÔN NGỮ)")
    print(f"Langs: {a.langs} | ASR: {a.asr_model}")
    print("=" * 80, flush=True)

    if not a.qc_only:
        print("\n[PHA 1] Loading Higgs Audio v3 (MLX)...", flush=True)
        from mlx_audio.tts.utils import load as load_higgs
        t0 = time.time()
        model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
        print(f"Higgs loaded in {time.time()-t0:.2f}s", flush=True)
        for lang in a.langs:
            synthesize_language_tts(lang, model)
        print("\n[CLEANUP] Releasing Higgs (M2)...", flush=True)
        del model
        gc.collect()

    print("\n[PHA 2] Loading Faster-Whisper on CPU...", flush=True)
    from faster_whisper import WhisperModel
    t0 = time.time()
    wm = WhisperModel(a.asr_model, device="cpu", compute_type="int8")
    print(f"Whisper {a.asr_model} loaded in {time.time()-t0:.2f}s", flush=True)
    for lang in a.langs:
        qc_and_manifest(lang, wm)

    print("\n" + "=" * 80)
    print("DONE — TTS + QC hoàn tất. Bước tiếp: .work/qc_tk13_sentences.py --fix, rồi build master.")
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
