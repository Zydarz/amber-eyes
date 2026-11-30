#!/usr/bin/env python3
"""
QC đo lường 15 file WAV master TikTok Tập 06 (VI/EN/JA)
Tiêu chí pass:
  - LUFS: -17.0 ≤ I ≤ -15.0
  - True Peak ≤ -1.5 dBFS  
  - Duration: 45–95 s
  - Silence (> 0.3s @ -60dBFS): = 0

Dùng:
  - loudnorm pass1 → parse JSON → input_i (LUFS) + input_tp (TP dBTP)
  - silencedetect để đếm khoảng câm > 0.3s
"""
import subprocess, json, re, sys, os
from pathlib import Path

BASE = Path("/Users/duonganhhai/CodeGit/amber-eyes/02_SAN_XUAT/TIKTOK")

CLIPS = {
    "VI": BASE / "Tap06",
    "EN": BASE / "Tap06_EN",
    "JA": BASE / "Tap06_JA",
}

def measure_loudnorm(wav: Path) -> dict:
    """
    Chạy loudnorm pass1, parse JSON in ra stderr.
    Trả về dict: {lufs, true_peak_dBTP, lra, thresh, offset, dur_s}
    """
    cmd = [
        "ffmpeg", "-y", "-i", str(wav),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-"
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    stderr = r.stderr

    # Lấy JSON block cuối cùng trong stderr
    brace_start = stderr.rfind('{')
    brace_end   = stderr.rfind('}')
    if brace_start == -1 or brace_end == -1:
        return {"error": "no JSON in stderr", "raw": stderr[-300:]}
    try:
        d = json.loads(stderr[brace_start:brace_end+1])
        return {
            "lufs":          float(d.get("input_i", "nan")),
            "true_peak_dbtp": float(d.get("input_tp", "nan")),
            "lra":           float(d.get("input_lra", "nan")),
            "dur_s":         None,   # lấy từ probe
        }
    except Exception as e:
        return {"error": str(e), "raw": stderr[brace_start:brace_end+1][:300]}


def probe_duration(wav: Path) -> float:
    cmd = ["ffprobe", "-v", "error", "-show_entries",
           "format=duration", "-of", "json", str(wav)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return float(json.loads(r.stdout)["format"]["duration"])
    except:
        return -1.0


def count_silence(wav: Path, min_dur=0.3, noise_db=-60) -> int:
    """Đếm số khoảng câm > min_dur giây ở ngưỡng noise_db."""
    cmd = [
        "ffmpeg", "-i", str(wav),
        "-af", f"silencedetect=noise={noise_db}dB:d={min_dur}",
        "-f", "null", "-"
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    matches = re.findall(r"silence_end", r.stderr)
    return len(matches)


LUFS_MIN, LUFS_MAX = -17.0, -15.0
TP_MAX = -1.5
DUR_MIN, DUR_MAX = 45.0, 95.0

results = []
all_pass = True

print(f"\n{'='*72}")
print(f"  QC MASTER AUDIO TikTok Tập 06 — VI / EN / JA")
print(f"{'='*72}")

for lang, folder in CLIPS.items():
    print(f"\n--- Ngôn ngữ: {lang}  ({folder}) ---")
    for tk in range(1, 6):
        wav = folder / f"master_audio_TK{tk}.wav"
        if not wav.exists():
            print(f"  TK{tk}: ⛔ FILE KHÔNG TỒN TẠI")
            results.append({"lang": lang, "tk": tk, "pass": False, "error": "missing"})
            all_pass = False
            continue

        loud = measure_loudnorm(wav)
        dur  = probe_duration(wav)
        sil  = count_silence(wav)

        if "error" in loud:
            print(f"  TK{tk}: ⛔ Đo lỗi — {loud}")
            results.append({"lang": lang, "tk": tk, "pass": False, **loud})
            all_pass = False
            continue

        lufs = loud["lufs"]
        tp   = loud["true_peak_dbtp"]

        ok_lufs = LUFS_MIN <= lufs <= LUFS_MAX
        ok_tp   = tp <= TP_MAX
        ok_dur  = DUR_MIN <= dur <= DUR_MAX
        ok_sil  = sil == 0
        passed  = ok_lufs and ok_tp and ok_dur and ok_sil

        status = "✅ PASS" if passed else "❌ FAIL"
        lufs_flag = "✅" if ok_lufs else "❌"
        tp_flag   = "✅" if ok_tp   else "❌"
        dur_flag  = "✅" if ok_dur  else "❌"
        sil_flag  = "✅" if ok_sil  else "❌"

        print(f"  TK{tk}: {status} | "
              f"LUFS={lufs:+.1f}{lufs_flag} | "
              f"TP={tp:+.1f}{tp_flag} | "
              f"Dur={dur:.1f}s{dur_flag} | "
              f"Silence={sil}{sil_flag}")

        if not passed:
            all_pass = False

        results.append({
            "lang": lang, "tk": tk,
            "lufs": lufs, "true_peak_dBTP": tp,
            "dur_s": dur, "silence_count": sil,
            "pass": passed
        })

print(f"\n{'='*72}")
print(f"  KẾT QUẢ TỔNG: {'✅ TẤT CẢ ĐẠT' if all_pass else '❌ CÓ CLIP KHÔNG ĐẠT'}")
print(f"  Clip đạt: {sum(1 for r in results if r.get('pass'))} / {len(results)}")
print(f"{'='*72}\n")

# Ghi JSON
out_json = Path("/Users/duonganhhai/CodeGit/amber-eyes/02_SAN_XUAT/TIKTOK/BaoCao_QC_Master_Tap06.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump({"qc_results": results, "all_pass": all_pass}, f, ensure_ascii=False, indent=2)
print(f"→ Đã ghi: {out_json}")
