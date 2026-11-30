#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sản xuất audio Tập 31 — Higgs Audio v3 trên Apple Silicon (MLX). 3 ngôn ngữ.

    AE_EP=30 AE_LANG=vi python3 .work/generate_higgs_prod_t31.py
    AE_EP=30 AE_LANG=en python3 .work/generate_higgs_prod_t31.py
    AE_EP=30 AE_LANG=ja python3 .work/generate_higgs_prod_t31.py

    # sinh lại đúng các câu bị cổng M3b chỉ đích danh (regen_ids.txt):
    AE_EP=30 AE_LANG=vi python3 .work/generate_higgs_prod_t31.py --regen .work/audio_s_higgs_t31/regen_ids.txt --variant 1

Luật áp dụng (00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md):
- M1 : pre-encode giọng mẫu 1 lần duy nhất cho mỗi vai (encode_reference_audio trong vòng lặp ⇒ leak RAM).
- M2 : script này CHỈ sinh WAV rồi thoát — pha QC (Whisper + UTMOS) chạy ở tiến trình riêng sau đó.
- M3 : cắt đuôi câm > 0,8 s @ −45 dBFS (giữ 0,3 s + fade 30 ms).
- M4 : CẤM thẻ <|emotion:...|> — text trong payload đã lọc ở export_higgs_payload.py.
- §4.2: seed tiền định theo (mã câu, vai, file mẫu, temperature, variant).
- G9 : đo F0 trên BẢN ĐÃ SINH (không đo trên giọng mẫu) và kiểm mọi cặp vai liền kề.

