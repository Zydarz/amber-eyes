#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mix & master audio TikTok TẬP 13 — 6 clip × 3 ngôn ngữ (VI/EN/JA).

Tuân thủ:
- KE_HOACH_TIKTOK.md (BGM chỉ dùng MiniMax Music, SFX tự tổng hợp)
- AGENTS.md A1/V4 (không câm tuyệt đối > 0.3 s), A7 (loudnorm 2 lượt I=-16 TP=-1.5 LRA=11)
- H30/H31: lưu VOICE STEM riêng (<clip>_voice_stem.mp3) — ASR/timeline sau này đo trên stem.
- L3: in số đo thật từng clip (dur, LUFS, TP, sample peak).

Dùng:
    /Users/duonganhhai/ai/.venv/bin/python .work/build_tiktok_master_audio_tk13.py
"""
import json
import pathlib
import subprocess
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 48000
HEAD_PAD = 0.20
TAIL_PAD = 0.90

LANG_DIRS = {
    "vi": {
        "audio_src": HERE / "audio_s_tk_t13_vi",
        "manifest": HERE / "audio_s_tk_t13_vi/manifest_tk_t13_vi.json",
        "spec": ROOT / "02_SAN_XUAT/TIKTOK/Tap13/SPEC_AUDIO_CLIP_TAP13.json",
        "out_dir": ROOT / "02_SAN_XUAT/TIKTOK/Tap13",
    },
    "en": {
        "audio_src": HERE / "audio_s_tk_t13_en",
        "manifest": HERE / "audio_s_tk_t13_en/manifest_tk_t13_en.json",
        "spec": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_EN/SPEC_AUDIO_CLIP_TAP13.json",
        "out_dir": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_EN",
    },
    "ja": {
        "audio_src": HERE / "audio_s_tk_t13_ja",
        "manifest": HERE / "audio_s_tk_t13_ja/manifest_tk_t13_ja.json",
        "spec": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_JA/SPEC_AUDIO_CLIP_TAP13.json",
        "out_dir": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_JA",
    },
}


def read_audio_48k_mono(path):
    p = subprocess.run(
        ["ffmpeg", "-y", "-i", str(path), "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True)
    return np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def generate_subtle_ambience(N):
    rng = np.random.default_rng(12)
    white = rng.standard_normal(N)
    pink = np.zeros(N, dtype=np.float32)
    for i in range(1, N):
        pink[i] = 0.95 * pink[i - 1] + 0.05 * white[i]
    pink /= (np.max(np.abs(pink)) + 1e-6)
    t = np.arange(N) / SR
    drone = 0.5 * np.sin(2 * np.pi * 55.0 * t) + 0.3 * np.sin(2 * np.pi * 110.0 * t)
    amb = (0.7 * pink + 0.3 * drone).astype(np.float32)
    amb /= (np.max(np.abs(amb)) + 1e-6)
    amb *= 10.0 ** (-42.0 / 20.0)   # bed -42 dBFS
    fade = int(0.15 * SR)
    if N > 2 * fade:
        amb[:fade] *= np.linspace(0, 1, fade)
        amb[-fade:] *= np.linspace(1, 0, fade)
    return amb


def measure_loudnorm(path):
    p = subprocess.run(
        ["ffmpeg", "-i", str(path), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], stderr=subprocess.PIPE, text=True, check=True)
    j = p.stderr[p.stderr.rfind("{"):p.stderr.rfind("}") + 1]
    d = json.loads(j)
    return float(d["input_i"]), float(d["input_tp"]), float(d["input_lra"]), float(d["input_thresh"]), float(d["target_offset"])


def two_pass_loudnorm(in_wav, out_wav, out_mp3):
    i, tp, lra, thresh, offset = measure_loudnorm(in_wav)
    ceiling = -1.5
    for attempt in range(3):
        subprocess.run([
            "ffmpeg", "-y", "-i", str(in_wav),
            "-af", (f"loudnorm=I=-16:TP={ceiling}:LRA=11:measured_I={i}:measured_TP={tp}:"
                    f"measured_LRA={lra}:measured_thresh={thresh}:offset={offset}:linear=true,"
                    f"alimiter=limit={ceiling}dB:attack=5:release=50:level=disabled:latency=1"),
            "-ar", str(SR), "-ac", "2", str(out_wav),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        i2, tp2, _, _, _ = measure_loudnorm(out_wav)
        if tp2 <= -1.5 + 0.05:
            break
        print(f"      [TP RETRY] measured TP={tp2:+.2f} > -1.5 → hạ trần còn {ceiling-0.4:.1f}")
        ceiling -= 0.4

    subprocess.run(["ffmpeg", "-y", "-i", str(out_wav), "-c:a", "libmp3lame", "-b:a", "256k", str(out_mp3)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return i2, tp2


def sample_peak(path):
    p = subprocess.run(["ffmpeg", "-i", str(path), "-af", "astats=metadata=1:reset=0",
                        "-f", "null", "-"], stderr=subprocess.PIPE, text=True)
    for line in p.stderr.splitlines():
        if "Peak level dB" in line:
            try:
                return float(line.split(":")[-1].strip())
            except Exception:
                pass
    return None


def line_id(l):
    return l.get("code") or l.get("clip_line_id") or l.get("id")


def build_clip(lang, cid, clip_spec, out_dir):
    src = LANG_DIRS[lang]["audio_src"]
    lines = clip_spec.get("lines", clip_spec.get("shots", []))

    segs = []
    for l in lines:
        sid = line_id(l)
        ma, k = sid.split("#")
        w = src / f"{ma}_{int(k):02d}.wav"
        if not w.exists():
            raise FileNotFoundError(f"Thiếu file câu: {w}")
        s = read_audio_48k_mono(w)
        pause = int(float(l.get("pause_after_s", l.get("pause_after", 0.5))) * SR)
        segs.append((s, pause))

    # Đệm đầu/cuối: clip TikTok cần 0,2 s trước chữ đầu và 0,9 s sau chữ cuối,
    # nếu không audio cắt ngang đúng phụ âm cuối (và dễ dưới 45 s).
    # Nền môi trường phủ kín phần đệm ⇒ không có khoảng câm tuyệt đối (A1/V4).
    lead = int(HEAD_PAD * SR)
    tail = int(TAIL_PAD * SR)
    N = lead + sum(len(s) + p for s, p in segs) + tail
    voice = np.zeros(N, dtype=np.float32)
    cur = lead
    for s, p in segs:
        voice[cur:cur + len(s)] = s
        cur += len(s) + p
    dur_s = N / SR

    # H31 — lưu VOICE STEM ngay khi dựng xong, trước khi trộn BGM
    stem_wav = HERE / f"_tk13_stem_{lang}_{cid}.wav"
    vpeak = float(np.max(np.abs(voice))) or 1.0
    vscale = min(1.0, 0.999 / vpeak)               # chỉ hạ khi sắp chạm trần (không đổi mức stem)
    with wave.open(str(stem_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((voice * vscale * 32767).astype(np.int16).tobytes())
    stem_mp3 = out_dir / f"{cid}_voice_stem.mp3"
    subprocess.run(["ffmpeg", "-y", "-i", str(stem_wav), "-c:a", "libmp3lame", "-b:a", "192k", str(stem_mp3)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    stem_wav.unlink(missing_ok=True)

    # BGM theo đúng spec của clip (A10)
    bgm_name = clip_spec.get("bgm", "bgm_piano_minimal.mp3")
    bgm_path = ROOT / "assets/bgm" / bgm_name
    if not bgm_path.exists():
        raise FileNotFoundError(f"Thiếu BGM {bgm_path}")
    bgm = read_audio_48k_mono(bgm_path)
    if len(bgm) < N:
        bgm = np.tile(bgm, int(np.ceil(N / len(bgm))))
    bgm = bgm[:N].copy()

    # Ducking theo đường bao giọng
    hop = int(0.05 * SR)
    env = np.abs(voice)
    k = max(len(env) // hop, 1)
    env = env[:k * hop].reshape(k, hop).mean(axis=1)
    env = np.repeat(env, hop)
    if len(env) < N:
        env = np.pad(env, (0, N - len(env)), mode="edge")
    env = env[:N]
    speak = env > 0.015
    gain = np.where(speak, 10 ** (-24 / 20), 10 ** (-16 / 20)).astype(np.float32)
    f = int(0.1 * SR)
    gain = np.convolve(gain, np.ones(f) / f, mode="same")
    bgm *= gain

    amb = generate_subtle_ambience(N)
    mix = (voice + bgm + amb).astype(np.float32)

    # H31/A11 #114 — WAV 16-bit PHẢI có headroom: đỉnh mix ≤ −3 dBFS. Thiếu bước này thì mẫu
    # cộng dồn chạm trần bị clip cứng ⇒ measured_TP sai ⇒ loudnorm 2 lượt cho kết quả sai.
    mpeak = float(np.max(np.abs(mix))) or 1.0
    mscale = min(1.0, 10 ** (-3 / 20) / mpeak)
    if mscale < 1.0:
        print(f"      [HEADROOM] đỉnh mix {20*np.log10(mpeak):+.2f} dBFS → hạ {20*np.log10(mscale):+.2f} dB")
    mix = mix * mscale

    raw = HERE / f"_tk13_raw_{lang}_{cid}.wav"
    st = np.column_stack((mix, mix))
    with wave.open(str(raw), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((st * 32767).astype(np.int16).tobytes())

    sp = sample_peak(raw)
    mwav = out_dir / f"master_audio_{cid}.wav"
    mmp3 = out_dir / f"master_audio_{cid}.mp3"
    lufs, tp = two_pass_loudnorm(raw, mwav, mmp3)
    raw.unlink(missing_ok=True)

    print(f"  [{lang.upper()}] {cid}: dur={dur_s:.2f}s  I={lufs:.2f} LUFS  TP={tp:.2f} dBFS  "
          f"samplePeak(raw)={sp}  voice_stem={stem_mp3.name}", flush=True)
    return {"clip": cid, "duration_s": round(dur_s, 2), "lufs": round(lufs, 2),
            "true_peak_dbfs": round(tp, 2), "raw_sample_peak_db": sp,
            "wav": mwav.name, "mp3": mmp3.name, "voice_stem": stem_mp3.name,
            "bgm": bgm_name}


def main():
    print("=" * 80)
    print("MIX & MASTER TIKTOK TẬP 13 — 6 CLIP × 3 NGÔN NGỮ")
    print("=" * 80, flush=True)
    report = {}
    for lang in ["vi", "en", "ja"]:
        cfg = LANG_DIRS[lang]
        spec = json.loads(cfg["spec"].read_text(encoding="utf-8"))
        print(f"\n=== {lang.upper()} → {cfg['out_dir']}")
        rows = []
        for cid, c in spec["clips"].items():
            rows.append(build_clip(lang, cid, c, cfg["out_dir"]))
        report[lang] = rows

    out = ROOT / "02_SAN_XUAT/TIKTOK/BaoCao_MasterAudio_Tap13_Multilingual.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nBáo cáo: {out}")
    print("=" * 80)


if __name__ == "__main__":
    main()
