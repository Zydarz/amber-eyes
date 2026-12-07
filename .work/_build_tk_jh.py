#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dung 8 clip TikTok TIN NONG JENSEN HUANG (VI/EN/JA) - 9:16, KHONG CHU tren hinh (Q5/H26), CO LOGO (H29).

Nguon:
  - giong:  02_SAN_XUAT/BayTamLyVaHanhVi/TikTok/TinNong_JensenHuang/<lang>/wavs/TKn.01_i.wav (+0,35 s nghi / cau)
  - bang shot: 02_SAN_XUAT/TIKTOK/TinNong_JensenHuang/Bang_Shot_Anh_Clip_JensenHuang.md (shot <-> anh, H28)
  - anh: assets/bg/jhtk_*.png (1080x1920)
Ra (moi ngon ngu): <lang>/TKn_voice_stem.mp3, TKn_master_audio.mp3, TKn_timeline.json, TKn_video.mp4

Dung: py -3 .work/_build_tk_jh.py <vi|en|ja> [audio|video|all] [TK1 TK2 ...]

Thu muc output: AE_TK_JH_OUT (mac dinh 02_SAN_XUAT/BayTamLyVaHanhVi/TikTok/TinNong_JensenHuang).
Vi du ghi vao thu muc TikTok chuan cua kenh:
  $env:AE_TK_JH_OUT='02_SAN_XUAT/TIKTOK/TinNong_JensenHuang'
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import wave

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
FP = FF.replace("ffmpeg.exe", "ffprobe.exe")
OUT = pathlib.Path(os.environ.get("AE_TK_JH_OUT") or
                   (ROOT / "02_SAN_XUAT" / "BayTamLyVaHanhVi" / "TikTok" / "TinNong_JensenHuang"))
SHOTMD = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang" / "Bang_Shot_Anh_Clip_JensenHuang.md"
BGM_FILE = ROOT / "assets" / "bgm" / "bgm_ambient_deep.mp3"   # MiniMax, khong phai YouTube Audio Library
SR = 48000
GAP = 0.35          # nghi giua cau - dung bang mp3 giong ban giao
TAIL = 1.2          # duoi BGM sau cau cuoi
BG_SPEAK_DB, BG_PAUSE_DB, AMB_DB, FADE_S = -24.0, -16.0, -42.0, 0.8
LOUD_I, LOUD_TP, LOUD_LRA = -16.0, -1.5, 11.0
VOICE_PEAK_DB, RAW_PEAK_DB = -6.0, -3.0
W, H, FPS, PAD = 1080, 1920, 30, 1.12
WM_SIZE, WM_POS = 96, (684, 60)   # H29: goc tren-phai trong safe zone 9:16
WM_FILE = ROOT / "assets" / "brand" / "watermark.png"
CAMS = ["push", "pull", "pan", "push", "pull", "still"]


def db(x):
    return 20 * np.log10(max(float(np.max(np.abs(x))), 1e-12))


