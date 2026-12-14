# -*- coding: utf-8 -*-
"""Ghép tiếng Tập 44: mp3 master -> audio_master*_t44.wav (giải mã, bỏ padding) -> package.mux().
Chỉ gọi mux(), KHÔNG sinh lại mô tả/thumbnail (T15).  AE_EP=44 AE_LANG=vi|en|ja py -3 .work/_mux_t44.py"""
import subprocess, sys
sys.path.insert(0, ".work")
import edition as ED, package as P
mp3 = ED.EP_DIR / "xuat_ban" / (ED.MASTER + ".mp3")
wav = ED.w("audio_master.wav")
if not wav.exists():
    subprocess.run([str(P.FF), "-y", "-v", "error", "-i", str(mp3), "-c:a", "pcm_s16le", str(wav)], check=True)
print("mux_af:", ED.EP.get("mux_af"))
print("mux ->", P.mux())
