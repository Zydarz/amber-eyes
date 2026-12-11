#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sản xuất audio Tập 31 — Higgs Audio v3 trên Apple Silicon (MLX). 3 ngôn ngữ.

    python3 .work/generate_higgs_prod_t31.py --lang vi --phase gen
    python3 .work/generate_higgs_prod_t31.py --lang vi --phase asr
    python3 .work/generate_higgs_prod_t31.py --lang vi --phase pick
    python3 .work/generate_higgs_prod_t31.py --lang vi --phase utmos
    python3 .work/generate_higgs_prod_t31.py --lang vi --phase finalize

    # sinh lại đúng các câu bị cổng QC chỉ đích danh:
    python3 .work/generate_higgs_prod_t31.py --lang vi --phase gen \
        --regen .work/_regen_vong1_t31.txt --variant 1 --out-dir .work/audio_s_higgs_t31_var1

Bộ điều phối (khuyến nghị theo QUY_TAC_HIGGS_MAC.md §7):
    python3 .work/run_audio_qc.py --ep 31 --lang vi --notify

PHASE TÁCH BIỆT (Rule M2 — KHÔNG nạp Higgs + Whisper + UTMOS cùng lúc trên máy 16 GB):
  --phase gen      nạp Higgs, pre-encode giọng mẫu, sinh câu (v0 hoặc take bổ sung)
  --phase asr      nạp Whisper, đo CER (main dir và/hoặc dir take)
  --phase pick     chọn take tối ưu (CER + M3b) — KHÔNG nạp model nào
  --phase utmos    nạp UTMOS, đo MOS
  --phase finalize timeline + phụ đề + dựng master + báo cáo (KHÔNG nạp model nào)

Luật áp dụng (00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md):
- M1 : pre-encode giọng mẫu 1 lần duy nhất cho mỗi vai (encode_reference_audio trong vòng lặp ⇒ leak RAM).
- M2 : mỗi phase là 1 tiến trình riêng ⇒ RAM trả lại cho hệ điều hành giữa các phase.
- M3 : cắt đuôi câm > 0,8 s @ −45 dBFS (giữ 0,3 s + fade 30 ms).
- M4 : CẤM thẻ <|emotion:...|> — text trong payload đã lọc ở export_higgs_payload.py.
- M7 : không chạy song song 2 tiến trình Higgs (wait_for_free_higgs, chờ tối đa 6 giờ rồi DỪNG).
- §4.2: seed tiền định theo (mã câu, vai, file mẫu, temperature, variant).
- G9 : đo F0 trên BẢN ĐÃ SINH (không đo trên giọng mẫu) và kiểm mọi cặp vai liền kề.

Bộ giọng mẫu: bảng gán vai RIÊNG của Tập 31 —
  .work/g9_role_map_t31.json (VI) / g9_role_map_EN_t31.json / g9_role_map_JA_t31.json
