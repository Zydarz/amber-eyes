#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QC cuối Tập 37 trên mp4 thành phẩm: py -3 .work/_qc_final_t37.py vi|en|ja"""
import json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
FFB = ROOT / ".work" / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin"
FF, FP = str(FFB / "ffmpeg.exe"), str(FFB / "ffprobe.exe")
LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
EPDIR = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap37{SUF}"
MP4 = EPDIR / "xuat_ban" / f"Tap37{SUF}_master.mp4"
TL = json.loads((ROOT / ".work" / f"timeline_s{SUF}_t37.json").read_text(encoding="utf-8"))
OUTF = ROOT / ".work" / "_t37_qc_frames" / LANG
OUTF.mkdir(parents=True, exist_ok=True)


def probe_dur(p):
    r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip())


def grab(t, name):
    out = OUTF / name
    subprocess.run([FF, "-v", "error", "-y", "-ss", str(t), "-i", str(MP4),
                    "-frames:v", "1", str(out)], check=True)
    return out


print(f"=== QC CUOI TAP 37 [{LANG}] : {MP4.name} exists={MP4.exists()} sizeMB={MP4.stat().st_size/1e6:.1f}" if MP4.exists() else f"=== {LANG}: CHUA CO MP4")
if not MP4.exists():
    sys.exit(1)
dur = probe_dur(MP4)
print(f"duration mp4={dur:.2f}s timeline.total={TL['total']:.2f}s diff={dur - TL['total']:+.2f}s (gate ±0.05)")
# decode scan
r = subprocess.run([FF, "-v", "error", "-i", str(MP4), "-f", "null", "-"], capture_output=True, text=True)
errs = [l for l in r.stderr.splitlines() if l.strip()]
print(f"decode errors: {len(errs)}")
for e in errs[:5]:
    print("  ", e[:200])
# loudnorm + peak on mp4
r = subprocess.run([FF, "-v", "info", "-i", str(MP4), "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True)
m = re.search(r'\{\s*"input_i".*?\}', r.stderr, re.S)
if m:
    d = json.loads(m.group(0))
    print(f"mp4 loudnorm: I={d.get('input_i')} LUFS TP={d.get('input_tp')} dBTP LRA={d.get('input_lra')}")
r = subprocess.run([FF, "-v", "info", "-i", str(MP4), "-vn", "-af", "volumedetect", "-f", "null", "-"],
                   capture_output=True, text=True)
for line in r.stderr.splitlines():
    if "max_volume" in line or "mean_volume" in line:
        print(" ", line.split("]")[-1].strip())
# frames: endcard + wave mid-dialogue (renderer mờ đen shot cuối từ start+4s trong 3s — lấy ở start+2s)
ec = grab(TL["items"][-1]["end"] + 2.0, "endcard.png")
mid = TL["items"][len(TL["items"]) // 2]
print(f"mid sentence: {mid['id']} role={mid['role']} start={mid['start']}")
wave = [grab(mid["start"] + dt, f"wave_{k}.png") for k, dt in enumerate((1.0, 1.5, 2.0), 1)]
print(f"frames -> {OUTF} (endcard.png, wave_1..3.png)")
# chapters vs TL act starts (parse mm:ss correctly: m*60+s)
desc = ""
for fn in ("mo_ta.txt", "description.txt"):
    p = EPDIR / "xuat_ban" / fn
    if p.exists():
        desc = p.read_text(encoding="utf-8", errors="replace")
        break
starts = {}
for it in TL["items"]:
    starts.setdefault(it["act"], it["start"])
chaps = re.findall(r"^(\d\d):(\d\d)\s", desc, re.M)
print("chapters in desc:", [(f"{a}:{b}", int(a) * 60 + int(b)) for a, b in chaps])
print("TL act starts:", {a: round(v, 1) for a, v in sorted(starts.items())})
