#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sản xuất audio Tập 32 — VoxCPM2 trên Mac Apple Silicon (PyTorch MPS). 3 ngôn ngữ.
ENGINE THAY THẾ Higgs theo yêu cầu người dùng (10/12/2026): giọng mẫu vẫn là clip
do VoxCPM2 tạo (assets/voice_ref_voxcpm2*/ + dataset_voxcpm2_en/ja), nhưng SINH
bằng chính VoxCPM2 (Ultimate Cloning: prompt_wav + prompt_text) — KHÔNG dùng Higgs.

    /Users/duonganhhai/ai/voxcpm2_project/.venv/bin/python .work/generate_voxcpm2_prod_t32.py --lang vi
    ... --lang en | ja
    ... --lang vi --regen <ids.txt> --variant 1

Luật áp dụng (QUY_TAC_HIGGS_MAC.md áp dụng cho MỌI engine sinh từng câu):
- M1: build_prompt_cache 1 LẦN/vai (tương đương pre-encode) — không encode lại mẫu mỗi câu.
- M2: script này CHỈ sinh WAV rồi thoát — QC (Whisper/UTMOS/M3b) chạy tiến trình riêng.
- M3: cắt đuôi câm > 0,8 s @ −45 dBFS (giữ 0,3 s + fade 30 ms).
- L11: ghi status.json mỗi câu cho watchdog kiểm tra ≤30 phút/lần.
- Seed tiền định theo (mã câu, vai, file mẫu, variant) -> torch.manual_seed trước mỗi câu.
Đầu ra: .work/audio_s_voxcpm2_t32[_EN|_JA]/sXX_YY_ZZ.wav (24 kHz 16-bit, chuẩn pipeline)
+ voxcpm2_manifest.json trong thư mục đó + cập nhật tts_manifest_*_t32.json (file/duration).
"""
import argparse
import gc
import hashlib
import json
import pathlib
import re
import time
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

ap = argparse.ArgumentParser()
ap.add_argument("--lang", default="vi", choices=["vi", "en", "ja"])
ap.add_argument("--regen", default=None, help="file danh sách mã câu cần sinh lại")
ap.add_argument("--variant", type=int, default=0)
ap.add_argument("--cfg", type=float, default=2.0)
ap.add_argument("--steps", type=int, default=10)
ap.add_argument("--limit", type=int, default=0, help="chỉ sinh N câu đầu (pilot)")
ARGS = ap.parse_args()
LANG = ARGS.lang
SUF = "" if LANG == "vi" else "_" + LANG.upper()

MANIFEST_SRC = HERE / f"tts_manifest{SUF}_t32.json"
OFFICIAL_MANIFEST = MANIFEST_SRC
AUDIO_OUT = HERE / f"audio_s_voxcpm2{SUF}_t32"
AUDIO_OUT.mkdir(parents=True, exist_ok=True)
STATUS = HERE / f"voxcpm2_t32_{LANG}.status.json"

VI_REF_DIRS = [
    ROOT / "assets" / "voice_ref_voxcpm2",
    ROOT / "assets" / "voice_ref_voxcpm2_dc2",
    ROOT / "assets" / "voice_ref_voxcpm2_dc3",
    ROOT / "assets" / "voice_ref_voxcpm2_g9",
    ROOT / "assets" / "voice_ref_voxcpm2_extra",
]
EN_DS = HERE / "kaggle_higgs" / "dataset_voxcpm2_en"
JA_DS = HERE / "kaggle_higgs" / "dataset_voxcpm2_ja"


def role_ref_map():
    m = json.loads((HERE / f"g9_role_map{SUF}.json").read_text(encoding="utf-8"))
    out = {}
    for role in ("H", "D", "C", "N1", "N2"):
        name = m[role]
        if LANG == "vi":
            hit = None
            for d in VI_REF_DIRS:
                if (d / name).exists():
                    hit = d / name
                    break
            if hit is None:
                raise SystemExit(f"Thiếu giọng mẫu VI {role}: {name}")
            w = hit
        else:
            w = (EN_DS if LANG == "en" else JA_DS) / name
            if not w.exists():
                raise SystemExit(f"Thiếu giọng mẫu {LANG.upper()} {role}: {w}")
        t = w.with_suffix(".txt")
        if not t.exists():
            raise SystemExit(f"Thiếu file .txt của giọng mẫu {role}: {t}")
        out[role] = (w, t)
    return out


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def trim_silence_head(wav_path, threshold_db=-45.0, min_head_sec=0.5):
    """VoxCPM2 hay thêm câm đầu 0,5–1,3 s (đo pilot 10/12/2026) — cắt như M3b TRIM."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    hop = int(sr * 0.02)
    thresh = 10.0 ** (threshold_db / 20.0)
    first = 0
    for i in range(0, len(data) - hop, hop):
        if np.sqrt(np.mean(data[i:i + hop] ** 2) + 1e-9) >= thresh:
            first = i
            break
    lead = first / sr
    if lead > min_head_sec:
        keep_from = max(0, first - int(0.1 * sr))
        trimmed = data[keep_from:].copy()
        fl = int(0.03 * sr)
        if len(trimmed) > fl:
            trimmed[:fl] *= np.linspace(0.0, 1.0, fl)
        with wave.open(str(wav_path), "wb") as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
            wf.writeframes((np.clip(trimmed, -1, 1) * 32767).astype(np.int16).tobytes())
        return lead, len(trimmed) / sr
    return 0.0, len(data) / sr


