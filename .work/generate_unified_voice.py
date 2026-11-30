#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh bộ giọng phụ ĐỒNG NHẤT cho VI / EN / JA (mở rộng luật G14).

Người dùng chốt 26/11/2026: "đồng nhất 1 chất giọng cho cả 3 ngôn ngữ", phạm vi = 2 vai phụ
(N1 nữ + N2 nam). Không dựng lại audio Tập 28 — chỉ chuẩn hoá KHO GIỌNG, áp dụng từ tập sau.

CÁCH LÀM (đúng bài học bộ en2, 31/10/2026):
  Giữ NGUYÊN (prompt, seed) của clip VI, chỉ đổi mã ngôn ngữ trong prompt
  ("Vietnamese Standard" -> "English Standard" / "Japanese Standard") + đọc lại bằng
  văn bản của ngôn ngữ đó. Seed là "chìa khoá" danh tính giọng.
  Bộ W3 có sẵn cho EN/JA/KO nhưng mỗi ngôn ngữ dùng seed KHÁC NHAU (EN 101, JA 42, KO 2024)
  => 3 người khác nhau, KHÔNG đồng nhất.

  N1: clip VI W6_LOW.wav  <- raw W6_LOW_low_take05.wav, seed 999
  N2: clip VI W_MALE_YOUNG.wav <- raw male_young_take02_s456.wav, seed 456

Chạy:
  /Users/duonganhhai/ai/.venv/bin/python .work/generate_unified_voice.py --lang en ja
  /Users/duonganhhai/ai/.venv/bin/python .work/generate_unified_voice.py --lang en ja --control-vi

Xuất: assets/voice_ref_voxcpm2_<lang>/<clip>_unified_s<seed>.wav (+ .txt)
      .work/unified_voice_report.json (F0, CER, sai lệch F0 so với bản VI)
