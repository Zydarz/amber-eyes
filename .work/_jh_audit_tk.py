#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit TikTok clip TinNong JensenHuang: anh nen 9:16 + master audio 3 ngon ngu.
Read-only. Khong sua file nao.
Usage: py -3 .work/_jh_audit_tk.py
"""
import json
import os
import pathlib
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
FP = FF.replace("ffmpeg.exe", "ffprobe.exe")

TKDIR = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"          # thu muc nguon (TTS wav + concat)
BUILDDIR = pathlib.Path(os.environ.get("AE_TK_JH_OUT") or
                       (ROOT / "02_SAN_XUAT" / "BayTamLyVaHanhVi" / "TikTok" / "TinNong_JensenHuang"))  # thu muc output master
SHOTMD = TKDIR / "Bang_Shot_Anh_Clip_JensenHuang.md"
BGDIR = ROOT / "assets" / "bg"
LANGS = ["vi", "en", "ja"]
CLIPS = [f"TK{i}" for i in range(1, 9)]


def probe_dur(p):
    try:
        return float(subprocess.check_output(
            [FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).decode().strip())
    except Exception:
        return -1.0


def loudness(p):
    """-> (I_LUFS, TP_dBFS, LRA, thoi_luong_measured)"""
    r = subprocess.run([FF, "-v", "info", "-i", str(p), "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    s = r.stderr
    i = s.rfind("{")
    j = s.rfind("}")
    if i < 0 or j < 0:
        return None
    try:
        d = json.loads(s[i:j + 1])
        return (float(d["input_i"]), float(d["input_tp"]), float(d["input_lra"]))
    except Exception:
        return None


def true_peak(p):
    r = subprocess.run([FF, "-v", "info", "-i", str(p), "-af", "astats=measure_overall=Peak_level:measure_perchannel=Peak_level",
                        "-f", "null", "-"], capture_output=True, text=True)
    best = None
    for m in re.finditer(r"Peak level dB:\s*(-?[\d.]+|-inf)", r.stderr):
        v = m.group(1)
        if v == "-inf":
            continue
        f = float(v)
        best = f if best is None else max(best, f)
    return best


def silence_stats(p, thr_db=-60.0, min_dur=0.30):
    """Dem khoang lang >= min_dur o am < thr_db (theo ffmpeg silencedetect)."""
    r = subprocess.run([FF, "-v", "info", "-i", str(p), "-af",
                        f"silencedetect=noise={thr_db}dB:d={min_dur}", "-f", "null", "-"],
                       capture_output=True, text=True)
    durs = [float(x) for x in re.findall(r"silence_duration:\s*([\d.]+)", r.stderr)]
    return durs


print("=" * 78)
print("A. ANH NEN 9:16  (assets/bg/jhtk_*.png)")
print("=" * 78)
from PIL import Image  # noqa: E402

rows = [ln for ln in SHOTMD.read_text(encoding="utf-8").splitlines()
        if re.match(r"\|\s*\d+\s*\|\s*`TK\d\.01#", ln)]
bg_by_clip = {}
shot_rows = 0
for ln in rows:
    m = re.match(r"\|\s*(\d+)\s*\|\s*`TK(\d)\.01#(\d+)(?:\.\.TK\d\.01#(\d+))?`\s*\|\s*(\w+)\s*\|\s*([\d.]+)\s*\|\s*`([^`]+)`", ln)
    if not m:
        continue
    shot_rows += 1
    bg_by_clip.setdefault(f"TK{m.group(2)}", []).append(m.group(7))
all_bg = sorted({b for v in bg_by_clip.values() for b in v})
have = {p.stem for p in BGDIR.glob("jhtk_*.png")}
print(f"so dong shot trong bang : {shot_rows}")
print(f"so nbg dung trong bang   : {len(all_bg)}")
print(f"so file jhtk_*.png       : {len(have)}")
missing = [b for b in all_bg if b not in have]
orphan = sorted(have - set(all_bg))
print(f"THIEU file anh           : {len(missing)} {missing if missing else ''}")
print(f"anh thua (khong dung)    : {len(orphan)} {orphan if orphan else ''}")

bad_dim, ok_dim = [], 0
for b in all_bg:
    p = BGDIR / (b + ".png")
    if not p.exists():
        continue
    with Image.open(p) as im:
        if im.size != (1080, 1920):
            bad_dim.append((b, im.size))
        else:
            ok_dim += 1
print(f"dung 1080x1920           : {ok_dim}/{len(all_bg)}")
if bad_dim:
    print(f"SAI KICH THUOC           : {bad_dim}")

print()
print("=" * 78)
print("B. MASTER AUDIO  (BayTamLyVaHanhVi/TikTok/TinNong_JensenHuang/<lang>)")
print("=" * 78)
hdr = f"{'lang/clip':<10} {'cau':>4} {'dur':>8} {'LUFS':>7} {'TP':>7} {'LRA':>6} {'peak':>7} {'sil>0.3s':>9}"
print(hdr)
problems = []
for lang in LANGS:
    for c in CLIPS:
        d = BUILDDIR / lang
        tl_p = d / f"{c}_timeline.json"
        mp3 = d / f"{c}_master_audio.mp3"
        stem = d / f"{c}_voice_stem.mp3"
        vid = d / f"{c}_video.mp4"
        if not tl_p.exists() or not mp3.exists():
            problems.append(f"{lang}/{c}: THIEU {('timeline' if not tl_p.exists() else '')} {('master_audio' if not mp3.exists() else '')}".strip())
            print(f"{lang+'/'+c:<10} THIEU file")
            continue
        tl = json.loads(tl_p.read_text(encoding="utf-8"))
        n = len(tl["sentences"])
        dur = probe_dur(mp3)
        lu = loudness(mp3)
        pk = true_peak(mp3)
        sil = silence_stats(mp3)
        nlong = len([x for x in sil if x > 0.30])
        print(f"{lang+'/'+c:<10} {n:>4} {dur:>8.2f} {lu[0]:>7.1f} {lu[1]:>7.1f} {lu[2]:>6.1f} "
              f"{(pk if pk is not None else float('nan')):>7.1f} {nlong:>9}")
        if not stem.exists():
            problems.append(f"{lang}/{c}: THIEU voice_stem.mp3")
        if not vid.exists():
            problems.append(f"{lang}/{c}: THIEU {c}_video.mp4")
        if lu and not (-17.0 <= lu[0] <= -15.0):
            problems.append(f"{lang}/{c}: LUFS {lu[0]} ngoai -16+-1")
        if lu and lu[1] > -1.5:
            problems.append(f"{lang}/{c}: TP {lu[1]} > -1.5 dBFS")
        if pk is not None and pk > -1.5:
            problems.append(f"{lang}/{c}: peak {pk} > -1.5 dBFS")
        if abs(dur - float(tl["total"])) > 0.05:
            problems.append(f"{lang}/{c}: dur mp3 {dur:.2f} != timeline.total {tl['total']:.2f}")

print()
print("=" * 78)
print("C. WAV TTS NGUON (thu muc TIKTOK/TinNong_JensenHuang/<lang>/wavs)")
print("=" * 78)
for lang in LANGS:
    wd = TKDIR / lang / "wavs"
    files = sorted(wd.glob("*.wav"))
    print(f"{lang}: {len(files)} wav")
    # so sanh voi timeline
    for c in CLIPS:
        tl_p = BUILDDIR / lang / f"{c}_timeline.json"
        if not tl_p.exists():
            continue
        tl = json.loads(tl_p.read_text(encoding="utf-8"))
        ws = sorted(wd.glob(f"{c}.01_*.wav"), key=lambda p: int(re.search(r"_(\d+)\.wav", p.name).group(1)))
        if len(ws) != len(tl["sentences"]):
            problems.append(f"{lang}/{c}: wav {len(ws)} != timeline {len(tl['sentences'])}")
        for w, s in zip(ws, tl["sentences"]):
            ww = __import__("wave").open(str(w))
            d = ww.getnframes() / ww.getframerate()
            ww.close()
            if abs(d - s["dur"]) > 0.02:
                problems.append(f"{lang}/{c}: wav {w.name} dur {d:.2f} != timeline {s['dur']:.2f}")

print()
print("=" * 78)
print("D. VAN DE PHAT HIEN")
print("=" * 78)
if problems:
    for p in problems:
        print("  - " + p)
else:
    print("  (khong co van de)")
print(f"\nTONG: {len(problems)} van de")