def trim_silence_tail(wav_path, threshold_db=-45.0, min_tail_sec=0.8):
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        frames = wf.readframes(wf.getnframes())
        data = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    total_dur = len(data) / sr
    hop = int(sr * 0.02)
    thresh = 10.0 ** (threshold_db / 20.0)
    last_active = len(data)
    for i in range(len(data) - hop, 0, -hop):
        chunk = data[i:i + hop]
        if np.sqrt(np.mean(chunk ** 2) + 1e-9) >= thresh:
            last_active = i + hop
            break
    tail_dur = (len(data) - last_active) / sr
    if tail_dur > min_tail_sec:
        keep = int(last_active + 0.3 * sr)
        if keep < len(data):
            trimmed = data[:keep].copy()
            fl = int(0.03 * sr)
            if len(trimmed) > fl:
                trimmed[-fl:] *= np.linspace(1.0, 0.0, fl)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
                wf.writeframes((np.clip(trimmed, -1, 1) * 32767).astype(np.int16).tobytes())
            return tail_dur, total_dur, len(trimmed) / sr
    return 0.0, total_dur, total_dur


def estimate_f0(wav_path):
    try:
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        frame_len, hop_len = int(sr * 0.04), int(sr * 0.01)
        min_lag, max_lag = int(sr / 450), int(sr / 60)
        f0s = []
        for i in range(0, len(data) - frame_len, hop_len):
            fr = data[i:i + frame_len]
            if np.std(fr) < 0.01:
                continue
            corr = np.correlate(fr, fr, mode="full")[len(fr) - 1:]
            if len(corr) <= max_lag:
                continue
            pk = int(np.argmax(corr[min_lag:max_lag])) + min_lag
            if corr[0] > 0 and corr[pk] / corr[0] > 0.4:
                f0s.append(sr / pk)
        return float(np.median(f0s)) if f0s else 0.0
    except Exception:
        return 0.0


