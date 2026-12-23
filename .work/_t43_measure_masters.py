# -*- coding: utf-8 -*-
"""Đo số thật 3 master audio Tập 43 (thời lượng · LUFS · true peak · sample peak).

Dùng đúng phép đo của cổng dự án (qc_video_t04.py): ebur128=peak=true cho
LUFS + true peak, astats cho sample peak. (KHÔNG dùng loudnorm: nó phân tích ở
192 kHz nên rất chậm và tốn CPU trong lúc render.)

    py -3 .work/_t43_measure_masters.py
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FFB = ROOT / ".work" / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin"
FF = FFB / "ffmpeg.exe"
FP = FFB / "ffprobe.exe"
PROD = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
OUTP = ROOT / ".work" / "_t43_master_measure.json"

TARGETS = [
    ("vi", PROD / "Tap43" / "xuat_ban" / "Tap43_master.wav"),
    ("en", PROD / "Tap43_EN" / "xuat_ban" / "Tap43_EN_master.wav"),
    ("ja", PROD / "Tap43_JA" / "xuat_ban" / "Tap43_JA_master.wav"),
]


def run(args):
    return subprocess.run([str(a) for a in args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def probe(p):
    r = run([FP, "-v", "error", "-show_entries",
             "format=duration:stream=sample_rate,channels,codec_name", "-of", "json", p])
    return json.loads(r.stdout)


def ebur(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"])
    e = r.stderr
    i = re.findall(r"I:\s*(-?[\d.]+) LUFS", e)
    tp = re.findall(r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS", e)
    pk = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", e)
    lra = re.findall(r"LRA:\s*(-?[\d.]+) LU", e)
    return {
        "integrated_lufs": float(i[-1]) if i else None,
        "true_peak_dbtp": float(tp[-1]) if tp else (float(pk[-1]) if pk else None),
        "lra": float(lra[-1]) if lra else None,
    }


def sample_peak(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af",
             "astats=measure_overall=Peak_level:measure_perchannel=none", "-f", "null", "-"])
    pk = re.findall(r"Peak level dB:\s*(-?[\d.]+|-inf)", r.stderr)
    return float(pk[-1]) if pk else None


out = {}
if OUTP.exists():
    try:
        out = json.loads(OUTP.read_text(encoding="utf-8"))
    except Exception:
        out = {}

for lang, p in TARGETS:
    if not p.exists():
        print("MISS", p, flush=True)
        continue
    info = probe(p)
    dur = float(info["format"]["duration"])
    st = info["streams"][0]
    eb = ebur(p)
    rec = {
        "file": p.relative_to(ROOT).as_posix(),
        "duration_s": round(dur, 3),
        "sample_rate": st.get("sample_rate"),
        "channels": st.get("channels"),
        "codec": st.get("codec_name"),
        "integrated_lufs": eb["integrated_lufs"],
        "true_peak_dbtp": eb["true_peak_dbtp"],
        "lra": eb["lra"],
        "sample_peak_db": sample_peak(p),
        "size_mb": round(p.stat().st_size / 1024 / 1024, 1),
    }
    out[lang] = rec
    OUTP.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False), flush=True)

print("-> .work/_t43_master_measure.json", flush=True)
