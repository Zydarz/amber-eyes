#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh audio Tập 32 JA bằng VoxCPM2-MLX (mlx-community/VoxCPM2-bf16) — pilot 10/12/2026:
nhanh hơn bản MPS 1,53 lần, F0/CER/UTMOS/head-gate tương đương (xem BaoCao_Audio_VoxCPM2_Tap32.md).
Chạy bằng venv MLX: /Users/duonganhhai/ai/.venv/bin/python .work/generate_voxcpm2_mlx_t32.py --lang ja [--regen ids.txt --variant 1]
Chế độ Continuation (prompt_text+prompt_audio) tương đương Ultimate Cloning của bản MPS.
Tuân thủ như bản MPS: resume bỏ qua câu đã có, cắt câm đầu/đuôi, seed tiền định, status.json cho watchdog (M1/M2/M3, L11).
"""
import argparse, gc, hashlib, json, pathlib, re, time, wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
ap = argparse.ArgumentParser()
ap.add_argument("--lang", default="ja", choices=["vi", "en", "ja"])
ap.add_argument("--regen", default=None)
ap.add_argument("--variant", type=int, default=0)
ap.add_argument("--cfg", type=float, default=2.0)
ap.add_argument("--steps", type=int, default=10)
ARGS = ap.parse_args()
LANG = ARGS.lang
SUF = "" if LANG == "vi" else "_" + LANG.upper()
MANIFEST_SRC = HERE / f"tts_manifest{SUF}_t32.json"
AUDIO_OUT = HERE / f"audio_s_voxcpm2{SUF}_t32"
AUDIO_OUT.mkdir(parents=True, exist_ok=True)
STATUS = HERE / f"voxcpm2mlx_t32_{LANG}.status.json"
DS = HERE / "kaggle_higgs" / f"dataset_voxcpm2_{LANG}" if LANG != "vi" else None
VI_REF_DIRS = [ROOT / "assets" / "voice_ref_voxcpm2", ROOT / "assets" / "voice_ref_voxcpm2_dc2",
               ROOT / "assets" / "voice_ref_voxcpm2_dc3", ROOT / "assets" / "voice_ref_voxcpm2_g9",
               ROOT / "assets" / "voice_ref_voxcpm2_extra"]


def role_ref_map():
    m = json.loads((HERE / f"g9_role_map{SUF}.json").read_text(encoding="utf-8"))
    out = {}
    for role in ("H", "D", "C", "N1", "N2"):
        name = m[role]
        if LANG == "vi":
            hit = next((d / name for d in VI_REF_DIRS if (d / name).exists()), None)
            if hit is None:
                raise SystemExit(f"Thiếu giọng mẫu VI {role}: {name}")
            w = hit
        else:
            w = DS / name
            if not w.exists():
                raise SystemExit(f"Thiếu giọng mẫu {LANG.upper()} {role}: {w}")
        t = w.with_suffix(".txt")
        if not t.exists():
            raise SystemExit(f"Thiếu file .txt của giọng mẫu {role}: {t}")
        out[role] = (w, t)
    return out


def fname(sid):
    ma, k = sid.split("#"); a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def trim_silence_head(wav_path, threshold_db=-45.0, min_head_sec=0.5):
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    hop = int(sr * 0.02); thresh = 10.0 ** (threshold_db / 20.0); first = 0
    for i in range(0, len(data) - hop, hop):
        if np.sqrt(np.mean(data[i:i + hop] ** 2) + 1e-9) >= thresh:
            first = i; break
    lead = first / sr
    if lead > min_head_sec:
        trimmed = data[max(0, first - int(0.1 * sr)):].copy()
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
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    total_dur = len(data) / sr; hop = int(sr * 0.02); thresh = 10.0 ** (threshold_db / 20.0)
    last_active = len(data)
    for i in range(len(data) - hop, 0, -hop):
        if np.sqrt(np.mean(data[i:i + hop] ** 2) + 1e-9) >= thresh:
            last_active = i + hop; break
    tail_dur = (len(data) - last_active) / sr
    if tail_dur > min_tail_sec:
        keep = int(last_active + 0.3 * sr)
        if keep < len(data):
            trimmed = data[:keep].copy(); fl = int(0.03 * sr)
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
        min_lag, max_lag = int(sr / 450), int(sr / 60); f0s = []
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
    import mlx.core as mx
    from mlx_audio.tts.utils import load as load_model

    items = json.loads(MANIFEST_SRC.read_text(encoding="utf-8"))
    if ARGS.regen:
        want = {l.strip() for l in pathlib.Path(ARGS.regen).read_text(encoding="utf-8").splitlines() if l.strip()}
        items = [it for it in items if it["id"] in want]
    print(f"VoxCPM2-MLX Tap32 {LANG.upper()}: {len(items)} câu, variant={ARGS.variant}", flush=True)
    t0 = time.time()
    model = load_model("mlx-community/VoxCPM2-bf16")
    print(f"Nạp mô hình MLX xong {time.time()-t0:.1f}s", flush=True)
    refs = role_ref_map()
    ref_texts = {r: tp.read_text(encoding="utf-8").strip() for r, (wp, tp) in refs.items()}
    ref_names = {r: wp.name for r, (wp, tp) in refs.items()}
    ref_paths = {r: str(wp) for r, (wp, tp) in refs.items()}

    man_path = AUDIO_OUT / "voxcpm2_manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    t_start = time.time(); done = skipped = 0
    for idx, it in enumerate(items):
        sid, role = it["id"], it["role"]
        text_raw = re.sub(r"<\|[^|]*\|>", "", it["text"]).strip()
        out_name = fname(sid) if ARGS.variant == 0 else fname(sid).replace(".wav", f"_v{ARGS.variant}.wav")
        dst = AUDIO_OUT / out_name
        if ARGS.variant == 0 and not ARGS.regen and dst.exists() and dst.stat().st_size > 4000 \
                and man.get(sid, {}).get("text") == text_raw:
            skipped += 1; continue
        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_names[role]}|cfg{ARGS.cfg}|v{ARGS.variant}".encode()).hexdigest()[:8], 16)
        mx.random.seed(seed % (2**31))
        ts = time.time()
        res = next(model.generate(text=text_raw, prompt_text=ref_texts[role], prompt_audio=ref_paths[role],
                                  inference_timesteps=ARGS.steps, cfg_value=ARGS.cfg))
        gen_t = time.time() - ts
        audio = np.array(res.audio).astype(np.float32).ravel()
        sr = int(res.sample_rate)
        # resample tuyến tính đơn giản về 24k (48k -> lấy mẫu chẵn như pilot; sr khác thì nội suy)
        if sr == 48000:
            a24 = audio[::2]
        elif sr == 24000:
            a24 = audio
        else:
            n24 = int(len(audio) * 24000 / sr)
            a24 = np.interp(np.linspace(0, len(audio) - 1, n24), np.arange(len(audio)), audio).astype(np.float32)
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
        key = sid if ARGS.variant == 0 else f"{sid}@v{ARGS.variant}"
        man[key] = {"id": sid, "role": role, "ref_wav": ref_names[role], "text": text_raw, "file": out_name,
                    "seed": seed, "variant": ARGS.variant, "cfg": ARGS.cfg, "steps": ARGS.steps,
                    "f0": round(f0, 1), "gen_time": round(gen_t, 1), "dur": round(after, 3),
                    "trim_tail": round(tail, 3), "trim_head": round(lead_trim, 3),
                    "engine": "VoxCPM2-MLX-bf16-continuation"}
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) dur={after:.2f}s F0={f0:.0f}Hz gen={gen_t:.1f}s", flush=True)
        el = time.time() - t_start
        write_status({"lang": LANG, "engine": "mlx-bf16", "total": len(items), "done": done, "skipped": skipped,
                      "current": sid, "elapsed_s": round(el, 1),
                      "eta_s": round(el / max(done, 1) * (len(items) - idx - 1), 1),
                      "updated": time.strftime("%Y-%m-%d %H:%M:%S")})
    del model; gc.collect()
    m = json.loads(MANIFEST_SRC.read_text(encoding="utf-8"))
    for it2 in m:
        rec = man.get(it2["id"])
        if rec:
            it2["file"] = fname(it2["id"]); it2["duration_s"] = rec["dur"]
    MANIFEST_SRC.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    write_status({"lang": LANG, "engine": "mlx-bf16", "total": len(items), "done": done, "skipped": skipped,
                  "finished": True, "elapsed_s": round(time.time() - t_start, 1),
                  "updated": time.strftime("%Y-%m-%d %H:%M:%S")})
    print(f"HOÀN TẤT sinh MLX Tap32 {LANG.upper()}: mới {done} · bỏ qua {skipped}", flush=True)


if __name__ == "__main__":
    main()
