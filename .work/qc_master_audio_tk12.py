#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QC master audio TikTok TẬP 12 (6 clip × 3 ngôn ngữ).

Cổng (KE_HOACH_TIKTOK.md Bước 7 / AGENTS.md A7):
  T4  độ dài 30–95 s (mục tiêu 45–90)
  T5  I = -17…-15 LUFS · true peak ≤ -1.5 dBFS
  T6  0 khoảng câm > 0.3 s @ -60 dBFS (A1/V4)
Đo trên cả WAV và MP3 (file đăng dùng MP3).
"""
import json
import pathlib
import re
import subprocess

BASE = pathlib.Path("/Users/duonganhhai/CodeGit/amber-eyes/02_SAN_XUAT/TIKTOK")
DIRS = {"VI": BASE / "Tap12", "EN": BASE / "Tap12_EN", "JA": BASE / "Tap12_JA"}

LUFS_MIN, LUFS_MAX, TP_MAX = -17.0, -15.0, -1.5
DUR_MIN, DUR_MAX = 30.0, 95.0
TARGET = (45.0, 90.0)


def probe_duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "json", str(p)], capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])


def loudnorm(p):
    r = subprocess.run(["ffmpeg", "-i", str(p), "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    d = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    return float(d["input_i"]), float(d["input_tp"]), float(d["input_lra"])


def silence_count(p, dur=0.3, noise=-60):
    r = subprocess.run(["ffmpeg", "-i", str(p), "-af",
                        f"silencedetect=noise={noise}dB:d={dur}", "-f", "null", "-"],
                       capture_output=True, text=True)
    return len(re.findall(r"silence_end", r.stderr))


def main():
    results, all_pass = [], True
    print("=" * 78)
    print("  QC MASTER AUDIO TIKTOK TẬP 12 — VI / EN / JA (WAV + MP3)")
    print("=" * 78)
    for lang, folder in DIRS.items():
        print(f"\n--- {lang} ({folder.name}) ---")
        for tk in range(1, 7):
            wav = folder / f"master_audio_TK{tk}.wav"
            mp3 = folder / f"master_audio_TK{tk}.mp3"
            if not wav.exists() or not mp3.exists():
                print(f"  TK{tk}: THIẾU FILE ({wav.name if not wav.exists() else mp3.name})")
                results.append({"lang": lang, "tk": tk, "pass": False, "error": "missing"})
                all_pass = False
                continue
            i, tp, lra = loudnorm(wav)
            i_m, tp_m, _ = loudnorm(mp3)
            dur = probe_duration(mp3)
            sil = silence_count(wav)
            ok_i = LUFS_MIN <= i <= LUFS_MAX
            ok_tp = tp <= TP_MAX + 0.05 and tp_m <= TP_MAX + 0.05
            ok_dur = DUR_MIN <= dur <= DUR_MAX
            ok_sil = sil == 0
            passed = ok_i and ok_tp and ok_dur and ok_sil
            if not passed:
                all_pass = False
            tgt = "" if TARGET[0] <= dur <= TARGET[1] else " (ngoài mục tiêu 45–90)"
            print(f"  TK{tk}: {'PASS' if passed else 'FAIL'} | I={i:+.2f} LUFS {'OK' if ok_i else 'X'} | "
                  f"TP wav={tp:+.2f} mp3={tp_m:+.2f} {'OK' if ok_tp else 'X'} | "
                  f"dur={dur:.2f}s {'OK' if ok_dur else 'X'}{tgt} | silence={sil} {'OK' if ok_sil else 'X'}")
            results.append({"lang": lang, "tk": tk, "lufs": round(i, 2), "true_peak_wav": round(tp, 2),
                            "true_peak_mp3": round(tp_m, 2), "lra": round(lra, 1),
                            "dur_s": round(dur, 2), "silence_count": sil, "pass": passed})

    print("\n" + "=" * 78)
    print(f"  TỔNG: {'TẤT CẢ ĐẠT' if all_pass else 'CÓ CLIP KHÔNG ĐẠT'} — "
          f"{sum(1 for r in results if r.get('pass'))}/{len(results)}")
    print("=" * 78)
    out = BASE / "BaoCao_QC_Master_Tap12.json"
    out.write_text(json.dumps({"qc_results": results, "all_pass": all_pass}, ensure_ascii=False, indent=2),
                   encoding="utf-8")
    print(f"→ {out}")


if __name__ == "__main__":
    main()