"""
from __future__ import annotations

import argparse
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
sys.path.insert(0, str(WORK))

RAW_DIR = WORK / "voxcpm_raw" / "UNIFIED"
SR_OUT = 24000
FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"

# ---------------------------------------------------------------- kho giọng chuẩn
CANON = {
    "N1": {
        "vi_clip": "W6_LOW",
        "seed": 999,
        "seeds": [42, 101, 2024, 777, 999],
        "prompt": ("A woman in her late thirties, low-pitched and warm with a deep rounded resonance, "
                   "calm and unhurried, intimate close-mic narration, {lang} Standard, "
                   "neutral and reflective tone, moderately slow pace"),
        "vi_f0": 179.1,          # F0 clip mẫu VI (assets/voice_ref_voxcpm2_g9/W6_LOW.wav)
        "vi_clone_f0": 184.6,    # F0 trên bản đọc Tập 28
        "texts": {
            "vi": ("Trong mắt tất cả chúng tôi ở căn cứ Trenton, Đại tá Williams từng là hiện thân của sự "
                   "hoàn hảo. Ông ấy điềm tĩnh, chuẩn mực đến từng nếp gấp quân phục, làm việc không biết "
                   "mệt và chưa từng to tiếng với cấp dưới một lần nào. Nhưng sau khi mọi chuyện vỡ lở mỗi "
                   "lần nhớ lại ánh mắt bình thản của ông ấy trong các buổi duyệt binh, chúng tôi đều thấy "
                   "rợn người. Chúng tôi đã từng đứng cạnh một kẻ săn mồi nguy hiểm nhất, mà vẫn một lòng cúi "
                   "đầu kính phục."),
            "en": ("In the eyes of all of us at Trenton base, Colonel Williams was the very picture of "
                   "perfection. He was calm, correct down to every crease of his uniform, worked tirelessly, "
                   "and never once raised his voice at a subordinate. But after everything came to light, "
                   "whenever we recall his placid gaze at the parades, we all feel a chill. We had stood "
                   "beside a most dangerous predator, and still bowed our heads in admiration."),
            "ja": ("トレントン基地の我々にとって、ウィiams大尉は完璧そのものの存在でした。冷静で、"
                   "軍服のひだ一つまで規範正しく、絶え間なく働き、部下に対して声を荒らげたことは"
                   "一度もありませんでした。しかしすべてが露見したあと、閲兵式のときの彼の平静な視線を"
                   "思い出すたびに、我々は背筋の冷たさを感じます。我々は最も危険な捕食者の隣に立ちながら、"
                   "それでも恭しく頭を下げたのです。"),
        },
    },
    "N2": {
        "vi_clip": "W_MALE_YOUNG",
        "seed": 456,
        "seeds": [123, 456, 789, 101112],
        "prompt": ("A young man in his early to mid twenties, medium-pitched and clear with a light "
                   "youthful timbre, conversational and natural, {lang} Standard, strictly neutral tone, "
                   "steady everyday pace"),
        "vi_f0": 177.3,          # F0 clip mẫu VI (đo YIN 26/11/2026)
        "vi_clone_f0": 173.3,    # F0 trên bản đọc Tập 28
        "texts": {
            "vi": ("Lúc tôi đi qua ngã tư thì đèn đường đã tắt gần hết, chỉ còn lại ánh sáng vàng mờ ở góc "
                   "quán nước. Đường phố ban đêm khá yên tĩnh, thỉnh thoảng có vài người đi bộ hoặc xe máy chạy "
                   "chậm qua. Mọi chuyện diễn ra rất bình thường, không có bất kỳ dấu hiệu xáo trộn hay tiếng "
                   "động lạ nào xung quanh."),
            "en": ("The late-night bus runs pretty infrequently, so I usually have to walk quite a "
                   "distance. The road is quiet at that hour, with only a few streetlights on, and I find "
                   "myself wondering how far I will go. I usually listen to familiar songs to make the walk "
                   "feel shorter. The night breeze rattles the iron fence, while occasional motorbikes "
                   "speed past and disappear into the darkness."),
            "ja": ("最終バスの間隔はかなり長いため、いつも長い距離を歩くことになります。その時間帯の道は"
                   "静まり返り、わずかな街灯だけが灯っています。普段は音楽を聴きながら夜道を歩くようにしています。"
                   "夜風が鉄のフェンスをカタカタと揺らし、時折バイクが通り過ぎては闇の向こうへと消えていきます。"),
        },
    },
}

LANG_TAG = {"en": "English", "ja": "Japanese", "vi": "Vietnamese"}
LANG_DIR = {"en": "voice_ref_voxcpm2_en", "ja": "voice_ref_voxcpm2_ja"}


# ---------------------------------------------------------------- helpers
def norm_24k_mono(x, sr):
    import io
    buf = io.BytesIO()
    sf.write(buf, x, sr, format="WAV", subtype="PCM_16")
    buf.seek(0)
    r = subprocess.run([FFMPEG, "-v", "error", "-i", "pipe:0", "-ac", "1", "-ar", str(SR_OUT),
                        "-f", "f32le", "-"], input=buf.read(), capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def trim_silence(x, sr, keep_pad=0.25):
    hop, win = int(sr * 0.02), int(sr * 0.03)
    env = np.array([np.sqrt((x[i:i + win] ** 2).mean() + 1e-12)
                    for i in range(0, max(1, len(x) - win), hop)])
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


def loudnorm_18lufs(x, sr, out_path, tag="unified"):
    tmp = pathlib.Path(f"/tmp/_{tag}_{os.getpid()}.wav")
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


def lufs_tp(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(path),
                        "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    i_m = re.findall(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS", r.stderr)
    tp_m = re.findall(r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS", r.stderr)
    return (float(i_m[-1]) if i_m else None, float(tp_m[-1]) if tp_m else None)


def asr_cer(wav_path, text, lang):
    """ASR cục bộ (faster-whisper base) + CER theo ngôn ngữ. Trả (hyp, cer%)."""
    from whisper_fast import load_model
    model = load_model("base", device="cpu")
    r = model.transcribe(str(wav_path), language=lang, beam_size=1)
    hyp = (r.get("text") or "").strip()
    if lang == "en":
        from en_cer import cer_pair
    elif lang == "ja":
        from ja_cer import cer_pair
    else:
        from vi_cer import cer_pair
    try:
        c = cer_pair(text, hyp)
    except Exception as e:
        c = None
        print(f"    ! CER lỗi: {e}", flush=True)
    return hyp, c


def main():
    import os
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", nargs="+", default=["en", "ja"], choices=["en", "ja", "vi"])
    ap.add_argument("--control-vi", action="store_true",
                    help="sinh thêm take VI (chứng minh script tái lập đúng danh tính) — KHÔNG đóng gói")
    ap.add_argument("--sweep", action="store_true",
                    help="quét nhiều seed cho mỗi (vai, ngôn ngữ) và chọn take có F0 gần bản VI nhất")
    ap.add_argument("--role", nargs="+", default=None, choices=["N1", "N2"],
                    help="chỉ chạy các vai này (dùng để chạy bù)")
    ap.add_argument("--seeds", default=None,
                    help="ghi đè danh sách seed để quét, ví dụ: 7,42,101,2024,777")
    args = ap.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    from voxcpm import VoxCPM

    print(f"[{time.strftime('%H:%M:%S')}] Nạp VoxCPM2 (MPS, local_files_only=True)…", flush=True)
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                   local_files_only=True, load_denoiser=False)

    report = {}
    rp = WORK / "unified_voice_report.json"
    if rp.exists():
        report = json.loads(rp.read_text(encoding="utf-8"))

    for role, cfg in CANON.items():
        if args.role and role not in args.role:
            continue
        for lang in args.lang:
            if lang == "vi" and not args.control_vi:
                continue
            prompt = cfg["prompt"].format(lang=LANG_TAG[lang])
            text = cfg["texts"].get(lang)
            if text is None:
                continue
            seeds = cfg["seeds"] if args.sweep else [cfg["seed"]]
            if args.seeds:
                seeds = [int(s) for s in args.seeds.split(",") if s.strip()]
            target_f0 = cfg["vi_f0"]
            print(f"\n=== {role} · {lang.upper()} · quét seed {seeds} (mục tiêu F0 ≈ {target_f0} Hz) ===",
                  flush=True)
            print(f"  prompt: {prompt}", flush=True)
            takes = []
            for seed in seeds:
                torch.manual_seed(seed)
                if torch.backends.mps.is_available():
                    torch.mps.manual_seed(seed)
                t0 = time.time()
                final_text = f"({re.sub(r'[()（）]', '', prompt).strip()}){text}"
                audio = model.generate(text=final_text, cfg_value=2.0, inference_timesteps=10,
                                       normalize=False)
                x24 = norm_24k_mono(np.asarray(audio, np.float32), 48000)
                x24 = trim_silence(x24, SR_OUT)
                dur = len(x24) / SR_OUT
                f0 = measure_f0(x24, SR_OUT)
                raw = RAW_DIR / f"{role}_{lang}_s{seed}.wav"
                sf.write(str(raw), x24, SR_OUT, subtype="PCM_16")
                (RAW_DIR / f"{role}_{lang}_s{seed}.txt").write_text(text, encoding="utf-8")
                print(f"  seed {seed}: {dur:.2f}s · F0 {f0:.1f} Hz (lệch {f0 - target_f0:+.1f} Hz) "
                      f"· {time.time()-t0:.0f}s", flush=True)
                takes.append({"seed": seed, "raw": raw, "x24": x24, "f0": f0, "dur": dur})

            if lang == "vi":
                # take đối chứng: chỉ lưu số đo, không đóng gói
                key = f"{role}_vi_control"
                report[key] = {"role": role, "lang": lang, "prompt": prompt,
                               "vi_ref_f0": target_f0,
                               "takes": [{"seed": t["seed"], "f0_hz": round(t["f0"], 1),
                                          "seconds": round(t["dur"], 2),
                                          "raw": str(t["raw"].relative_to(ROOT))} for t in takes],
                               "packaged": False}
                for t in takes:
                    print(f"  [đối chứng VI] seed {t['seed']}: F0 {t['f0']:.1f} Hz "
                          f"(clip VI đang dùng: {target_f0} Hz → lệch {t['f0'] - target_f0:+.1f} Hz)",
                          flush=True)
                continue

            # chọn take gần F0 bản VI nhất (cùng prompt cho mọi ngôn ngữ)
            best = min(takes, key=lambda t: abs(t["f0"] - target_f0))
            seed = best["seed"]
            x24 = best["x24"]
            print(f"  → chọn seed {seed} (F0 {best['f0']:.1f} Hz, lệch {best['f0'] - target_f0:+.1f} Hz)",
                  flush=True)

            out_dir = ROOT / "assets" / LANG_DIR[lang]
            out_dir.mkdir(parents=True, exist_ok=True)
            name = f"{cfg['vi_clip']}_unified_s{seed}"
            out_wav = out_dir / f"{name}.wav"
            loudnorm_18lufs(x24, SR_OUT, out_wav, tag=f"{role}_{lang}")
            (out_dir / f"{name}.txt").write_text(text, encoding="utf-8")

            y, sr = sf.read(str(out_wav), dtype="float32")
            f0_final = measure_f0(y, sr)
            peak = float(np.abs(y).max())
            dur_final = len(y) / sr
            i_lufs, tp = lufs_tp(out_wav)
            print(f"  chuẩn hoá: {dur_final:.2f}s · F0 {f0_final:.1f} Hz · đỉnh {peak:.2f} · "
                  f"I {i_lufs} LUFS · TP {tp} dBFS", flush=True)

            hyp, cer = asr_cer(out_wav, text, lang)
            delta = round(f0_final - cfg["vi_f0"], 1)
            print(f"  ASR/CER ({lang}): CER {cer}%\n  ASR: {hyp[:220]}", flush=True)

            report[f"{role}_{lang}"] = {
                "role": role, "lang": lang, "seed": seed, "prompt": prompt,
                "vi_clip": cfg["vi_clip"], "vi_ref_f0": cfg["vi_f0"],
                "vi_clone_f0": cfg["vi_clone_f0"],
                "sweep": [{"seed": t["seed"], "f0_hz": round(t["f0"], 1)} for t in takes],
                "source_file": str(out_wav.relative_to(ROOT)),
                "raw": str(best["raw"].relative_to(ROOT)),
                "seconds": round(dur_final, 2), "f0_hz": round(f0_final, 1),
                "delta_vs_vi_hz": delta,
                "delta_vs_vi_semitones": round(12 * np.log2(f0_final / cfg["vi_f0"]), 2),
                "lufs": i_lufs, "tp_dbfs": tp, "peak": round(peak, 3),
                "cer_pct": cer, "asr": hyp, "packaged": True,
                "text": text,
            }
            rp.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n===== TÓM TẮT =====")
    for k, v in report.items():
        if "control" in k:
            print(f"  [đối chứng {k}]")
            for t in v.get("takes", []):
                print(f"      seed {t['seed']:>7}: F0 {t['f0_hz']:6.1f} Hz "
                      f"(lệch {t['f0_hz'] - v['vi_ref_f0']:+.1f} Hz)  {t['seconds']}s")
            continue
        if not v.get("packaged"):
            continue
        print(f"  {k:16} F0 {v['f0_hz']:6.1f} Hz  (VI {v['vi_ref_f0']} Hz, lệch {v['delta_vs_vi_hz']:+.1f} Hz / "
              f"{v['delta_vs_vi_semitones']:+.2f} nc)  CER {v.get('cer_pct', '-')}%  "
              f"{v['seconds']}s  {v['source_file']}")
    print(f"\nBáo cáo: {rp.relative_to(ROOT)}")


if __name__ == "__main__":
    import os
    main()