Không dùng bảng gán vai chung (g9_role_map.json) — đó là bả của Tập 26–29, gán sai N1/N2
(đã xảy ra ở Tập 30, mục 6.4 báo cáo T30). Mỗi ngôn ngữ một bộ giọng mẫu riêng
(§4.4 — cấm chép/đổi tên/ghi đè clip giữa hai bộ VI/EN/JA).
"""
import os
import sys

# --- tham số đọc TRƯỚC khi import edition (edition đọc AE_EP/AE_LANG lúc import)
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
PHASE = "gen"
for _i, _a in enumerate(sys.argv):
    if _a == "--lang" and _i + 1 < len(sys.argv):
        LANG = sys.argv[_i + 1].strip().lower()
    if _a == "--phase" and _i + 1 < len(sys.argv):
        PHASE = sys.argv[_i + 1].strip().lower()
if LANG not in ("vi", "en", "ja"):
    raise SystemExit("--lang phải là vi|en|ja")
if PHASE not in ("gen", "asr", "pick", "utmos", "finalize"):
    raise SystemExit("--phase phải là gen|asr|pick|utmos|finalize")

os.environ["AE_EP"] = os.environ.get("AE_EP", "31").strip().zfill(2)
os.environ["AE_LANG"] = LANG
os.environ["AE_AUDIO_DIR"] = "audio_s_higgs"

import gc          # noqa: E402
import hashlib     # noqa: E402
import json        # noqa: E402
import pathlib     # noqa: E402
import re          # noqa: E402
import shutil      # noqa: E402
import statistics as st  # noqa: E402
import subprocess   # noqa: E402
import time        # noqa: E402
import wave        # noqa: E402

import numpy as np  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import edition as ED              # noqa: E402
import higgs_paths as P            # noqa: E402
import vi_cer, en_cer, ja_cer      # noqa: E402

SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
LSUF = {"vi": "_VI", "en": "_EN", "ja": "_JA"}[LANG]   # hậu tố tên file báo cáo nghe (đúng quy ước Tập 30)
TAG = {"vi": "t31", "en": "EN_t31", "ja": "JA_t31"}[LANG]
CER_MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}[LANG]
ASR_LANG = {"vi": "vi", "en": "en", "ja": "ja"}[LANG]
CER_TRIGGER = {"vi": 0.15, "en": 0.02, "ja": 0.15}[LANG]

PAYLOAD_PATH = P.PAYLOAD_SRC
AUDIO_OUT = P.AUDIO_OUT
RAW_OUT = P.PROD
MANIFEST_OUT = P.TTS_MANIFEST
CER_ROWS_P = HERE / f"higgs_cer_rows_{TAG}.json"
QC_REPORT_P = HERE / f"quality_qc_utmos_ep31_{LANG}.json"
SUMMARY_P = HERE / f"_qc_summary_t31_{LANG}.json"
OUT_DIR = ED.OUT_DIR

# ---------------------------------------------------------------- bảng gán vai RIÊNG Tập 31
ROLE_MAP_PATH = HERE / (f"g9_role_map_{LANG.upper()}_t31.json" if LANG != "vi" else "g9_role_map_t31.json")

# Thư mục chứa giọng mẫu, TÁCH RIÊNG theo ngôn ngữ (§4.4).
# VI: clip nằm rải rác trong các thư mục assets/voice_ref_voxcpm2*/ — tự dò.
# EN/JA: dataset Kaggle trước, sau đó thư mục assets riêng của ngôn ngữ.
REF_DIRS = {
    "vi": [ROOT / "assets" / d for d in ("voice_ref_voxcpm2", "voice_ref_voxcpm2_dc2",
                                         "voice_ref_voxcpm2_dc3", "voice_ref_voxcpm2_g9",
                                         "voice_ref_voxcpm2_extra")],
    "en": [P.DS, ROOT / "assets" / "voice_ref_voxcpm2_en"],
    "ja": [P.DS, ROOT / "assets" / "voice_ref_voxcpm2_ja",
           ROOT / "assets" / "voice_ref_voxcpm2_ja2", ROOT / "assets" / "voice_ref_voxcpm2_ja3"],
}


def arg_val(flag, default=None):
    if flag in sys.argv and sys.argv.index(flag) + 1 < len(sys.argv):
        return sys.argv[sys.argv.index(flag) + 1]
    return default


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def raw_fname(sid, role, ref, var):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    stem = pathlib.Path(ref).stem
    return f"{a}_{b}_{k}_{role}_{stem}_t0.8_s{var}.wav"


# ---------------------------------------------------------------- giọng mẫu (M1)
def role_ref_map(roles):
    """{vai: (wav, txt)} theo bảng gán vai RIÊNG của Tập 31 + đúng ngôn ngữ."""
    m = json.loads(ROLE_MAP_PATH.read_text(encoding="utf-8"))
    out = {}
    for role in roles:
        if role not in m:
            raise SystemExit(f"Bảng gán vai {ROLE_MAP_PATH.name} không có vai {role}")
        name = m[role]
        hit = None
        for d in REF_DIRS[LANG]:
            cand = d / name
            if cand.exists():
                hit = cand
                break
        if hit is None:
            raise SystemExit(f"Thiếu giọng mẫu {LANG} {role}: {name} "
                             f"(dò trong {len(REF_DIRS[LANG])} thư mục)")
        t = hit.with_suffix(".txt")
        if not t.exists():
            raise SystemExit(f"Thiếu file .txt của giọng mẫu {role}: {t}")
        out[role] = (hit, t)
    return out


# ---------------------------------------------------------------- M3: cắt đuôi câm
def trim_silence_tail(wav_path, threshold_db=-45.0, min_tail_sec=0.8):
    """Cắt đuôi câm < −45 dBFS dài > 0,8 s, giữ lại 0,3 s + fade 30 ms."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

    total = len(data) / sr
    hop = int(sr * 0.02)
    thresh = 10.0 ** (threshold_db / 20.0)
    last = len(data)
    for i in range(len(data) - hop, 0, -hop):
        if np.sqrt(np.mean(data[i:i + hop] ** 2) + 1e-9) >= thresh:
            last = i + hop
            break
    tail = (len(data) - last) / sr
    if tail > min_tail_sec:
        keep = int(last + 0.3 * sr)
        if keep < len(data):
            t = data[:keep].copy()
            fl = int(0.03 * sr)
            if len(t) > fl:
                t[-fl:] *= np.linspace(1.0, 0.0, fl)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes((np.clip(t, -1.0, 1.0) * 32767.0).astype(np.int16).tobytes())
            return tail, total, len(t) / sr
    return 0.0, total, total


