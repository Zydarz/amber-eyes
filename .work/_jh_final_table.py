#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bảng tổng kết 24 clip TikTok Jensen Huang — số đo thật từ file thành phẩm."""
import json
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang")
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
FP = FF.replace("ffmpeg.exe", "ffprobe.exe")


def stream_dur(path, sel):
    out = subprocess.check_output(
        [FP, "-v", "error", "-select_streams", sel, "-show_entries", "stream=duration",
         "-of", "csv=p=0", str(path)], stderr=subprocess.DEVNULL).decode().strip()
    return float(out.split(",")[0])


def probe(path):
    out = subprocess.check_output(
        [FP, "-v", "error", "-show_entries", "format=duration,size",
         "-show_entries", "stream=width,height,r_frame_rate,codec_type",
         "-of", "json", str(path)], stderr=subprocess.DEVNULL).decode()
    return json.loads(out)


rows = []
for lang in ("vi", "en", "ja"):
    for k in range(1, 9):
        d = OUT / lang
        v = d / f"TK{k}_video.mp4"
        a = d / f"TK{k}_master_audio.mp3"
        cap = d / f"Caption_TK{k}.txt"
        mo = d / f"MoTa_Dai_TK{k}.txt"
        if not v.exists():
            rows.append((lang, k, None))
            continue
        pv = probe(v)
        vs = [s for s in pv["streams"] if s.get("codec_type") == "video"][0]
        au = [s for s in pv["streams"] if s.get("codec_type") == "audio"][0]
        rows.append((lang, k, {
            "dur": float(pv["format"]["duration"]),
            "mb": int(pv["format"]["size"]) / 1048576,
            "res": "%sx%s" % (vs["width"], vs["height"]),
            "fps": vs["r_frame_rate"],
            "adur": stream_dur(a, "a:0"),
            "vadur": stream_dur(v, "a:0"),
            "cap": cap.exists(),
            "mo": mo.exists(),
        }))

print("| Ngôn ngữ | Clip | Thời lượng (s) | |v−a| (s) | Kích thước | fps | Dung lượng | Caption | Mô tả |")
print("|---|---|---:|---:|---|---|---:|---|---|")
bad = 0
for lang, k, r in rows:
    if r is None:
        print("| %s | TK%d | — | — | — | — | — | ❌ | ❌ |" % (lang, k))
        bad += 1
        continue
    d = abs(r["dur"] - r["vadur"])
    flag = "" if d <= 0.05 else " ⚠"
    if d > 0.05:
        bad += 1
    print("| %s | TK%d | %.2f | %.3f%s | %s | %s | %.1f MB | %s | %s |"
          % (lang, k, r["dur"], d, flag, r["res"], r["fps"], r["mb"],
             "✅" if r["cap"] else "❌", "✅" if r["mo"] else "❌"))
print("\nclip khong dat: %d / 24" % bad)