def read_audio(path, sr=SR):
    p = subprocess.run([FF, "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def dur(path):
    return float(subprocess.check_output([FP, "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(path)]).decode().strip())


def parse_shots():
    """-> {clip: [(bg, [cau_idx...])]} theo thu tu dong bang."""
    res = {}
    for ln in SHOTMD.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*`(TK\d)\.01#(\d+)(?:\.\.TK\d\.01#(\d+))?`\s*\|\s*\w+\s*\|\s*[\d.]+\s*\|\s*`([^`]+)`", ln)
        if not m:
            continue
        clip, a, b, bg = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
        res.setdefault(clip, []).append((bg, list(range(a, b + 1))))
    return res


def sentence_files(lang, clip):
    k = clip[2:]
    fs = sorted((OUT / lang / "wavs").glob(f"TK{k}.01_*.wav"), key=lambda p: int(re.search(r"_(\d+)\.wav", p.name).group(1)))
    return fs


def timeline(lang, clip):
    t, tl = 0.0, []
    for i, f in enumerate(sentence_files(lang, clip), 1):
        w = wave.open(str(f))
        d = w.getnframes() / w.getframerate()
        tl.append({"id": f"{clip}.01#{i}", "idx": i, "start": round(t, 3), "end": round(t + d, 3), "dur": round(d, 3)})
        t += d + GAP
    return tl


def build_audio(lang, clip):
    d = OUT / lang
    U = lang.upper()
    tl = timeline(lang, clip)
    voice_end = tl[-1]["end"]
    total = voice_end + TAIL
    N = int(round(total * SR))
    voice = np.zeros(N, dtype=np.float32)
    for f, s in zip(sentence_files(lang, clip), tl):
        a = read_audio(f)
        o = int(round(s["start"] * SR))
        voice[o:o + len(a)] = a[:max(0, N - o)]
    # voice stem (khong BGM) - H31
    stem = d / f"{clip}_voice_stem.mp3"
    raw_stem = d / f"_{clip}_stem.wav"
    write_wav(raw_stem, voice * (0.9 / max(1e-9, float(np.max(np.abs(voice))))))
    subprocess.run([FF, "-y", "-v", "error", "-i", str(raw_stem), "-ac", "1", "-b:a", "192k", str(stem)], check=True)
    raw_stem.unlink()
    vp = float(np.max(np.abs(voice)))
    voice = voice * (10 ** (VOICE_PEAK_DB / 20.0) / vp)
    bgm = read_audio(BGM_FILE)
    bgm = np.tile(bgm, int(np.ceil(N / len(bgm))) + 1)[:N].copy()
    env = np.abs(voice)
    hop = int(0.05 * SR)
    for i in range(0, len(env), hop):
        env[i:i + hop] = np.mean(env[i:i + hop])
    speaking = env > 0.015
    gain = np.where(speaking, 10 ** (BG_SPEAK_DB / 20.0), 10 ** (BG_PAUSE_DB / 20.0)).astype(np.float32)
    sw = int(0.2 * SR)
    gain = np.convolve(gain, np.ones(sw) / sw, mode="same")[:N]
    ducked = bgm * gain
    rng = np.random.RandomState(42)
    noise = rng.normal(0, 1, N).astype(np.float32)
    amb = np.convolve(noise, np.ones(50) / 50.0, mode="same")
    amb = amb / (np.max(np.abs(amb)) + 1e-9) * (10 ** (AMB_DB / 20.0))
    fl = int(FADE_S * SR)
    fade = np.linspace(1.0, 0.05, fl)
    ducked[-fl:] *= fade
    amb[-fl:] *= fade
    raw = voice + ducked * 0.9 + amb
    rp = float(np.max(np.abs(raw)))
    if rp > 10 ** (RAW_PEAK_DB / 20.0):
        raw = raw * (10 ** (RAW_PEAK_DB / 20.0) / rp)
    raw_wav = d / f"_{clip}_raw.wav"
    write_wav(raw_wav, raw)
    p1 = subprocess.run([FF, "-y", "-i", str(raw_wav), "-af", f"loudnorm=I={LOUD_I}:TP={LOUD_TP}:LRA={LOUD_LRA}:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True, check=True)
    st = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
    filt = (f"loudnorm=I={LOUD_I}:TP={LOUD_TP}:LRA={LOUD_LRA}:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
            f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    wav = d / f"_{clip}_master.wav"
    mp3 = d / f"{clip}_master_audio.mp3"
    subprocess.run([FF, "-y", "-v", "error", "-i", str(raw_wav), "-af", filt, "-ar", str(SR), "-ac", "2", str(wav)], check=True)
    subprocess.run([FF, "-y", "-v", "error", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "256k", str(mp3)], check=True)
    raw_wav.unlink()
    # giu ban WAV master (dong bo Tap06_EN: master_audio_TK*.wav) - dung cho QC, khong phai file renderer doc
    keep_wav = d / f"{clip}_master_audio.wav"
    wav.replace(keep_wav)
    wav = keep_wav
    (d / f"{clip}_timeline.json").write_text(json.dumps({"clip": clip, "lang": lang, "total": dur(mp3), "voice_end": voice_end,
                                                       "gap": GAP, "sentences": tl}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[{U} {clip}] audio {dur(mp3):.2f}s ({len(tl)} cau)", flush=True)


def write_wav(path, samples):
    ints = (np.clip(samples, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(ints.tobytes())


def camera_box(cam, p, W0, H0):
    z = {"push": 1.0 + 0.05 * p, "pull": 1.05 - 0.05 * p, "pan": 1.03, "still": 1.0}.get(cam, 1.0)
    cw, ch = W0 / z, H0 / z
    ox = (W0 - cw) / 2 + ((-60 + 120 * p) if cam == "pan" else 0)
    oy = (H0 - ch) / 2
    return (max(0.0, min(ox, W0 - cw)), max(0.0, min(oy, H0 - ch)), max(0.0, min(ox, W0 - cw)) + cw, max(0.0, min(oy, H0 - ch)) + ch)


def build_video(lang, clip):
    d = OUT / lang
    U = lang.upper()
    tl = json.loads((d / f"{clip}_timeline.json").read_text(encoding="utf-8"))
    audio = d / f"{clip}_master_audio.mp3"
    total = dur(audio)
    starts = {s["idx"]: s["start"] for s in tl["sentences"]}
    n = len(starts)
    shots = parse_shots()[clip]
    covered = [i for _, ids in shots for i in ids]
    if covered != list(range(1, n + 1)):
        raise SystemExit(f"{clip}: bang shot khong phu dung thu tu cau ({covered} vs 1..{n})")
    # gop cac shot LIEN TIEP cung anh thanh 1 doan camera lien mach
    segs = []
    for bg, ids in shots:
        if segs and segs[-1]["bg"] == bg:
            segs[-1]["ids"] += ids
        else:
            segs.append({"bg": bg, "ids": list(ids)})
    for k, s in enumerate(segs):
        s["s0"] = 0.0 if k == 0 else starts[s["ids"][0]]
    for k, s in enumerate(segs):
        s["s1"] = total if k == len(segs) - 1 else starts[segs[k + 1]["ids"][0]]
        s["cam"] = CAMS[k % len(CAMS)]
    bgs = {}
    for s in segs:
        if s["bg"] not in bgs:
            p = ROOT / "assets" / "bg" / (s["bg"] + ".png")
            if not p.exists():
                raise SystemExit("THIEU NEN " + str(p))
            bgs[s["bg"]] = Image.open(p).convert("RGB").resize((int(W * PAD), int(H * PAD)), Image.LANCZOS)
    wm = Image.open(WM_FILE).convert("RGBA").resize((WM_SIZE, WM_SIZE), Image.LANCZOS)
    out = d / f"{clip}_video.mp4"
    nfr = int(round(total * FPS))
    cmd = [FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libopenh264", "-b:v", "6000k", "-maxrate", "9000k",
           "-bufsize", "12000k", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-t", f"{total:.3f}", "-movflags", "+faststart", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    si = 0
    for fi in range(nfr):
        t = fi / FPS
        while si + 1 < len(segs) and t >= segs[si + 1]["s0"]:
            si += 1
        s = segs[si]
        p = max(0.0, min(1.0, (t - s["s0"]) / max(1e-6, s["s1"] - s["s0"])))
        im = bgs[s["bg"]]
        fr = im.resize((W, H), Image.BILINEAR, box=camera_box(s["cam"], p, im.width, im.height)).convert("RGBA")
        fr.alpha_composite(wm, WM_POS)
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    if pr.returncode != 0:
        raise SystemExit(f"FFmpeg loi {clip} ({pr.returncode})")
    (d / f"{clip}_shots.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[{U} {clip}] video {dur(out):.2f}s audio {total:.2f}s {len(segs)} doan {len(bgs)} nen", flush=True)


if __name__ == "__main__":
    lang = sys.argv[1].lower()
    stage = sys.argv[2] if len(sys.argv) > 2 else "all"
    clips = sys.argv[3:] or [f"TK{i}" for i in range(1, 9)]
    for c in clips:
        if stage in ("audio", "all"):
            build_audio(lang, c)
        if stage in ("video", "all"):
            build_video(lang, c)
