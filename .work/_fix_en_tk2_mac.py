#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh 2 cau thieu TK2.01#10 (C) va TK2.01#11 (H) cho Tap04_EN bang MLX Higgs Audio v3,
sau do chen vao Tap04_EN/TK2_master_audio.mp3 (co sao luu vao .work/_cu/).
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FF = "ffmpeg"
SR = 48000

D = ROOT / "02_SAN_XUAT" / "TIKTOK" / "Tap04_EN"
MASTER = D / "TK2_master_audio.mp3"
OUT_DIR = HERE / "audio_s_tk_t04_en"
BACKUP_DIR = HERE / "_cu"

REFS = {
    "C": (HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/C_EN.txt"),
    "H": (HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.wav", HERE / "kaggle_higgs/dataset_voxcpm2_en/H_EN.txt"),
}

LINES = [
    ("TK2.01#10", "C", 'Through the lens of criminal psychology, Charles Cullen exhibited classic hallmarks of psychological "Objectification" and severe dehumanization.'),
    ("TK2.01#11", "H", "Episode four of Amber Eyes. Watch the full documentary via the bio link."),
]

SPEECH_END = 56.14
TAIL_MIN = 58.0
SPEECH_WIN = (48.0, 56.0)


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


def generate_two_lines():
    from mlx_audio.tts.utils import load as load_higgs
    import mlx.core as mx

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("[1/3] Loading Higgs Audio v3 on MLX...", flush=True)
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")

    out_wavs = []
    for sid, role, text in LINES:
        ref_wav, ref_txt = REFS[role]
        ref_text = ref_txt.read_text(encoding="utf-8").strip()
        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_wav.name}|0.8|0".encode()).hexdigest()[:8], 16)
        mx.random.seed(seed)
        print(f"  Generating {sid} ({role}): {text[:50]}...", flush=True)
        res = list(model.generate(
            text=text,
            ref_audio=str(ref_wav),
            ref_text=ref_text,
            temperature=0.8,
            top_p=0.95,
            max_tokens=2048,
        ))
        ma, k = sid.split("#")
        dst = OUT_DIR / f"{ma}_{int(k):02d}.wav"
        aud = np.asarray(res[0].audio, dtype=np.float32).squeeze()
        aud_i16 = np.clip(aud * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(str(dst), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(24000)
            wf.writeframes(aud_i16.tobytes())
        trim_silence_tail(dst)
        out_wavs.append(dst)
        print(f"    -> Saved {dst.name}", flush=True)
    return out_wavs


def decode(path, ch=2, sr=SR):
    cmd = [FF, "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", str(ch), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    return a if ch == 1 else a.reshape(-1, ch)


def rms(x):
    x = np.asarray(x, dtype=np.float64)
    return float(np.sqrt(np.mean(x * x) + 1e-20))


def splice_master(wav10, wav11):
    print("[2/3] Splicing into TK2_master_audio.mp3...", flush=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    bak = BACKUP_DIR / "TK2_master_audio_tap04_en.mp3.bak"
    if not bak.exists():
        shutil.copy2(MASTER, bak)
        print(f"  Backed up original to {bak}", flush=True)

    master = decode(MASTER, ch=2)
    bgm_seg = master[int(TAIL_MIN * SR):]
    bgm_rms = rms(bgm_seg)
    sp_rms = rms(master[int(SPEECH_WIN[0] * SR):int(SPEECH_WIN[1] * SR)])
    target_voice_rms = float(np.sqrt(max(sp_rms ** 2 - bgm_rms ** 2, 1e-6)))

    w10 = decode(wav10, ch=1)
    w11 = decode(wav11, ch=1)
    w10 = w10 * (target_voice_rms / rms(w10))
    w11 = w11 * (target_voice_rms / rms(w11))

    # Build voice track starting at SPEECH_END + 0.7s
    pos10 = int((SPEECH_END + 0.7) * SR)
    pos11 = pos10 + len(w10) + int(0.7 * SR)
    end_pos = pos11 + len(w11) + int(1.2 * SR)

    if end_pos > len(master):
        need = end_pos - len(master)
        reps = (need // len(bgm_seg)) + 1
        extra = np.tile(bgm_seg, (reps, 1))[:need]
        master = np.vstack([master, extra])

    # Duck BGM slightly during new speech (-6 dB) and mix
    duck = np.ones(len(master), dtype=np.float32)
    fade = int(0.15 * SR)
    for s, e in [(pos10, pos10 + len(w10)), (pos11, pos11 + len(w11))]:
        duck[s:e] = 0.5
        if s >= fade:
            duck[s - fade:s] = np.linspace(1.0, 0.5, fade)
        if e + fade <= len(duck):
            duck[e:e + fade] = np.linspace(0.5, 1.0, fade)

    out = master * duck[:, None]
    out[pos10:pos10 + len(w10), 0] += w10
    out[pos10:pos10 + len(w10), 1] += w10
    out[pos11:pos11 + len(w11), 0] += w11
    out[pos11:pos11 + len(w11), 1] += w11

    tmp_wav = HERE / "_tmp_tk2_en_spliced.wav"
    out_i16 = np.clip(out * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(tmp_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(out_i16.tobytes())

    # 2-pass loudnorm I=-16:TP=-1.5:LRA=11
    p1 = subprocess.run([
        FF, "-v", "error", "-i", str(tmp_wav),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    jtxt = p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1]
    m = json.loads(jtxt)
    af = (
        f"loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:"
        f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
        f"offset={m['target_offset']}"
    )
    subprocess.run([
        FF, "-y", "-v", "error", "-i", str(tmp_wav),
        "-af", af, "-c:a", "libmp3lame", "-b:a", "192k", str(MASTER)
    ], check=True)
    tmp_wav.unlink(missing_ok=True)
    print(f"[3/3] Updated {MASTER} (total {len(out)/SR:.2f}s)", flush=True)


if __name__ == "__main__":
    w10, w11 = generate_two_lines()
    splice_master(w10, w11)