Bộ giọng mẫu: .work/g9_role_map.json (VI) / _EN / _JA — mỗi ngôn ngữ một bảng riêng (§4.4).
"""
import os
import sys

os.environ.setdefault("AE_EP", "31")

import gc
import hashlib
import json
import pathlib
import subprocess
import time
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import edition as ED          # noqa: E402
import higgs_paths as P      # noqa: E402

LANG = P.LANG
if LANG not in ("vi", "en", "ja"):
    raise SystemExit("AE_LANG phải là vi | en | ja")

PAYLOAD_PATH = P.PAYLOAD_SRC
AUDIO_OUT = P.AUDIO_OUT
AUDIO_OUT.mkdir(parents=True, exist_ok=True)
RAW_OUT = P.PROD
RAW_OUT.mkdir(parents=True, exist_ok=True)

OUT_DIR = ED.OUT_DIR
OUT_DIR.mkdir(parents=True, exist_ok=True)

MANIFEST_OUT = HERE / ("tts_manifest_t31.json" if LANG == "vi" else f"tts_manifest_{LANG.upper()}_t31.json")

# ---------------------------------------------------------------- giọng mẫu (M1)
# Mỗi ngôn ngữ một bảng gán vai riêng (§4.4). VI: clip nằm rải rác trong các thư mục
# assets/voice_ref_voxcpm2*/ — tên lấy từ g9_role_map.json, tự dò thư mục chứa file.
VI_REF_DIRS = [
    ROOT / "assets" / "voice_ref_voxcpm2",
    ROOT / "assets" / "voice_ref_voxcpm2_dc2",
    ROOT / "assets" / "voice_ref_voxcpm2_dc3",
    ROOT / "assets" / "voice_ref_voxcpm2_g9",
    ROOT / "assets" / "voice_ref_voxcpm2_extra",
]


def role_ref_map():
    """{vai: (đường dẫn wav, đường dẫn txt)} theo bảng gán vai của ĐÚNG ngôn ngữ."""
    m = json.loads(P.ROLE_MAP.read_text(encoding="utf-8"))
    out = {}
    for role in ("H", "D", "C", "N1", "N2"):
        name = m[role]
        if P.FOREIGN:
            d = P.DS
            w = d / name
            t = d / name.replace(".wav", ".txt")
            if not w.exists():
                raise SystemExit(f"Thiếu giọng mẫu {role}: {w}")
        else:
            hit = None
            for d in VI_REF_DIRS:
                cand = d / name
                if cand.exists():
                    hit = cand
                    break
            if hit is None:
                raise SystemExit(f"Thiếu giọng mẫu VI {role}: {name} (dò trong {len(VI_REF_DIRS)} thư mục)")
            w = hit
            t = hit.with_suffix(".txt")
        if not t.exists():
            raise SystemExit(f"Thiếu file .txt của giọng mẫu {role}: {t}")
        out[role] = (w, t)
    return out


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def raw_fname(sid, role, ref, var):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    stem = pathlib.Path(ref).stem
    return f"{a}_{b}_{k}_{role}_{stem}_t0.8_s{var}.wav"


# ---------------------------------------------------------------- M3: cắt đuôi câm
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
        rms = np.sqrt(np.mean(chunk ** 2) + 1e-9)
        if rms >= thresh:
            last_active = i + hop
            break

    tail_dur = (len(data) - last_active) / sr
    if tail_dur > min_tail_sec:
        keep_samples = int(last_active + 0.3 * sr)
        if keep_samples < len(data):
            trimmed = data[:keep_samples].copy()
            fade_len = int(0.03 * sr)
            if len(trimmed) > fade_len:
                trimmed[-fade_len:] *= np.linspace(1.0, 0.0, fade_len)
            int_data = (np.clip(trimmed, -1.0, 1.0) * 32767.0).astype(np.int16)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(int_data.tobytes())
            return tail_dur, total_dur, len(trimmed) / sr
    return 0.0, total_dur, total_dur


def estimate_f0(wav_path):
    """F0 trung vị theo autocorrelation (đo trên bản đã sinh — G9)."""
    try:
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            frames = wf.readframes(wf.getnframes())
            data = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        frame_len = int(sr * 0.04)
        hop_len = int(sr * 0.01)
        f0_list = []
        min_lag = int(sr / 450)
        max_lag = int(sr / 60)
        for i in range(0, len(data) - frame_len, hop_len):
            frame = data[i:i + frame_len]
            if np.std(frame) < 0.01:
                continue
            corr = np.correlate(frame, frame, mode='full')
            corr = corr[len(frame) - 1:]
            if len(corr) <= max_lag:
                continue
            peak_idx = int(np.argmax(corr[min_lag:max_lag])) + min_lag
            if corr[0] > 0 and corr[peak_idx] / corr[0] > 0.4:
                f0_list.append(sr / peak_idx)
        return float(np.median(f0_list)) if f0_list else 0.0
    except Exception:
        return 0.0


def adjacent_pairs(script):
    """Các cặp vai LIỀN KỀ trong tập (G9 — cả khác giới)."""
    seq = []
    for e in script:
        if e["kind"] != "LOI":
            continue
        role = ED.N_ELEMENT.get(e["id"], e["role"])
        seq.append(role)
    pairs = []
    for a, b in zip(seq, seq[1:]):
        if a != b and (a, b) not in pairs:
            pairs.append((a, b))
    return pairs


def main():
    variant = 0
    regen_ids = None
    if "--regen" in sys.argv:
        i = sys.argv.index("--regen")
        regen_ids = [l.strip() for l in pathlib.Path(sys.argv[i + 1]).read_text(encoding="utf-8").splitlines() if l.strip()]
    if "--variant" in sys.argv:
        variant = int(sys.argv[sys.argv.index("--variant") + 1])

    print("=" * 80)
    print(f"PRODUCTION PIPELINE: HIGGS AUDIO V3 — TAP {ED.EPN} {LANG.upper()}"
          + (f" (REGEN {len(regen_ids)} câu, variant {variant})" if regen_ids else ""))
    print("=" * 80, flush=True)

    if not PAYLOAD_PATH.exists():
        print(f"Thiếu payload {PAYLOAD_PATH} — chạy export_higgs_payload.py trước.")
        sys.exit(1)

    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    items = payload["items"]
    if regen_ids is not None:
        want = set(regen_ids)
        items = [it for it in items if it["id"] in want]
        print(f"Sinh lại {len(items)} câu theo regen_ids.txt", flush=True)
    print(f"Tổng câu cần sinh: {len(items)}", flush=True)

    # ---------------------------------------------------------------- Bước 1–2
    print("\n[Bước 1/4] Nạp Higgs Audio v3 trên MLX...", flush=True)
    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write

    t0 = time.time()
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    print(f"Nạp mô hình xong {time.time()-t0:.2f}s", flush=True)

    print("\n[Bước 2/4] Pre-encode giọng mẫu (M1 — 1 lần duy nhất mỗi vai)...", flush=True)
    refs = role_ref_map()
    ref_cache = {}
    for role, (wpath, tpath) in refs.items():
        t_ref = tpath.read_text(encoding="utf-8").strip()
        t_enc = time.time()
        codes = model.encode_reference_audio(str(wpath))
        ref_cache[role] = (codes, t_ref, wpath.name)
        print(f"  Vai {role:2s} -> {wpath.name} (mã hoá {time.time()-t_enc:.2f}s)", flush=True)

    # ---------------------------------------------------------------- Bước 3: sinh
    print("\n[Bước 3/4] Sinh audio từng câu (Variant 0)...", flush=True)
    man_path = AUDIO_OUT / "higgs_manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}

    for idx, it in enumerate(items):
        sid, role, text = it["id"], it["role"], it["text"]
        out_name = fname(sid)
        dst_wav = AUDIO_OUT / out_name
        codes, ref_text, ref_name = ref_cache[role]
        raw_wav = RAW_OUT / raw_fname(sid, role, ref_name, variant)

        if regen_ids is None and dst_wav.exists() and dst_wav.stat().st_size > 4000 \
                and sid in man and man[sid].get("text") == text:
            print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) -> ĐÃ CÓ: {out_name}", flush=True)
            continue

        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|{variant}".encode()).hexdigest()[:8], 16)
        print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) [seed={seed}]: '{text[:50]}...'", flush=True)
        t_start = time.time()
        res = list(model.generate(
            text=text,
            ref_audio_codes=codes,
            ref_text=ref_text,
            temperature=0.8,
            top_p=0.95,
            seed=seed,
            fade_in_ms=30.0,
            fade_out_ms=15.0,
        ))
        gen_time = time.time() - t_start

        audio_write(str(dst_wav), res[0].audio, res[0].sample_rate)
        audio_write(str(raw_wav), res[0].audio, res[0].sample_rate)
        tail, before, after = trim_silence_tail(dst_wav)
        trim_silence_tail(raw_wav)

        f0 = estimate_f0(dst_wav)
        dur = getattr(res[0], "audio_duration", "N/A")
        extra = f" · cắt đuôi {tail:.2f}s" if tail else ""
        print(f"      -> {out_name} (dur: {dur}, F0: {f0:.1f}Hz, gen: {gen_time:.1f}s{extra})", flush=True)

        man[sid] = {
            "id": sid, "role": role, "ref_wav": ref_name, "text": text, "file": out_name,
            "seed": seed, "variant": variant, "f0": f0, "gen_time": gen_time,
            "dur": round(after, 3), "trim_tail": round(tail, 3),
        }
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")

    del model, ref_cache
    gc.collect()

    # ---------------------------------------------------------------- Bước 4: G9
    print("\n[Bước 4/4] Đo F0 theo vai & kiểm G9 (mọi cặp vai liền kề)...", flush=True)
    role_f0 = {}
    for r in man.values():
        if r.get("f0", 0) > 0:
            role_f0.setdefault(r["role"], []).append(r["f0"])
    medians = {k: float(np.median(v)) for k, v in role_f0.items()}
    for role, med in sorted(medians.items(), key=lambda x: x[1]):
        print(f"  Vai {role:2s}: F0 trung vị = {med:.1f} Hz (n={len(role_f0[role])})")

    script = json.loads(ED.SCRIPT_JSON.read_text(encoding="utf-8"))
    pairs = adjacent_pairs(script)
    g9_ok = True
    print("  Cặp vai liền kề (G9, ngưỡng ≥ 4,0 nửa cung):")
    for a, b in pairs:
        if a not in medians or b not in medians:
            continue
        nc = 12.0 * np.log2(medians[b] / medians[a])
        ok = abs(nc) >= 4.0
        g9_ok &= ok
        print(f"    {a:2s} -> {b:2s}: {abs(nc):5.2f} nc  {'ĐẠT' if ok else 'TRƯỢT'}")
    # Cặp CÙNG GIỚI (G9 của AGENTS.md) — báo cáo đầy đủ, không chặn (đã ghi nhận ở g9_role_map.json)
    print("  Cặp cùng giới (theo G9 của AGENTS.md — báo cáo):")
    for a in ("D", "H", "N2"):
        for b in ("D", "H", "N2"):
            if a >= b or a not in medians or b not in medians:
                continue
            nc = abs(12.0 * np.log2(medians[b] / medians[a]))
            print(f"    {a:2s} vs {b:2s}: {nc:5.2f} nc  {'ĐẠT' if nc >= 4.0 else 'dưới ngưỡng (đã ghi nhận)'}")

    g9_path = HERE / f"g9_f0_t31_{LANG}.json"
    g9_path.write_text(json.dumps({"lang": LANG, "episode": ED.EPN, "medians": medians,
                                   "adjacent_pairs": {f"{a}-{b}": round(abs(12.0 * np.log2(medians[b] / medians[a])), 2)
                                                     for a, b in pairs if a in medians and b in medians},
                                   "g9_ok": bool(g9_ok)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  Ghi số đo G9: {g9_path}", flush=True)

    # manifest chính thức (tên file .wav) — build_audio3.py dùng bản này
    if MANIFEST_OUT.exists():
        m = json.loads(MANIFEST_OUT.read_text(encoding="utf-8"))
        for it in m:
            it["file"] = fname(it["id"])
        MANIFEST_OUT.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Đã cập nhật manifest: {MANIFEST_OUT}", flush=True)

    print(f"\nHOÀN TẤT BƯỚC SINH — Tập {ED.EPN} {LANG.upper()}: {len(items)} câu trong lượt này.", flush=True)
    print("Pha QC (Whisper CER + UTMOS + M3b) chạy ở TIẾN TRÌNH RIÊNG — M2.", flush=True)


if __name__ == "__main__":
    main()