# ---------------------------------------------------------------- G9: đo F0 trên bản đã sinh
def estimate_f0(wav_path):
    """F0 trung vị theo autocorrelation (đo trên BẢN ĐÃ SINH — G9)."""
    try:
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        fl, hop = int(sr * 0.04), int(sr * 0.01)
        mn, mx = int(sr / 450), int(sr / 60)
        out = []
        for i in range(0, len(data) - fl, hop):
            f = data[i:i + fl]
            if np.std(f) < 0.01:
                continue
            c = np.correlate(f, f, mode='full')[fl - 1:]
            if len(c) <= mx:
                continue
            pk = int(np.argmax(c[mn:mx])) + mn
            if c[0] > 0 and c[pk] / c[0] > 0.4:
                out.append(sr / pk)
        return float(np.median(out)) if out else 0.0
    except Exception:
        return 0.0


def adjacent_pairs(script):
    """Các cặp vai LIỀN KỀ trong tập (G9 — cả khác giới)."""
    seq = []
    for e in script:
        if e["kind"] != "LOI":
            continue
        seq.append(ED.N_ELEMENT.get(e["id"], e["role"]))
    pairs = []
    for a, b in zip(seq, seq[1:]):
        if a != b and (a, b) not in pairs:
            pairs.append((a, b))
    return pairs


def g9_report(medians, pairs=None):
    """{cặp: nc}, g9_ok — ngưỡng ≥ 4,0 nửa cung."""
    if pairs is None:
        script = json.loads(ED.SCRIPT_JSON.read_text(encoding="utf-8"))
        pairs = adjacent_pairs(script)
    res, ok = {}, True
    for a, b in pairs:
        if a not in medians or b not in medians:
            continue
        nc = abs(12.0 * np.log2(medians[b] / medians[a]))
        res[f"{a}-{b}"] = round(nc, 2)
        ok &= nc >= 4.0
    return res, bool(ok)


# ============================================================================
# PHASE GEN — chỉ nạp Higgs
# ============================================================================
def wait_for_free_higgs(max_wait_s=6 * 3600):
    """Chặn 2 tiến trình Higgs chạy cùng lúc trên máy 16 GB (M2/M7).
    Hết giờ chờ ⇒ DỪNG HẲN (exit 1) để không làm hỏng dữ liệu."""
    me = os.getpid()
    waited = 0
    while waited < max_wait_s:
        try:
            out = subprocess.run(["pgrep", "-fl", "generate_higgs_prod"],
                                 capture_output=True, text=True).stdout.strip()
        except Exception:
            out = ""
        others = []
        for line in out.splitlines():
            try:
                pid = int(line.split()[0])
            except (ValueError, IndexError):
                continue
            if pid != me:
                others.append(line)
        if not others:
            if waited:
                print(f"  (đã chờ {waited // 60} phút cho tiến trình Higgs khác xong)", flush=True)
            return True
        print(f"  [chờ] còn {len(others)} tiến trình Higgs khác chạy ⇒ chờ để tránh tranh RAM "
              f"(đã chờ {waited // 60} phút): {others[0][:80]}", flush=True)
        time.sleep(60)
        waited += 60
    print(f"  !! hết thời gian chờ ({max_wait_s // 60} phút) — DỪNG để không chạy song song 2 tiến trình Higgs.",
          flush=True)
    raise SystemExit(1)


