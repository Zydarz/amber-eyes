#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh giọng mẫu NAM TRUNG NIÊN ứng viên cho vai N2 của Tập 28 (VoxCPM2, MPS).

Vì sao cần: Tập 28 có vai N2 = "nam trung niên, nghiêm nghị" (4.09) nói NGAY TRƯỚC vai D
(cặp liền kề N2 → D). Giọng M_LOW (96 Hz) của T26/T27 chỉ cách D ~2,2 nửa cung ⇒ trượt G9.
Cần giọng nam trung niên ~148–172 Hz: cách ≥ 4 nc với H (~119 Hz) lẫn D (~88 Hz).

Bài học vòng 1 (25/11/2026): chỉ dẫn "baritone / firm resonant / late forties" cho F0
105–125 Hz — VA đúng vùng Host (~119 Hz) ⇒ không dùng được. Vòng 2 dùng chỉ dẫn "sáng,
medium-pitched" để đẩy F0 lên 150–170 Hz.

Chuẩn clip (QUY_TAC_HIGGS_MAC §3.2): WAV mono 24 kHz 16-bit · 5–10 s · −18 LUFS ·
true peak ≤ −1,5 dBFS · .txt chứa 100 % nội dung đã đọc (vì vậy văn bản được viết
ngắn đúng thời lượng và KHÔNG cắt bỏa phần nào).

    /Users/duonganhhai/ai/.venv/bin/python .work/generate_male_mid_voxcpm.py
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

import numpy as np
import soundfile as sf
import torch

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
RAW_DIR = WORK / "voxcpm_raw" / "M_MID"
RAW_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR = ROOT / "assets" / "voice_ref_voxcpm2_extra"
OUT_DIR.mkdir(parents=True, exist_ok=True)
FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"

SR_OUT = 24000
F0_LO, F0_HI = 148.0, 172.0          # dải F0 mục tiêu (ref)

# 3 chỉ dẫn — mỗi chỉ dẫn một kiểu giọng nam trung niên khác nhau
INSTRUCTIONS = {
    "medium_bright": (
        "A Vietnamese man in his late forties, medium-pitched and clear with a warm but bright timbre, "
        "solemn and reflective, deliberate measured pace, Vietnamese Standard, quiet studio recording, "
        "every word clearly articulated"),
    "upper_tenor": (
        "A Vietnamese man in his early fifties, upper mid-pitched tenor voice, bright and articulate, "
        "calm and authoritative, Vietnamese Standard, steady pace, quiet studio recording"),
    "gentle_mid": (
        "A Vietnamese man in his late forties, mid pitched, mild and gentle with a clear and warm voice, "
        "thoughtful and sincere storytelling, Vietnamese Standard, unhurried pace, studio recording"),
}

# Văn bản NGẮN (≈ 33 âm tiết ≈ 8–9 s) để clip khớp 100 % với file .txt
TARGET_TEXT = (
    "Đêm đó cả phố chìm trong tiếng mưa, và ngọn đèn đường trước cửa tiệm vàng vẫn cháy lập lòe. "
    "Ai đó đã đứng đó quá lâu, nhưng không ai dám gõ cửa."
)

SEEDS = [123, 456, 789, 101112]


def measure_f0(x, sr):
    win, hop = int(0.04 * sr), int(0.01 * sr)
    freqs = []
    for s in range(0, len(x) - win, hop):
        seg = x[s:s + win]
        if np.sqrt((seg ** 2).mean()) < 0.02:
            continue
        corr = np.correlate(seg, seg, mode="full")[win - 1:]
        lag_min, lag_max = int(sr / 350), int(sr / 70)
        if len(corr) <= lag_max:
            continue
        seg_c = corr[lag_min:lag_max]
        if seg_c.max() > 0.3 * corr[0]:
            freqs.append(sr / (lag_min + int(np.argmax(seg_c))))
    return float(np.median(freqs)) if freqs else 0.0


def norm_24k_mono(x, sr):
    import io
    buf = io.BytesIO()
    sf.write(buf, x, sr, format="WAV", subtype="PCM_16")
    buf.seek(0)
    r = subprocess.run([FFMPEG, "-v", "error", "-i", "pipe:0", "-ac", "1", "-ar", str(SR_OUT),
                        "-f", "f32le", "-"], input=buf.read(), capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def trim_silence(x, sr, keep_pad=0.25):
    """Cắt câm đầu/đuôi, giữ lề 0,25 s — KHÔNG cắt vào giữa lời nói."""
    hop = int(sr * 0.02)
    win = int(sr * 0.03)
    env = np.array([np.sqrt((x[i:i + win] ** 2).mean() + 1e-12) for i in range(0, max(1, len(x) - win), hop)])
    if env.size == 0:
        return x
    thr = max(float(np.percentile(env, 15)) * 1.6, 1e-4)
    idx = np.flatnonzero(env > thr)
    if idx.size == 0:
        return x
    a = max(0, int(idx[0] * hop) - int(keep_pad * sr))
    b = min(len(x), int((idx[-1] + 1) * hop) + int(keep_pad * sr))
    seg = x[a:b].copy()
    fade = int(0.04 * sr)
    if len(seg) > 2 * fade:
        seg[:fade] *= np.linspace(0, 1, fade)
        seg[-fade:] *= np.linspace(1, 0, fade)
    return seg


def loudnorm_18lufs(x, sr, out_path):
    tmp = pathlib.Path(f"/tmp/_m_mid_{os.getpid()}.wav")
    sf.write(str(tmp), x, sr, subtype="PCM_16")
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", str(tmp), "-af",
                        "loudnorm=I=-18:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = r.stderr[r.stderr.rfind("{"): r.stderr.rfind("}") + 1]
    try:
        m = json.loads(js)
        af = (f"loudnorm=I=-18:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:"
              f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
              f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
    except Exception:
        af = "loudnorm=I=-18:TP=-1.5:LRA=11"
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", str(tmp), "-af", af,
                    "-ar", str(SR_OUT), "-ac", "1", "-c:a", "pcm_s16le", str(out_path)], check=True)
    tmp.unlink(missing_ok=True)


