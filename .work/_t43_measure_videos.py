# -*- coding: utf-8 -*-
"""Đo số thật 3 file MP4 thành phẩm Tập 43 (sau khi mux) + so với master/timeline.

    py -3 .work/_t43_measure_videos.py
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
WORK = ROOT / ".work"

TARGETS = {
    "vi": ("Tap43", "Tap43_master", "timeline_s_t43.json"),
    "en": ("Tap43_EN", "Tap43_EN_master", "timeline_s_EN_t43.json"),
    "ja": ("Tap43_JA", "Tap43_JA_master", "timeline_s_JA_t43.json"),
}


def run(args):
    return subprocess.run([str(a) for a in args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def dur(p):
    r = run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])
    try:
        return float(r.stdout.strip().splitlines()[0])
    except Exception:
        return None


def ebur(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"])
    e = r.stderr
    i = re.findall(r"I:\s*(-?[\d.]+) LUFS", e)
    t = re.findall(r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS", e)
    t2 = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", e)
    lra = re.findall(r"LRA:\s*(-?[\d.]+) LU", e)
    return {
        "integrated_lufs": float(i[-1]) if i else None,
        "true_peak_dbtp": float(t[-1]) if t else (float(t2[-1]) if t2 else None),
        "lra": float(lra[-1]) if lra else None,
    }


def astats_peak(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af",
             "astats=measure_overall=Peak_level:measure_perchannel=none", "-f", "null", "-"])
    pk = re.findall(r"Peak level dB:\s*(-?[\d.]+|-inf)", r.stderr)
    return float(pk[-1]) if pk else None


def streams(p):
    r = run([FP, "-v", "error", "-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels",
             "-of", "json", p])
    return json.loads(r.stdout).get("streams", [])


out = {}
for lang, (sub, base, tlname) in TARGETS.items():
    mp4 = PROD / sub / "xuat_ban" / f"{base}.mp4"
    wav = PROD / sub / "xuat_ban" / f"{base}.wav"
    if not mp4.exists():
        print("MISS", mp4)
        continue
    tl = json.loads((WORK / tlname).read_text(encoding="utf-8"))
    d = dur(mp4)
    eb = ebur(mp4)
    sp = astats_peak(mp4)
    st = streams(mp4)
    v = next((s for s in st if s.get("codec_type") == "video"), {})
    a = next((s for s in st if s.get("codec_type") == "audio"), {})
    md = dur(wav) if wav.exists() else None
    rec = {
        "file": mp4.relative_to(ROOT).as_posix(),
        "size_mb": round(mp4.stat().st_size / 1024 / 1024, 1),
        "duration_s": round(d, 3) if d else None,
        "timeline_total": tl.get("total"),
        "master_wav_duration_s": round(md, 3) if md else None,
        "diff_vs_timeline_s": round(d - tl["total"], 3) if d else None,
        "diff_vs_master_s": round(d - md, 3) if (d and md) else None,
        "integrated_lufs": eb["integrated_lufs"],
        "true_peak_dbtp": eb["true_peak_dbtp"],
        "lra": eb["lra"],
        "sample_peak_db": sp,
        "video": f"{v.get('width')}x{v.get('height')}@{v.get('r_frame_rate')} {v.get('codec_name')} nb_frames={v.get('nb_frames')}",
        "audio": f"{v.get('codec_name') and a.get('codec_name')} {a.get('sample_rate')}Hz ch={a.get('channels')}",
        "thumb_bg": "t43_a1_27_porcelain_mask_closed_case_file",
    }
    out[lang] = rec
    print(json.dumps(rec, ensure_ascii=False))

(WORK / "_t43_video_measure.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
print("-> .work/_t43_video_measure.json")
