#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo file master Tập 32 sau khi ghép: thời lượng, giải mã, LUFS, đỉnh, phụ đề, khung hình."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
FP = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def probe(p):
    r = subprocess.run([str(FP), "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,nb_frames",
                        "-of", "json", str(p)], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout)


def decode_errors(p):
    r = subprocess.run([str(FF), "-v", "error", "-i", str(p), "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [l for l in (r.stderr or "").splitlines() if l.strip()]


def loudness(p):
    r = subprocess.run([str(FF), "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    i = r.rfind("Integrated loudness:")
    I = float(re.search(r"I:\s*(-?[\d.]+)", r[i:]).group(1)) if i >= 0 else None
    LRA = float(re.search(r"LRA:\s*(-?[\d.]+)", r[i:]).group(1)) if i >= 0 else None
    pk = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", r)
    return I, LRA, float(pk[-1]) if pk else None


def main():
    for lang in (sys.argv[1:] or ["vi", "en", "ja"]):
        suf = SUF[lang]
        d = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap32{suf}/xuat_ban"
        mp4 = d / f"Tap32{suf}_master.mp4"
        mp3 = d / f"Tap32{suf}_master.mp3"
        srt = d / f"Tap32{suf}.srt"
        tl = json.loads((ROOT / f".work/timeline_s{suf}_t32.json").read_text(encoding="utf-8"))
        print(f"=========== {lang.upper()} · {mp4.name}")
        if not mp4.exists():
            print("   CHƯA CÓ file master")
            continue
        info = probe(mp4)
        dur = float(info["format"]["duration"])
        print(f"  thời lượng mp4 {dur:.3f}s · mp3 {float(probe(mp3)['format']['duration']):.3f}s · "
              f"timeline.total {tl['total']:.3f}s")
        for s in info["streams"]:
            if s["codec_type"] == "video":
                print(f"  video: {s['codec_name']} {s['width']}x{s['height']} @{s['r_frame_rate']} · "
                      f"{s.get('nb_frames')} khung")
            else:
                print(f"  audio: {s['codec_name']} {s.get('sample_rate')} Hz {s.get('channels')}ch")
        errs = decode_errors(mp4)
        print(f"  giải mã: {len(errs)} lỗi" + ("" if not errs else " → " + "; ".join(errs[:3])))
        I, LRA, pk = loudness(mp4)
        print(f"  LUFS {I} · LRA {LRA} · đỉnh {pk} dBFS")
        if srt.exists():
            txt = srt.read_text(encoding="utf-8").replace("\r", "")
            cues = re.findall(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", txt)
            last = int(cues[-1][4]) * 3600 + int(cues[-1][5]) * 60 + int(cues[-1][6]) + int(cues[-1][7]) / 1000
            first = int(cues[0][0]) * 3600 + int(cues[0][1]) * 60 + int(cues[0][2]) + int(cues[0][3]) / 1000
            over = sum(1 for a, b in zip(cues, cues[1:])
                       if (int(a[4]) * 3600 + int(a[5]) * 60 + int(a[6]) + int(a[7]) / 1000) >
                          (int(b[0]) * 3600 + int(b[1]) * 60 + int(b[2]) + int(b[3]) / 1000))
            print(f"  phụ đề: {len(cues)} cue · đầu {first:.2f}s · cuối {last:.2f}s (video {dur:.2f}s) · "
                  f"{sum(1 for c in cues if (int(c[4])*3600+int(c[5])*60+int(c[6])+int(c[7])/1000) - (int(c[0])*3600+int(c[1])*60+int(c[2])+int(c[3])/1000) > 6.0)} cue > 6 s")
        print()


if __name__ == "__main__":
    main()