def main():
    try:
        from voxcpm import VoxCPM
    except ImportError:
        print("!! Chưa cài `voxcpm`:\n   /Users/duonganhhai/ai/.venv/bin/python -m pip install voxcpm")
        sys.exit(1)

    print(f"[{time.strftime('%H:%M:%S')}] Nạp VoxCPM2 (MPS, local_files_only=True)…", flush=True)
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                   local_files_only=True, load_denoiser=False)

    results = []
    for key, instr in INSTRUCTIONS.items():
        clean = re.sub(r"[()（）]", "", instr).strip()
        final_text = f"({clean}){TARGET_TEXT}"
        print(f"\n=== Chỉ dẫn '{key}' ===", flush=True)
        for seed in SEEDS:
            torch.manual_seed(seed)
            if torch.backends.mps.is_available():
                torch.mps.manual_seed(seed)
            t0 = time.time()
            audio = model.generate(text=final_text, cfg_value=2.0, inference_timesteps=10, normalize=False)
            x24 = norm_24k_mono(np.asarray(audio, np.float32), 48000)
            x24 = trim_silence(x24, SR_OUT)
            f0 = measure_f0(x24, SR_OUT)
            dur = len(x24) / SR_OUT
            raw = RAW_DIR / f"m_mid_{key}_s{seed}.wav"
            sf.write(str(raw), x24, SR_OUT, subtype="PCM_16")
            (RAW_DIR / f"m_mid_{key}_s{seed}.txt").write_text(TARGET_TEXT, encoding="utf-8")
            ok = F0_LO <= f0 <= F0_HI and 5.0 <= dur <= 10.0
            print(f"  {key} seed {seed}: {dur:.2f}s · F0 {f0:.1f} Hz {'ĐẠT' if ok else 'ngoài dải'}"
                  f" · {time.time()-t0:.0f}s", flush=True)
            results.append({"key": key, "seed": seed, "raw": str(raw), "f0": f0, "dur": dur, "ok": ok})

    good = [r for r in results if r["ok"]]
    print("\n--- Tổng kết 12 take ---")
    for r in results:
        print(f"  {r['key']:<14} seed {r['seed']:<7} {r['dur']:5.2f}s  F0 {r['f0']:6.1f} Hz  {'ĐẠT' if r['ok'] else ''}")
    if not good:
        print("\n!! Không take nào đạt cả dải F0 lẫn thời lượng 5–10 s.")
        sys.exit(2)

    best = min(good, key=lambda r: abs(r["f0"] - (F0_LO + F0_HI) / 2))
    print(f"\n→ Chọn {best['key']} seed {best['seed']} (F0 {best['f0']:.1f} Hz, {best['dur']:.2f}s)", flush=True)

    x24, _ = sf.read(best["raw"], dtype="float32")
    final = OUT_DIR / "M_MID.wav"
    loudnorm_18lufs(x24, SR_OUT, final)

    y, sr = sf.read(str(final), dtype="float32")
    f0_final = measure_f0(y, sr)
    peak = float(np.abs(y).max())
    dur_final = len(y) / sr
    ebur = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(final),
                           "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    i_m = re.findall(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS", ebur)
    tp_m = re.findall(r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS", ebur)
    print(f"  Clip chuẩn hoá: {dur_final:.2f}s · F0 {f0_final:.1f} Hz · đỉnh {peak:.2f} · "
          f"I {i_m[-1] if i_m else '?'} LUFS · TP {tp_m[-1] if tp_m else '?'} dBFS", flush=True)

    (OUT_DIR / "M_MID.txt").write_text(TARGET_TEXT, encoding="utf-8")

    rp = OUT_DIR / "refs.json"
    refs = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
    refs["M_MID"] = {
        "voice_source": "VoxCPM2 (OpenBMB) - Voice Design",
        "control_instruction": INSTRUCTIONS[best["key"]],
        "target_text": TARGET_TEXT,
        "source_file": best["raw"],
        "seconds": round(dur_final, 2),
        "f0_median_hz": round(f0_final, 1),
        "f0_target_hz": [F0_LO, F0_HI],
        "sample_rate": SR_OUT, "channels": 1, "lufs_target": -18.0,
        "model": "openbmb/VoxCPM2", "license": "Apache-2.0",
        "role": "M_MID", "variant": best["key"], "seed": best["seed"], "cfg": 2.0,
        "peak_dbfs": round(peak, 2),
        "lufs_measured": float(i_m[-1]) if i_m else None,
        "tp_measured_dbfs": float(tp_m[-1]) if tp_m else None,
        "why": ("Vai N2 Tập 28 (nam trung niên 4.09) — cặp liền kề N2→D bắt buộc ≥ 4 nửa cung; "
                "M_LOW (96 Hz) chỉ cách D ~2,2 nc. M_MID ~150–170 Hz: cách H (~119 Hz) ≥ 4 nc "
                "và cách D (~88 Hz) ≥ 8 nc."),
    }
    rp.write_text(json.dumps(refs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  Ghi: {final} + M_MID.txt + refs.json", flush=True)


if __name__ == "__main__":
    main()
