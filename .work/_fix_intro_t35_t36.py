# -*- coding: utf-8 -*-
"""Vá intro (0–22,41 s) Tập 35/36 VI/EN/JA: build_audio3 cũ coi silence_cue=None là
marker INTRO => music box bị xoá. Không còn audio từng câu => ghép intro Tập 34 cùng
ngôn ngữ (cùng music box + drone + nền), crossfade 22,20–22,41 s. Sao lưu ở .work/_cu/."""
import subprocess, shutil, sys, numpy as np, imageio_ffmpeg
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000
R = Path(__file__).resolve().parents[1]; P = R / "02_SAN_XUAT/Ho_So_Toi_Pham"
BK = R / ".work/_cu/intro_fix_t35_t36_20261211"; BK.mkdir(parents=True, exist_ok=True)
A, B = 22.20, 22.41

def dec(p):
    b = subprocess.run([FF, "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()

def splice(x, donor):
    i, j = int(A * SR), int(B * SR)
    w = np.linspace(1, 0, j - i, dtype=np.float32)[:, None]
    y = x.copy()
    y[:i] = donor[:i]
    y[i:j] = donor[i:j] * w + x[i:j] * (1 - w)
    return y

def pcm(y):
    return subprocess.Popen  # placeholder

for ep in ("35", "36"):
    for suf in ("", "_EN", "_JA"):
        d = P / f"Tap{ep}{suf}/xuat_ban"; name = f"Tap{ep}{suf}_master"
        donor = dec(P / f"Tap34{suf}/xuat_ban/Tap34{suf}_master.mp3")
        for ext in (".mp3", ".mp4"):
            f = d / (name + ext)
            if not f.exists():
                continue
            bk = BK / f.name
            if not bk.exists():
                shutil.copy2(f, bk)
            x = dec(bk)
            y = splice(x, donor)
            raw = BK / f"_tmp_{name}.f32"; y.tofile(raw)
            inp = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(raw)]
            if ext == ".mp3":
                cmd = [FF, "-y", "-v", "error", *inp, "-c:a", "libmp3lame", "-b:a", "192k", str(f)]
            else:
                cmd = [FF, "-y", "-v", "error", "-i", str(bk), *inp, "-map", "0:v", "-map", "1:a",
                       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(f)]
            subprocess.run(cmd, check=True); raw.unlink()
            print("vá", f.relative_to(R), f"{len(x)/SR:.2f}s")
