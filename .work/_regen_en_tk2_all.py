#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh lai toan bo 11 cau cua TK2 (Tap04_EN) bang Higgs Audio v3 tren Mac MLX."""
import hashlib
import json
import pathlib
import subprocess
import wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SPEC = ROOT / "02_SAN_XUAT/TIKTOK/Tap04_EN/SPEC_AUDIO_CLIP_TAP04.json"
OUT_DIR = HERE / "audio_s_tk_t04_en"

REFS = {
    "H": (HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.txt"),
    "D": (HERE / "kaggle_higgs/dataset_voxcpm2_en/D_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/D_EN.txt"),
    "C": (HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.txt"),
    "N1": (ROOT / "assets/voice_ref_voxcpm2_en/W6_LOW_EN.wav", ROOT / "assets/voice_ref_voxcpm2_en/W6_LOW_EN.txt"),
    "N2": (ROOT / "assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_EN.wav", ROOT / "assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_EN.txt"),
}


def trim_silence_tail(wav_path, min_sil_s=0.8, thresh_db=-45.0):
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        nch = wf.getnchannels()
        sw = wf.getsampwidth()
        frames = wf.readframes(wf.getnframes())
    a = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        a = a.reshape(-1, nch).mean(axis=1)
    thresh = 10.0 ** (thresh_db / 20.0)
    win = int(sr * 0.05)
    last_active = len(a)
    for i in range(len(a) - win, -1, -win):
        if np.sqrt(np.mean(a[i:i + win] ** 2)) > thresh:
            last_active = min(len(a), i + win + int(sr * 0.15))
            break
    if len(a) - last_active >= int(sr * min_sil_s):
        raw = np.frombuffer(frames, dtype=np.int16)
        if nch > 1:
            raw = raw.reshape(-1, nch)[:last_active].reshape(-1)
        else:
            raw = raw[:last_active]
        with wave.open(str(wav_path), "wb") as wf:
            wf.setnchannels(nch)
            wf.setsampwidth(sw)
            wf.setframerate(sr)
            wf.writeframes(raw.tobytes())


def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    clips = spec["clips"]
    tk2 = clips["TK2"] if isinstance(clips, dict) else [c for c in clips if c.get("clip_id") == "TK2" or c.get("id") == "TK2"][0]
    lines = tk2.get("lines") or tk2.get("sentences") or tk2.get("items")

    from mlx_audio.tts.utils import load as load_higgs
    import mlx.core as mx

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[1/2] Loading Higgs Audio v3 on MLX ({len(lines)} lines for TK2)...", flush=True)
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")

    for idx, item in enumerate(lines, 1):
        sid = item["clip_line_id"]
        role = item["role"]
        text = item["text"]
        ref_wav, ref_txt = REFS[role]
        ref_text = ref_txt.read_text(encoding="utf-8").strip()

        ma, k = sid.split("#")
        dst_wav = OUT_DIR / f"{ma}_{int(k):02d}.wav"
        dst_mp3 = OUT_DIR / f"{ma}_{int(k):02d}.mp3"
        if dst_wav.exists() and dst_mp3.exists():
            print(f"  [{idx:02d}/{len(lines)}] {sid} ({role}): already exists, skip", flush=True)
            continue

        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_wav.name}|0.8|0".encode()).hexdigest()[:8], 16)
        mx.random.seed(seed)
        print(f"  [{idx:02d}/{len(lines)}] {sid} ({role}): {text[:50]}...", flush=True)
        res = list(model.generate(
            text=text,
            ref_audio=str(ref_wav),
            ref_text=ref_text,
            temperature=0.8,
            top_p=0.95,
            max_tokens=2048,
        ))
        aud = np.asarray(res[0].audio, dtype=np.float32).squeeze()
        aud_i16 = np.clip(aud * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(str(dst_wav), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(24000)
            wf.writeframes(aud_i16.tobytes())
        trim_silence_tail(dst_wav)
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(dst_wav),
            "-c:a", "libmp3lame", "-b:a", "192k", str(dst_mp3)
        ], check=True)
        print(f"      -> {dst_wav.name} & {dst_mp3.name}", flush=True)

    print("[2/2] Done all 11 lines of TK2!", flush=True)


if __name__ == "__main__":
    main()
