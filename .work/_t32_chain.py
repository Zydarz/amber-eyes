#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuỗi dựng video Tập 32 cho 1 ngôn ngữ (VI/EN/JA).

    py -3 .work/_t32_chain.py vi

Các bước (theo AGENTS.md bước 7–10):
  7  bảng shot  = map_shot_anh --shots 32 --lang L  + vá thẻ kết (H12)
     cổng: map_shot_anh --check 32 · qc_bg_mapping 32 · qc_bg_usage
  H24 stems giả (make_pseudo_stems) + cổng qc_wave_gate
  10 phụ đề (subtitles.py) + ảnh tĩnh (build_video3 --stills all)
  9  dựng hình (build_video3 --workers 6)
  10 ghép (package.py --mux) + đo lại file mp4
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FF = WORK / "ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
FP = WORK / "ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def run(tag, cmd, env=None, check=True, cwd=ROOT):
    e = os.environ.copy()
    e.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
    e.update(env or {})
    t0 = time.time()
    print(f"▶ {tag}: {' '.join(str(c) for c in cmd)}", flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=str(cwd), env=e,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    tail = "\n".join(out.strip().splitlines()[-25:])
    print(f"■ {tag}: mã {r.returncode} · {time.time()-t0:.0f}s", flush=True)
    if tail:
        print("   " + tail.replace("\n", "\n   "), flush=True)
    if check and r.returncode != 0:
        raise SystemExit(f"{tag} THẤT BẠI (mã {r.returncode})")
    return r


def main():
    lang = sys.argv[1]
    workers = sys.argv[2] if len(sys.argv) > 2 else "6"
    suf = SUF[lang]
    env = {"AE_EP": "32", "AE_LANG": lang}
    py = sys.executable
    out_dir = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}"
    mp3 = out_dir / f"xuat_ban/Tap32{suf}_master.mp3"
    wav = WORK / f"audio_master{suf}_t32.wav"
    picture = WORK / f"video3{suf}_t32/picture.mp4"
    master = out_dir / f"xuat_ban/Tap32{suf}_master.mp4"

    # ---- 7. bảng shot
    run("map_shot_anh --shots", [py, WORK / "map_shot_anh.py", "--shots", "32", "--lang", lang], env)
    run("vá thẻ kết", [py, WORK / "_t32_fix_endcard.py", lang], env)
    run("CỔNG map_shot_anh --check", [py, WORK / "map_shot_anh.py", "--check", "32"], env)
    run("CỔNG qc_bg_mapping", [py, WORK / "qc_bg_mapping.py", "32"], env)
    run("CỔNG qc_bg_usage", [py, WORK / "qc_bg_usage.py"], env)

    # ---- H24: stems giả + cổng sóng
    run("stems giả", [py, WORK / "make_pseudo_stems.py"], env)
    run("CỔNG H24 qc_wave_gate", [py, WORK / "qc_wave_gate.py"], env)

    # ---- 10. phụ đề
    run("phụ đề .srt", [py, WORK / "subtitles.py"], env)

    # ---- 8. ảnh tĩnh
    run("ảnh tĩnh", [py, WORK / "build_video3.py", "--stills", "all"], env)

    # ---- 9. dựng hình
    run("dựng hình", [py, WORK / "build_video3.py", "--workers", workers], env)

    # ---- wav cho package.py (giải mã mp3, không mất chất lượng)
    run("mp3 -> wav", [FF, "-y", "-v", "error", "-i", mp3, "-ac", "2", "-ar", "48000",
                       "-c:a", "pcm_s16le", wav], env)

    # ---- 10. ghép + đo
    run("package --mux", [py, WORK / "package.py", "--mux"], env)
    run("đo mp4", [FP, "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,sample_rate,channels",
                   "-of", "default=nw=1", master], env, check=False)
    print("HOÀN TẤT", lang, "->", master)


if __name__ == "__main__":
    main()
