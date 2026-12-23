# -*- coding: utf-8 -*-
"""DO: muc BGM trong master TikTok khi liet ke — TK13 (1 lan duck) vs TK14 (2 lan duck).

build_master_tk14.py:
    bgm = bgm * gain          # lan 1
    mix = voice + bgm * gain + amb   # lan 2  -> gain bi ap 2 lan

build_tiktok_master_audio_tk13.py:
    bgm *= gain
    mix  = (voice + bgm + amb)

Do lai bang chinh audio giong doc cua TK14 (co san) de ra so do thuc.
"""
import pathlib
import subprocess
import sys
import wave

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import imageio_ffmpeg

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[0]
FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 48000
VOICE = HERE / "kaggle_voxcpm/tk14/out_tk14/out/vi_ultimate"
SPEC = ROOT / "02_SAN_XUAT/TIKTOK/Tap14/SPEC_AUDIO_CLIP_TAP14.json"
BGM = ROOT / "assets/bgm/bgm_cello_sad.mp3"


def read_audio(path, sr=SR):
    cmd = [FF, "-y", "-i", str(path), "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def rms_db(x):
    r = float(np.sqrt(np.mean(x ** 2) + 1e-20))
    return 20 * np.log10(r + 1e-12)


def main():
    import json
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    clip = spec["clips"]["TK1"]
    segs = []
    for ln in clip["lines"]:
        code = ln.get("id") or ln.get("code")
        ma, k = code.split("#")
        w = VOICE / f"{ma.replace('.', '_')}_{int(k):02d}.wav"
        s = read_audio(w)
        pa = float(ln.get("pause_after_s", 0.5))
        segs.append((s, int(pa * SR)))
    n = sum(len(s) + p for s, p in segs)
    voice = np.zeros(n, dtype=np.float32)
    cur = 0
    for s, p in segs:
        voice[cur:cur + len(s)] = s
        cur += len(s) + p

    bgm = read_audio(BGM)
    if len(bgm) < n:
        bgm = np.tile(bgm, int(np.ceil(n / len(bgm))))
    bgm = bgm[:n].copy()
    print(f"BGM goc: rms {rms_db(bgm):.1f} dBFS · peak {20*np.log10(np.max(np.abs(bgm))):.1f} dBFS")
    print(f"GIONG   : rms {rms_db(voice):.1f} dBFS · peak {20*np.log10(np.max(np.abs(voice))):.1f} dBFS")

    env = np.abs(voice)
    hop = int(0.05 * SR)
    speaking = np.zeros(n, dtype=bool)
    for i in range(0, n - hop, hop):
        speaking[i:i + hop] = env[i:i + hop].mean() > 0.015
    gain = np.where(speaking, 10 ** (-24.0 / 20.0), 10 ** (-16.0 / 20.0)).astype(np.float32)
    fade = int(0.1 * SR)
    gain = np.convolve(gain, np.ones(fade) / fade, mode="same")

    def report(tag, bgm_comp):
        sp = speaking[:len(bgm_comp)]
        spk = bgm_comp[sp]
        pau = bgm_comp[~sp]
        print(f"\n[{tag}]")
        print(f"  BGM khi NOI   : rms {rms_db(spk):7.1f} dBFS   "
              f"(cach giong {rms_db(spk) - rms_db(voice[sp]):6.1f} dB)")
        print(f"  BGM khi IM LANG: rms {rms_db(pau):7.1f} dBFS")

    report("TK13 / dung 1 lan duck (bgm*gain)", bgm * gain)
    report("TK14 / 2 lan duck (bgm*gain*gain)", bgm * gain * gain)


if __name__ == "__main__":
    main()
