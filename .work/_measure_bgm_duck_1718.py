# -*- coding: utf-8 -*-
"""DO muc BGM duoi giong tren master TikTok Tap 17/18 (cung phuong phap voi _measure_bgm_duck.py).

Moi clip: dung lai dung thuoc cua build_master.py (voice tu file wav goc + gain duck
+ ambience) de do rms cua BGM khi NOI. Ket qua so voi moc TK13 (-37,7 dBFS, 1 lan duck).
"""
import json
import pathlib
import subprocess
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 48000


def read_audio(path, sr=SR, atempo=None):
    cmd = [FF, "-y", "-i", str(path)]
    if atempo:
        cmd += ["-filter:a", f"atempo={atempo:.4f}"]
    cmd += ["-ar", str(sr), "-ac", "1", "-f", "f32le", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def rms_db(x):
    if len(x) == 0:
        return -99.0
    return 20 * np.log10(float(np.sqrt(np.mean(x ** 2) + 1e-20)) + 1e-12)


def build_voice(ep, lang, clip, spec, vdir):
    segs = []
    dur = 0.0
    for ln in spec["clips"][clip]["lines"]:
        code = ln.get("id") or ln.get("code")
        ma, k = code.split("#")
        w = vdir / f"{ma.replace('.', '_')}_{int(k):02d}.wav"
        pa = float(ln.get("pause_after_s", ln.get("pause_after", 0.5)) or 0.0)
        with wave.open(str(w), "rb") as ww:
            dur += ww.getnframes() / ww.getframerate() + pa
        segs.append((w, pa))
    atempo = max(0.93, dur / 46.0) if dur < 46.0 else None
    n = 0
    out = []
    for w, pa in segs:
        s = read_audio(w, atempo=atempo)
        out.append((s, int(pa * SR)))
        n += len(s) + int(pa * SR)
    voice = np.zeros(n, dtype=np.float32)
    cur = 0
    for s, p in out:
        voice[cur:cur + len(s)] = s
        cur += len(s) + p
    return voice, atempo


def main():
    for ep in (17, 18):
        tl_p = TK / ("ep%d/master_timeline.json" % ep)
        if not tl_p.exists():
            print("thieu", tl_p)
            continue
        tl = json.loads(tl_p.read_text(encoding="utf-8"))
        spec_path = (ROOT / "02_SAN_XUAT" / "TIKTOK" / ("Tap%02d" % ep) /
                     ("SPEC_AUDIO_CLIP_TAP%02d.json" % ep))
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        vdir = TK / ("ep%d/out/out/vi_ultimate" % ep)
        rows = {r["clip"]: r for r in tl.get("vi", [])}
        print(f"\n=== TAP {ep} (nguon giong VI) ===")
        for clip, r in rows.items():
            voice, atempo = build_voice(ep, "vi", clip, spec, vdir)
            bgm = read_audio(ROOT / "assets/bgm" / r["bgm"])
            n = len(voice)
            if len(bgm) < n:
                bgm = np.tile(bgm, int(np.ceil(n / len(bgm))))
            bgm = bgm[:n].copy()
            env = np.abs(voice)
            hop = int(0.05 * SR)
            speaking = np.zeros(n, dtype=bool)
            for i in range(0, n - hop, hop):
                speaking[i:i + hop] = env[i:i + hop].mean() > 0.015
            gain = np.where(speaking, 10 ** (-24.0 / 20.0), 10 ** (-16.0 / 20.0)).astype(np.float32)
            fade = int(0.1 * SR)
            gain = np.convolve(gain, np.ones(fade) / fade, mode="same")
            ducked = bgm * gain
            spk = ducked[speaking]
            vspk = voice[speaking]
            print(f"  {clip}: BGM khi noi {rms_db(spk):7.1f} dBFS | giong {rms_db(vspk):7.1f} dBFS | "
                  f"lech {rms_db(spk) - rms_db(vspk):6.1f} dB | BGM={r['bgm']}"
                  + (f" | atempo={atempo:.3f}" if atempo else ""))


if __name__ == "__main__":
    main()