def phase_gen():
    variant = int(arg_val("--variant", "0"))
    regen_file = arg_val("--regen")
    out_dir = arg_val("--out-dir")
    target = pathlib.Path(out_dir) if out_dir else AUDIO_OUT
    target.mkdir(parents=True, exist_ok=True)
    RAW_OUT.mkdir(parents=True, exist_ok=True)

    # Manifest (M3b + build_audio3 dùng) — viết ở đầu để mọi phase sau đều có
    import tts_sentences as TS
    mi = TS.plan_items()
    for m in mi:
        m["file"] = fname(m["id"])
    MANIFEST_OUT.write_text(json.dumps(mi, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Manifest: {MANIFEST_OUT.name} ({len(mi)} câu)", flush=True)

    wait_for_free_higgs()

    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    items = payload["items"]
    if regen_file:
        want = {l.strip() for l in pathlib.Path(regen_file).read_text(encoding="utf-8").splitlines() if l.strip()}
        items = [it for it in items if it["id"] in want]
    print(f"GEN: sinh {len(items)} câu (variant {variant}) -> {target}", flush=True)

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    t0 = time.time()
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    print(f"Model loaded in {time.time() - t0:.2f}s", flush=True)

    roles = sorted({it["role"] for it in items})
    refs = role_ref_map(roles)
    ref_cache = {}
    for role, (wpath, tpath) in refs.items():
        codes = model.encode_reference_audio(str(wpath))
        ref_cache[role] = (codes, tpath.read_text(encoding="utf-8").strip(), wpath.name)
        print(f"  Vai {role:2s} -> {wpath.name}", flush=True)

    man_path = (target / "higgs_manifest.json") if regen_file else (AUDIO_OUT / "higgs_manifest.json")
    man = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    t_all = time.time()
    for idx, it in enumerate(items):
        sid, role, text = it["id"], it["role"], it["text"]
        out_name = fname(sid)
        dst = target / out_name
        codes, ref_text, ref_name = ref_cache[role]
        raw = RAW_OUT / raw_fname(sid, role, ref_name, variant)

        if not regen_file and dst.exists() and dst.stat().st_size > 4000 \
                and sid in man and man[sid].get("text") == text:
            print(f"  [{idx + 1:03d}/{len(items)}] {sid} ({role}) → ĐÃ CÓ", flush=True)
            continue

        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|{variant}".encode()).hexdigest()[:8], 16)
        print(f"  [{idx + 1:03d}/{len(items)}] {sid} ({role}) [seed={seed}] gen...", flush=True)
        t1 = time.time()
        res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                  temperature=0.8, top_p=0.95, seed=seed,
                                  fade_in_ms=30.0, fade_out_ms=15.0))
        gt = time.time() - t1
        audio_write(str(dst), res[0].audio, res[0].sample_rate)
        audio_write(str(raw), res[0].audio, res[0].sample_rate)
        tail, before, after = trim_silence_tail(dst)
        trim_silence_tail(raw)
        f0 = estimate_f0(dst)
        extra = f" · cắt đuôi {tail:.2f}s" if tail else ""
        print(f"      -> {out_name} F0 {f0:.1f}Hz gen {gt:.1f}s{extra}", flush=True)
        man[sid] = {"id": sid, "role": role, "ref_wav": ref_name, "text": text, "file": out_name,
                    "seed": seed, "variant": variant, "f0": f0, "gen_time": gt,
                    "dur": round(after, 3), "trim_tail": round(tail, 3)}
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"GEN xong {len(items)} câu trong {(time.time() - t_all) / 60:.1f} phút", flush=True)

    if not regen_file:
        # G9 trên bản đã sinh (đo F0 theo vai + mọi cặp vai liền kề)
        role_f0 = {}
        for v in man.values():
            if v.get("f0", 0) > 0:
                role_f0.setdefault(v["role"], []).append(v["f0"])
        medians = {k: float(np.median(v)) for k, v in role_f0.items()}
        pairs, g9_ok = g9_report(medians)
        for role, med in sorted(medians.items(), key=lambda x: x[1]):
            print(f"  Vai {role:2s}: F0 trung vị = {med:.1f} Hz (n={len(role_f0[role])})")
        for k, v in pairs.items():
            print(f"    {k:8s}: {v:5.2f} nc  {'ĐẠT' if v >= 4.0 else 'TRƯỢT'}")
        g9_path = HERE / f"g9_f0_t31_{LANG}.json"
        g9_path.write_text(json.dumps({"lang": LANG, "episode": "31", "medians": medians,
                                       "adjacent_pairs": pairs, "g9_ok": bool(g9_ok),
                                       "nguong_nc": 4.0, "do_tren_ban_doc": True},
                                      ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  G9 {'ĐẠT' if g9_ok else 'TRƯỢT'} → {g9_path.name}", flush=True)


# ============================================================================
# PHASE ASR — chỉ nạp Whisper
# ============================================================================
def phase_asr():
    dirs = [(pathlib.Path(x), x) for x in sys.argv[sys.argv.index("--dirs") + 1].split(",")] \
        if "--dirs" in sys.argv else [(AUDIO_OUT, str(AUDIO_OUT))]
    import whisper_fast as whisper
    asr_model = whisper.load_model("base", device="cpu")
    for d, label in dirs:
        man_p = d / "higgs_manifest.json"
        if not man_p.exists():
            man_p = AUDIO_OUT / "higgs_manifest.json"
        man = json.loads(man_p.read_text(encoding="utf-8"))
        rows = []
        for i, (sid, v) in enumerate(man.items()):
            p = d / fname(sid)
            if not p.exists():
                continue
            asr = asr_model.transcribe(str(p), language=ASR_LANG)["text"].strip()
            rows.append({"id": sid, "role": v["role"], "file": fname(sid), "text": v["text"],
                         "asr": asr, "cer": CER_MOD.cer_pair(v["text"], asr),
                         "f0": v.get("f0", 0.0), "variant": v.get("variant", 0),
                         "seed": v.get("seed")})
            if (i + 1) % 25 == 0:
                print(f"  [{label}] ASR {i + 1}/{len(man)}", flush=True)
        out_p = HERE / (f"higgs_cer_rows_{TAG}.json" if d == AUDIO_OUT
                        else f"higgs_cer_rows_{TAG}_{d.name}.json")
        if not rows:
            print(f"ASR {label}: KHÔNG có câu nào để đo (thư mục rỗng) -> bỏ qua", flush=True)
            continue
        out_p.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        cers = [r["cer"] for r in rows]
        print(f"ASR {label}: {len(rows)} câu | CER median {np.median(cers) * 100:.2f}% "
              f"mean {np.mean(cers) * 100:.2f}% max {np.max(cers) * 100:.1f}% -> {out_p.name}", flush=True)
        hi = [r for r in rows if r["cer"] > CER_TRIGGER]
        print(f"  vượt ngưỡng {CER_TRIGGER * 100:.0f}%: {len(hi)} câu", flush=True)
        (HERE / f"_regen_cer_{TAG}{'' if d == AUDIO_OUT else '_' + d.name}.txt").write_text(
            "\n".join(r["id"] for r in hi) + "\n", encoding="utf-8")


# ============================================================================
# PHASE PICK — không nạp model nào
# ============================================================================
def phase_pick():
    man_p = AUDIO_OUT / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))
    cer_p = HERE / f"higgs_cer_rows_{TAG}.json"
    cer_rows = json.loads(cer_p.read_text(encoding="utf-8"))
    cer_by_id = {r["id"]: r for r in cer_rows}

    def m3b(dirp):
        p = pathlib.Path(dirp) / "qc_voice_sentence.json"
        if not p.exists():
            return {}
        q = json.loads(p.read_text(encoding="utf-8"))
        return {r["id"]: r["verdict"] for r in q["items"]}

    main_verdict = m3b(AUDIO_OUT)
    variants = []
    for d in AUDIO_OUT.parent.glob(f"audio_s_higgs{SUF}_t31_var*"):
        vp = HERE / f"higgs_cer_rows_{TAG}_{d.name}.json"
        if vp.exists() and d.exists():
            variants.append((d, json.loads(vp.read_text(encoding="utf-8")), m3b(d)))
    print(f"PICK: {len(variants)} lô take", flush=True)

    changed = 0
    for d, vrows, vverdict in variants:
        for r in vrows:
            sid = r["id"]
            old = cer_by_id.get(sid)
            if not old:
                continue
            old_v = main_verdict.get(sid)
            new_v = vverdict.get(sid)
            new_ok_m3b = new_v is not None and new_v != "REGEN"
            better_cer = r["cer"] < old["cer"]
            take = new_ok_m3b if old_v == "REGEN" else (new_ok_m3b and better_cer)
            if take:
                old_cer = old["cer"]
                shutil.copy2(d / fname(sid), AUDIO_OUT / fname(sid))
                man[sid].update({"seed": r.get("seed"), "variant": r.get("variant", 1),
                                  "f0": r.get("f0", man[sid].get("f0", 0.0))})
                old.update({"cer": r["cer"], "asr": r["asr"], "f0": r.get("f0", old["f0"])})
                changed += 1
                print(f"  {sid}: nhận take {r.get('variant', 1)} | CER {old_cer * 100:.2f}%→"
                      f"{r['cer'] * 100:.2f}% | M3B {old_v}→{new_v}", flush=True)
            elif new_v is None:
                print(f"  {sid}: take chưa đo M3b ⇒ giữ bản gốc (M3b {old_v})", flush=True)
    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    cer_p.write_text(json.dumps(cer_rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"PICK: đổi {changed} câu", flush=True)


# ============================================================================
# PHASE UTMOS — chỉ nạp UTMOS
# ============================================================================
def phase_utmos():
    import utmosv2
    model = utmosv2.create_model(pretrained=True)
    cer_p = HERE / f"higgs_cer_rows_{TAG}.json"
    rows = json.loads(cer_p.read_text(encoding="utf-8"))
    scores = []
    for i, r in enumerate(rows):
        p = AUDIO_OUT / r["file"]
        if not p.exists():
            r["utmos"] = 0.0
            continue
        try:
            s = float(model.predict(input_path=str(p), device="cpu", verbose=False))
        except Exception as e:      # noqa: BLE001
            print(f"  !! UTMOS lỗi {r['file']}: {e}", flush=True)
            s = 0.0
        r["utmos"] = s
        scores.append(s)
        if (i + 1) % 25 == 0:
            print(f"  UTMOS {i + 1}/{len(rows)}", flush=True)
    valid = [s for s in scores if s > 0]
    cer_p.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    QC_REPORT_P.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    if valid:
        print(f"UTMOS: TB {np.mean(valid):.2f}/5.0 (min {np.min(valid):.2f}, max {np.max(valid):.2f}) "
              f"{'ĐẠT' if np.mean(valid) >= 3.0 else 'CẢNH BÁO < 3.0'}", flush=True)
    else:
        print("UTMOS: KHÔNG có mẫu hợp lệ!", flush=True)


# ============================================================================
# PHASE FINALIZE — timeline + srt + master + báo cáo (không nạp model)
# ============================================================================
def phase_finalize():
    cer_rows = json.loads((HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))
    man = json.loads((AUDIO_OUT / "higgs_manifest.json").read_text(encoding="utf-8"))

    import tts_sentences as TS
    manifest_items = TS.plan_items()
    for m in manifest_items:
        m["file"] = fname(m["id"])
    MANIFEST_OUT.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=1), encoding="utf-8")

    env = os.environ.copy()
    env["AE_EP"] = "31"
    env["AE_LANG"] = LANG
    env["AE_AUDIO_DIR"] = "audio_s_higgs"
    r = subprocess.run([sys.executable, str(HERE / "build_audio3.py")], env=env)
    if r.returncode != 0:
        print("!! build_audio3.py thất bại", flush=True)
        sys.exit(1)
    subprocess.run([sys.executable, str(HERE / "subtitles.py")], env=env, check=True)

    master_mp3 = OUT_DIR / f"Tap31{SUF}_master.mp3"
    master_wav = HERE / f"audio_master{SUF}_t31.wav"
    if master_wav.exists():
        shutil.copy2(master_wav, OUT_DIR / f"Tap31{SUF}_master.wav")

    # timeline do build_audio3 ghi (đo thật từ WAV)
    tl = json.loads((HERE / f"timeline_s{SUF}_t31.json").read_text(encoding="utf-8"))
    items_tl = tl["items"]
    total = tl["total"]
    gaps = [b["start"] - a["end"] for a, b in zip(items_tl, items_tl[1:]) if a["act"] == b["act"]]
    med_gap = st.median(gaps) if gaps else 0.0
    short_gap = sum(x < 0.40 for x in gaps) / len(gaps) if gaps else 0.0

    ebur = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(master_mp3),
                           "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True)
    o = ebur.stderr
    i_all = re.findall(r'Integrated loudness:\s+I:\s+([-\d\.]+)\s+LUFS', o)
    tp_all = re.findall(r'True peak:\s+Peak:\s+([-\d\.]+)\s+dBFS', o)
    lra_all = re.findall(r'LRA:\s+([-\d\.]+)\s+LU', o)
    int_l = i_all[-1] if i_all else "?"
    tp = tp_all[-1] if tp_all else "?"
    lra = lra_all[-1] if lra_all else "?"
    print(f"EBUR128: {int_l} LUFS | TP {tp} dBFS | LRA {lra} LU | {total:.1f}s", flush=True)
    print(f"A13: trung vị nghỉ {med_gap:.2f}s · <0,40s {short_gap:.0%}", flush=True)

    cers = [r["cer"] for r in cer_rows] or [0.0]
    moss = [r.get("utmos", 0.0) for r in cer_rows if r.get("utmos", 0.0) > 0]
    can = [f"# Câu cần nghe — Tập 31 ({LANG.upper()}) (Higgs Audio v3) — {time.strftime('%d/%m/%Y')}\n",
           f"Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31{SUF}/xuat_ban/Tap31{SUF}_master.mp3` · "
           f"{total:.1f} s (~{total / 60:.1f} min) · {len(items_tl)} câu\n",
           "| Mốc | Câu | Vai | CER | MOS | Câu gốc | ASR nghe được | Ghi chú |",
           "|---|---|---|---:|---:|---|---|---|"]
    tmap = {it["id"]: it["start"] for it in items_tl}
    for sid in sorted(tmap, key=lambda x: tmap[x]):
        r = next((x for x in cer_rows if x["id"] == sid), None)
        if not r:
            continue
        c, mos = r["cer"], r.get("utmos", 0.0)
        if c > CER_TRIGGER or mos < 3.0:
            s0 = tmap[sid]
            can.append(f"| {int(s0 // 60)}:{s0 % 60:05.2f} | {sid} | {r['role']} | {c * 100:.1f}% | {mos:.2f} | "
                       f"{r['text'].replace('|', '&#124;')} | {r['asr'].replace('|', '&#124;')} | Nghe xác nhận |")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / f"CanNghe_Tap31{LSUF}_higgs.md").write_text("\n".join(can) + "\n", encoding="utf-8")

    role_f0 = {}
    for r in cer_rows:
        if r.get("f0", 0) > 0:
            role_f0.setdefault(r["role"], []).append(r["f0"])
    medians = {k: float(np.median(v)) for k, v in role_f0.items()}
    pairs, g9_ok = g9_report(medians)
    SUMMARY_P.write_text(json.dumps({
        "episode": "31", "lang": LANG, "sentences": len(cer_rows),
        "cer_median": round(float(np.median(cers)) * 100, 3),
        "cer_mean": round(float(np.mean(cers)) * 100, 3),
        "cer_max": round(float(np.max(cers)) * 100, 3),
        "cer_trigger_pct": CER_TRIGGER * 100,
        "utmos_mean": round(float(np.mean(moss)), 3) if moss else 0,
        "utmos_min": round(float(np.min(moss)), 3) if moss else 0,
        "utmos_max": round(float(np.max(moss)), 3) if moss else 0,
        "f0_medians": {k: round(v, 1) for k, v in medians.items()},
        "g9_pairs": pairs, "g9_ok": bool(g9_ok),
        "timeline_total": round(total, 3),
        "pause_median": round(med_gap, 3), "pause_short_pct": round(short_gap * 100, 1),
        "lufs": int_l, "true_peak": tp, "lra": lra,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"FINALIZE xong: CER median {np.median(cers) * 100:.2f}% · "
          f"MOS {np.mean(moss) if moss else 0:.2f} · {total:.1f}s · G9 {'ĐẠT' if g9_ok else 'TRƯỢT'}", flush=True)


if __name__ == "__main__":
    {"gen": phase_gen, "asr": phase_asr, "pick": phase_pick,
     "utmos": phase_utmos, "finalize": phase_finalize}[PHASE]()