def write_status(state):
    STATUS.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    import torch
    import torchaudio
    from voxcpm import VoxCPM

    items = json.loads(MANIFEST_SRC.read_text(encoding="utf-8"))
    if ARGS.regen:
        want = {l.strip() for l in pathlib.Path(ARGS.regen).read_text(encoding="utf-8").splitlines() if l.strip()}
        items = [it for it in items if it["id"] in want]
    if ARGS.limit:
        items = items[:ARGS.limit]
    print(f"VoxCPM2 Tap32 {LANG.upper()}: {len(items)} câu, variant={ARGS.variant}, cfg={ARGS.cfg}, steps={ARGS.steps}", flush=True)

    t0 = time.time()
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", optimize=False, device="mps",
                                   load_denoiser=False, local_files_only=True)
    print(f"Nạp mô hình xong {time.time()-t0:.1f}s", flush=True)
    tts = model.tts_model
    sr48 = int(getattr(tts, "sample_rate", 48000))

    # TextNormalizer như wrapper (số/dạng viết EN...) — áp cho target text
    normalizer = None
    try:
        from voxcpm.utils.text_normalize import TextNormalizer
        normalizer = TextNormalizer()
    except Exception as e:
        print(f"CẢNH BÁO: không có TextNormalizer ({e}) — dùng text thô", flush=True)

    refs = role_ref_map()
    caches = {}
    for role, (wp, tp) in refs.items():
        t_ref = tp.read_text(encoding="utf-8").strip()
        te = time.time()
        caches[role] = (tts.build_prompt_cache(prompt_text=t_ref, prompt_wav_path=str(wp)), wp.name)
        print(f"  Vai {role:2s} -> {wp.name} (build cache {time.time()-te:.1f}s)", flush=True)

    man_path = AUDIO_OUT / "voxcpm2_manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    t_start_all = time.time()
    done = skipped = 0
    for idx, it in enumerate(items):
        sid, role = it["id"], it["role"]
        text_raw = re.sub(r"<\|[^|]*\|>", "", it["text"]).strip()  # bỏ thẻ Higgs nếu còn
        out_name = fname(sid) if ARGS.variant == 0 else fname(sid).replace(".wav", f"_v{ARGS.variant}.wav")
        dst = AUDIO_OUT / out_name
        cache, ref_name = caches[role]
        if not ARGS.regen and dst.exists() and dst.stat().st_size > 4000 \
                and man.get(sid, {}).get("text") == text_raw:
            skipped += 1
            continue
        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|cfg{ARGS.cfg}|v{ARGS.variant}".encode()).hexdigest()[:8], 16)
        torch.manual_seed(seed)
        text = normalizer.normalize(text_raw) if normalizer else text_raw
        ts = time.time()
        wav_t, _, _ = next(tts._generate_with_prompt_cache(
            target_text=text, prompt_cache=cache, min_len=2, max_len=2000,
            inference_timesteps=ARGS.steps, cfg_value=ARGS.cfg,
            retry_badcase=True, retry_badcase_max_times=3, retry_badcase_ratio_threshold=6.0,
            streaming=False))
        gen_t = time.time() - ts
        audio = wav_t.squeeze(0).cpu().numpy().astype(np.float32)
        # 48k -> 24k chuẩn pipeline
        a24 = torchaudio.functional.resample(torch.from_numpy(audio), sr48, 24000).numpy()
        peak = float(np.max(np.abs(a24))) if len(a24) else 0.0
        if peak > 0.99:
            a24 = a24 * (0.99 / peak)
        with wave.open(str(dst), "wb") as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(24000)
            wf.writeframes((np.clip(a24, -1, 1) * 32767).astype(np.int16).tobytes())
        lead_trim, _ = trim_silence_head(dst)
        tail, before, after = trim_silence_tail(dst)
        f0 = estimate_f0(dst)
        done += 1
        chars = max(len(text_raw), 1)
        warn = " ⚠ QUÁ NGẮN/DÀI bất thường" if not (0.35 < after / (chars / 12.0) < 3.0) else ""
        print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) dur={after:.2f}s (raw {before:.2f}) F0={f0:.0f}Hz gen={gen_t:.1f}s trim={tail:.2f}s{warn}", flush=True)
        man[sid if ARGS.variant == 0 else f"{sid}@v{ARGS.variant}"] = {"id": sid, "role": role, "ref_wav": ref_name, "text": text_raw, "file": out_name,
                    "seed": seed, "variant": ARGS.variant, "cfg": ARGS.cfg, "steps": ARGS.steps,
                    "f0": round(f0, 1), "gen_time": round(gen_t, 1), "dur": round(after, 3),
                    "trim_tail": round(tail, 3), "trim_head": round(lead_trim, 3),
                    "engine": "VoxCPM2-ultimate-cloning"}
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        el = time.time() - t_start_all
        rate = el / max(done, 1)
        write_status({"lang": LANG, "total": len(items), "done": done, "skipped": skipped,
                      "current": sid, "elapsed_s": round(el, 1), "eta_s": round(rate * (len(items) - idx - 1), 1),
                      "updated": time.strftime("%Y-%m-%d %H:%M:%S")})

    del model, caches
    gc.collect()
    # cập nhật manifest chính thức (build_audio3/qc đọc): file + duration_s
    m = json.loads(OFFICIAL_MANIFEST.read_text(encoding="utf-8"))
    for it2 in m:
        rec = man.get(it2["id"])
        if rec:
            it2["file"] = fname(it2["id"])  # tên chuẩn — bản thay thế nằm ở file chuẩn, không phải *_vN
            it2["duration_s"] = rec["dur"]
    OFFICIAL_MANIFEST.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    # G9
    role_f0 = {}
    for r in man.values():
        if r.get("f0", 0) > 0:
            role_f0.setdefault(r["role"], []).append(r["f0"])
    medians = {k: float(np.median(v)) for k, v in role_f0.items()}
    g9 = HERE / f"g9_f0_voxcpm2_t32_{LANG}.json"
    g9.write_text(json.dumps({"lang": LANG, "episode": "32", "engine": "VoxCPM2",
                              "medians": medians, "n": {k: len(v) for k, v in role_f0.items()}},
                             ensure_ascii=False, indent=1), encoding="utf-8")
    write_status({"lang": LANG, "total": len(items), "done": done, "skipped": skipped,
                  "finished": True, "elapsed_s": round(time.time() - t_start_all, 1),
                  "updated": time.strftime("%Y-%m-%d %H:%M:%S")})
    print(f"HOÀN TẤT sinh Tap32 {LANG.upper()}: mới {done} · bỏ qua (đã có) {skipped} · F0 trung vị {medians}", flush=True)
    print(f"G9: {g9} · Pha QC (M3b/Whisper/UTMOS/head) chạy TIẾN TRÌNH RIÊNG (M2).", flush=True)


if __name__ == "__main__":
    main()
