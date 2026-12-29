#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Production Audio Generator — Tập 54 (VI / EN / JA) dùng Higgs Audio v3 trên MLX.

THIẾT KẾ PHA TÁCH BIỆT (Rule M2 của QUY_TAC_HIGGS_MAC.md — KHÔNG được nạp
Higgs + Whisper + UTMOS cùng lúc trên máy 16 GB; sẽ swap và treo tiến trình):

  --phase gen      nạp Higgs, pre-encode giọng mẫu, sinh câu (v0 hoặc take bổ sung)
  --phase asr      nạp Whisper, đo CER (main dir và/hoặc dir take)
  --phase pick     chọn take tối ưu (CER + M3b) — KHÔNG nạp model nào
  --phase utmos    nạp UTMOS, đo MOS
  --phase finalize timeline + phụ đề + dựng master + báo cáo (KHÔNG nạp model nào)

Mỗi phase là 1 tiến trình riêng ⇒ RAM trả lại cho hệ điều hành giữa các phase.
"""
import os
import sys

LANG = "vi"
PHASE = "gen"
for i, a in enumerate(sys.argv):
    if a == "--lang" and i + 1 < len(sys.argv):
        LANG = sys.argv[i + 1].strip().lower()
    if a == "--phase" and i + 1 < len(sys.argv):
        PHASE = sys.argv[i + 1].strip().lower()
if LANG not in ("vi", "en", "ja"):
    raise SystemExit("--lang phải là vi|en|ja")
if PHASE not in ("gen", "asr", "pick", "utmos", "finalize"):
    raise SystemExit("--phase phải là gen|asr|pick|utmos|finalize")

os.environ["AE_EP"] = "54"
os.environ["AE_LANG"] = LANG
os.environ["AE_AUDIO_DIR"] = "audio_s_higgs"

import gc
import json
import time
import wave
import shutil
import hashlib
import pathlib
import subprocess
import re
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import edition as ED
import vi_cer
import en_cer
import ja_cer

SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
TAG = {"vi": "t54", "en": "EN_t54", "ja": "JA_t54"}[LANG]
CER_MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}[LANG]
ASR_LANG = {"vi": "vi", "en": "en", "ja": "ja"}[LANG]
CER_TRIGGER = {"vi": 0.15, "en": 0.02, "ja": 0.15}[LANG]

PAYLOAD_PATH = HERE / "kaggle_higgs" / f"higgs_payload{SUF}_t54.json"
AUDIO_OUT = HERE / f"audio_s_higgs{SUF}_t54"
RAW_OUT = HERE / "kaggle_higgs" / f"out_higgs_prod{SUF}_t54"
OUT_DIR = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap54{SUF}" / "xuat_ban"

CER_ROWS_P = HERE / f"higgs_cer_rows_{TAG}.json"
QC_REPORT_P = HERE / f"quality_qc_utmos_ep54_{LANG}.json"
SUMMARY_P = HERE / f"_qc_summary_t54_{LANG}.json"

# Bộ giọng mẫu VoxCPM2 — theo g9_role_map*.json của CHÍNH Tập 54. KHÔNG đổi giọng nếu chưa qua G8-G10+G12 và chưa có người dùng đồng ý (AGENTS L4/G13).
ROLE_MAP_PATH = HERE / f"g9_role_map{SUF}_t54.json"

REF_SEARCH = {
    "vi": [ROOT / "assets/voice_ref_voxcpm2_pad150", ROOT / "assets/voice_ref_voxcpm2", ROOT / "assets/voice_ref_voxcpm2_dc2",
           ROOT / "assets/voice_ref_voxcpm2_dc3", ROOT / "assets/voice_ref_voxcpm2_g9",
           ROOT / "assets/voice_ref_voxcpm2_extra", ROOT / "assets/voice_ref_voxcpm2_dc"],
    "en": [ROOT / "assets/voice_ref_voxcpm2_pad150_en", HERE / "kaggle_higgs/dataset_voxcpm2_en", ROOT / "assets/voice_ref_voxcpm2_en",
           ROOT / "assets/voice_ref_voxcpm2_en2"],
    "ja": [ROOT / "assets/voice_ref_voxcpm2_pad150_ja", HERE / "kaggle_higgs/dataset_voxcpm2_ja", ROOT / "assets/voice_ref_voxcpm2_ja",
           ROOT / "assets/voice_ref_voxcpm2_ja2", ROOT / "assets/voice_ref_voxcpm2_ja3"],
}


def role_ref_map():
    """{vai: (đường dẫn wav, đường dẫn txt)} theo bảng gán vai RIÊNG của Tập 54."""
    if not ROLE_MAP_PATH.exists():
        raise SystemExit(f"Thiếu bảng gán vai: {ROLE_MAP_PATH}")
    m = json.loads(ROLE_MAP_PATH.read_text(encoding="utf-8"))
    out = {}
    for role in ("H", "D", "C", "N1", "N2"):
        name = m[role]
        hit = None
        for d in REF_SEARCH[LANG]:
            cand = d / name
            if cand.exists():
                hit = cand
                break
        if hit is None:
            raise SystemExit(f"Thiếu giọng mẫu {role}: {name} "
                             f"(dò trong {len(REF_SEARCH[LANG])} thư mục)")
        t = hit.with_suffix(".txt")
        if not t.exists():
            raise SystemExit(f"Thiếu file .txt của giọng mẫu {role}: {t}")
        out[role] = (hit, t)
    return out


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def raw_fname(sid, role, ref, var):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"{a}_{b}_{k}_{role}_{pathlib.Path(ref).stem}_t0.8_s{var}.wav"


def arg_val(flag, default=None):
    if flag in sys.argv and sys.argv.index(flag) + 1 < len(sys.argv):
        return sys.argv[sys.argv.index(flag) + 1]
    return default


def estimate_f0(wav_path):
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
            pk = np.argmax(c[mn:mx]) + mn
            if c[0] > 0 and c[pk] / c[0] > 0.4:
                out.append(sr / pk)
        return float(np.median(out)) if out else 0.0
    except Exception:
        return 0.0


def trim_silence_tail(wav_path, threshold_db=-45.0, min_tail_sec=0.8):
    """Rule M3: cắt đuôi câm < -45 dBFS dài > 0.8s, giữ lại 0.3s + fade 30ms."""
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
                wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
                wf.writeframes((np.clip(t, -1.0, 1.0) * 32767.0).astype(np.int16).tobytes())
            print(f"      [TRIMMED] tail {tail:.2f}s -> {total:.2f}s còn {len(t)/sr:.2f}s", flush=True)


def trim_silence_lead(wav_path, keep_sec=0.15):
    """Cắt lặng ĐẦU câu do thẻ pause tạo ra, giữ lại 0,15 s. Ngưỡng câm giống M3b: max(-45 dBFS, trung vị - 30 dB)."""
    with wave.open(str(wav_path), "rb") as wf:
        pr = wf.getparams()
        d = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    sr, hop = pr.framerate, int(pr.framerate * 0.02)
    k = len(d) // hop
    db = 20 * np.log10(np.sqrt(np.mean((d[:k * hop].reshape(k, hop) / 32768.0) ** 2, axis=1)) + 1e-9)
    loud = db[db > -45]
    if not loud.size:
        return
    first = int(np.flatnonzero(db >= max(-45.0, float(np.median(loud)) - 30.0))[0]) * hop
    cut = first - int(keep_sec * sr)
    if cut > 0:
        with wave.open(str(wav_path), "wb") as wf:
            wf.setparams(pr)
            wf.writeframes(d[cut:].tobytes())


# ============================================================================
# PHASE GEN — chỉ nạp Higgs
# ============================================================================
def wait_for_free_higgs(max_wait_s=6 * 3600):
    """Chặn 2 tiến trình Higgs chạy cùng lúc trên máy 16 GB (Rule M2).
    2 model cùng lúc ⇒ swap 16 GB ⇒ cả 2 tiến trình đứng yên (deadlock).

    SỬA 08/12/2026 (Tập 43): bản cũ dừng chờ sau 3600 s rồi VẪN TIẾP TỤC sinh ⇒
    2 tiến trình cùng ghi file WAV + cùng ghi `higgs_manifest.json` (mất dòng
    manifest, đè audio). Nay: chờ tối đa 6 giờ, hết giờ thì DỪNG HẲN (exit 1)
    để báo người dùng thay vì làm hỏng dữ liệu.
    """
    import subprocess as sp
    me = os.getpid()
    waited = 0
    while waited < max_wait_s:
        try:
            out = sp.run(["pgrep", "-fl", "generate_higgs_prod"],
                         capture_output=True, text=True).stdout.strip()
        except Exception:
            out = ""
        others = []
        for line in out.splitlines():
            pid_s = line.split()[0]
            try:
                pid = int(pid_s)
            except ValueError:
                continue
            if pid != me:
                others.append(line)
        if not others:
            if waited:
                print(f"  (đã chờ {waited//60} phút cho tiến trình Higgs khác xong)", flush=True)
            return True
        print(f"  [chờ] còn {len(others)} tiến trình Higgs khác chạy ⇒ chờ để tránh tranh RAM "
              f"(đã chờ {waited//60} phút): {others[0][:80]}", flush=True)
        time.sleep(60)
        waited += 60
    print(f"  !! hết thời gian chờ ({max_wait_s//60} phút) — DỪNG để không chạy song song 2 tiến trình Higgs. "
          f"Cần người dùng kiểm tra: {others[:2]}", flush=True)
    raise SystemExit(1)


def build_payload_and_manifest():
    """Payload dựng THẲNG từ script_tap54{,_EN,_JA}.json hiện tại:
    text qua higgs_text() của export_higgs_payload (G1/G7/M4: bỏ thẻ emotion,
    thẻ ngắt chỉ giữ pause hợp lệ) + vi_numbers cho VI (G11)."""
    import export_higgs_payload as EXP
    script = json.loads((HERE / f"script_tap54{SUF}.json").read_text(encoding="utf-8"))
    n_map = {"1.09": "N1", "3.07": "N1", "4.05": "N1", "5.08": "N1"}
    pa_path = HERE / f"acting_tap54{SUF}.json"
    pa = json.loads(pa_path.read_text(encoding="utf-8")).get("_pause_after", {}) if pa_path.exists() else {}
    items = []
    for e in script:
        if e.get("kind") != "LOI":
            continue
        role = n_map.get(e["id"], e.get("role", "H"))
        for sent in e.get("sentences", []):
            txt = sent["text"]
            if LANG == "vi":
                import tts_sentences as TS
                txt = TS.vi_numbers(txt)
            txt = EXP.higgs_text(txt)
            txt = re.sub(r"<\|emotion:[^|]*\|>", "", txt).strip()
            items.append({"id": sent["id"], "role": role, "ref_wav": "", "ref_txt": "",
                          "text_plain": txt, "text": txt, "emotion": "", "emotion_tag": "",
                          "speed": None, "speed_base": None, "file": fname(sent["id"]), "display": txt})
    PAYLOAD_PATH.parent.mkdir(parents=True, exist_ok=True)
    PAYLOAD_PATH.write_text(json.dumps({"episode": "54", "lang": LANG,
        "model": "bosonai/higgs-audio-v3-tts-4b", "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Payload {len(items)} câu -> {PAYLOAD_PATH.name}", flush=True)
    return items


def phase_gen():
    variant = int(arg_val("--variant", "0"))
    regen_file = arg_val("--regen")
    out_dir = arg_val("--out-dir")
    target = pathlib.Path(out_dir) if out_dir else AUDIO_OUT
    target.mkdir(parents=True, exist_ok=True)
    RAW_OUT.mkdir(parents=True, exist_ok=True)

    build_payload_and_manifest()

    # Manifest (dùng cho M3b + build_audio3) — viết ở đầu để mọi phase sau đều có
    import tts_sentences as TS
    mi = TS.plan_items()
    for m in mi:
        m["file"] = fname(m["id"])
    (HERE / f"tts_manifest{SUF}_t54.json").write_text(
        json.dumps(mi, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Manifest: tts_manifest{SUF}_t54.json ({len(mi)} câu)", flush=True)

    wait_for_free_higgs()

    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    items = payload["items"]
    if regen_file:
        want = {l.strip() for l in pathlib.Path(regen_file).read_text(encoding="utf-8").splitlines() if l.strip()}
        items = [it for it in items if it["id"] in want]
        print(f"GEN: sinh {len(items)} câu (variant {variant}) -> {target}", flush=True)
    else:
        print(f"GEN: sinh {len(items)} câu (variant {variant}) -> {target}", flush=True)

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write
    t0 = time.time()
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    print(f"Model loaded in {time.time()-t0:.2f}s", flush=True)

    ref_cache = {}
    for role, (wpath, tpath) in role_ref_map().items():
        codes = model.encode_reference_audio(str(wpath))
        ref_cache[role] = (codes, tpath.read_text(encoding="utf-8").strip(), wpath.name)
        print(f"  Role {role:2s} -> {wpath.name}", flush=True)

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
            print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) → ĐÃ CÓ", flush=True)
            continue

        seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|{variant}|taolai2612".encode()).hexdigest()[:8], 16)
        print(f"  [{idx+1:03d}/{len(items)}] {sid} ({role}) [seed={seed}] gen...", flush=True)
        t1 = time.time()
        # 24/12/2026: EN/JA mọi lượt + VI take sinh lại (người dùng duyệt) thêm pause ĐẦU câu (thử C tiếng Việt: nghi mất chữ đầu 6/6 → 0/6).
        # `text` trong manifest giữ nguyên để CER không tính thẻ; lặng đầu > 0,5 s do M3b --fix cắt.
        say = "<|prosody:pause|> " + text if (variant > 0 or LANG in ("en", "ja")) else text
        res = list(model.generate(text=say, ref_audio_codes=codes, ref_text=ref_text,
                                  temperature=0.8, top_p=0.95, seed=seed,
                                  fade_in_ms=30.0, fade_out_ms=15.0))
        gt = time.time() - t1
        audio_write(str(dst), res[0].audio, res[0].sample_rate)
        audio_write(str(raw), res[0].audio, res[0].sample_rate)
        for f_ in (dst, raw):
            trim_silence_tail(f_)
            trim_silence_lead(f_)
        f0 = estimate_f0(dst)
        print(f"      -> {out_name} F0 {f0:.1f}Hz gen {gt:.1f}s", flush=True)
        man[sid] = {"id": sid, "role": role, "ref_wav": ref_name, "text": text, "file": out_name,
                    "seed": seed, "variant": variant, "f0": f0, "gen_time": gt}
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"GEN xong {len(items)} câu trong {(time.time()-t_all)/60:.1f} phút", flush=True)


# ============================================================================
# PHASE ASR — chỉ nạp Whisper
# ============================================================================
def phase_asr():
    if "--dirs" in sys.argv:
        dirs = [(pathlib.Path(x), x) for x in sys.argv[sys.argv.index("--dirs") + 1].split(",")]
    else:
        dirs = [(AUDIO_OUT, str(AUDIO_OUT))]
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
                print(f"  [{label}] ASR {i+1}/{len(man)}", flush=True)
        out_p = HERE / (f"higgs_cer_rows_{TAG}.json" if d == AUDIO_OUT
                        else f"higgs_cer_rows_{TAG}_{d.name}.json")
        out_p.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        if not rows:
            # Thư mục take rỗng (vòng multi-take không có câu nào cần sinh lại)
            # ⇒ không có gì để đo. Trước đây `np.max([])` ⇒ ValueError ⇒ cả chuỗi dừng.
            print(f"ASR {label}: KHÔNG có câu nào để đo (thư mục rỗng) -> bỏ qua", flush=True)
            continue
        cers = [r["cer"] for r in rows]
        print(f"ASR {label}: {len(rows)} câu | CER median {np.median(cers)*100:.2f}% "
              f"mean {np.mean(cers)*100:.2f}% max {np.max(cers)*100:.1f}% -> {out_p.name}", flush=True)
        hi = [r for r in rows if r["cer"] > CER_TRIGGER]
        print(f"  vượt ngưỡng {CER_TRIGGER*100:.0f}%: {len(hi)} câu", flush=True)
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

    # verdict M3b của dir chính
    def m3b(dirp):
        p = pathlib.Path(dirp) / "qc_voice_sentence.json"
        if not p.exists():
            return {}
        q = json.loads(p.read_text(encoding="utf-8"))
        return {r["id"]: r["verdict"] for r in q["items"]}

    main_verdict = m3b(AUDIO_OUT)
    variants = []
    for d in AUDIO_OUT.parent.glob(f"audio_s_higgs{SUF}_t54_var*"):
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
            old_bad = (old_v == "REGEN")
            # take mới CHỈ được nhận khi đã được đo M3b và không phải REGEN
            new_measured = (new_v is not None)
            new_ok_m3b = new_measured and (new_v != "REGEN")
            better_cer = r["cer"] < old["cer"]
            if old_bad:
                # câu gốc đã lỗi M3b ⇒ nhận take nếu take đo được VÀ M3b sạch
                take = new_ok_m3b
            else:
                # câu gốc M3b sạch ⇒ chỉ nhận take nếu M3b vẫn sạch VÀ CER tốt hơn
                take = new_ok_m3b and better_cer
            if take:
                old_cer = old["cer"]
                shutil.copy2(d / fname(sid), AUDIO_OUT / fname(sid))
                man[sid].update({"seed": r.get("seed"), "variant": r.get("variant", 1),
                                  "f0": r.get("f0", man[sid].get("f0", 0.0))})
                old.update({"cer": r["cer"], "asr": r["asr"], "f0": r.get("f0", old["f0"])})
                changed += 1
                print(f"  {sid}: nhận take {r.get('variant',1)} | CER {old_cer*100:.2f}%→"
                      f"{r['cer']*100:.2f}% | M3B {old_v}→{new_v}", flush=True)
            elif not new_measured:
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
        except Exception as e:
            print(f"  !! UTMOS lỗi {r['file']}: {e}", flush=True)
            s = 0.0
        r["utmos"] = s
        scores.append(s)
        if (i + 1) % 25 == 0:
            print(f"  UTMOS {i+1}/{len(rows)}", flush=True)
    valid = [s for s in scores if s > 0]
    cer_p.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    QC_REPORT_P.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"UTMOS: TB {np.mean(valid):.2f}/5.0 (min {np.min(valid):.2f}, max {np.max(valid):.2f}) "
          f"{'ĐẠT' if np.mean(valid) >= 3.0 else 'CẢNH BÁO < 3.0'}", flush=True)


# ============================================================================
# PHASE FINALIZE — timeline + srt + master + báo cáo (không nạp model)
# ============================================================================
def phase_finalize():
    import statistics as st
    cer_rows = json.loads((HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))
    man = json.loads((AUDIO_OUT / "higgs_manifest.json").read_text(encoding="utf-8"))

    import tts_sentences as TS
    manifest_items = TS.plan_items()
    for m in manifest_items:
        m["file"] = fname(m["id"])
    manifest_p = HERE / f"tts_manifest{SUF}_t54.json"
    manifest_p.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=1), encoding="utf-8")

    FIRST_VOICE = 23.0
    GAP_ACT, GAP_SPEAKER, GAP_SENT, GAP_Q, MAX_PAUSE = 2.0, 0.70, 0.35, 0.60, 2.5
    acting = json.loads(ED.EP["acting"].read_text(encoding="utf-8")) if ED.EP["acting"] and ED.EP["acting"].exists() else {}
    PAUSE_AFTER = acting.get("_pause_after", {})
    script = json.loads(ED.SCRIPT_JSON.read_text(encoding="utf-8"))
    n_map = ED.N_ELEMENT

    def dur(p):
        with wave.open(str(p), "rb") as w:
            return w.getnframes() / w.getframerate()

    durs = {sid: dur(AUDIO_OUT / fname(sid)) for sid in man}
    t = FIRST_VOICE
    items_tl, markers = [], [{"type": "INTRO", "start": 0.0, "end": 22.41}]
    acts, cur_act, pending = {}, None, None
    for e in script:
        act = e["act"]
        if cur_act is not None and act != cur_act:
            markers.append({"type": "ACT", "act": act, "start": round(t, 3), "end": round(t + GAP_ACT, 3)})
            t += GAP_ACT
            pending = None
        if act not in acts:
            acts[act] = [t, t]
        cur_act = act
        if e["kind"] == "NGHI":
            sec = min(e["sec"], MAX_PAUSE)
            markers.append({"type": "NGHI", "id": e["id"], "start": round(t, 3), "end": round(t + sec, 3), "desc": e.get("desc", "")})
            t += sec
            pending = None
        elif e["kind"] in ("SFX", "BGM"):
            markers.append({"type": e["kind"], "id": e["id"], "at": round(t, 3), "desc": e.get("desc", "")})
        else:
            role = n_map.get(e["id"], e["role"])
            if pending:
                g = GAP_SPEAKER if pending[0] != role else GAP_SENT
                if pending[1].rstrip("”\" ").endswith("?"):
                    g = max(g, GAP_Q)
                t += g
            for k, s in enumerate(e["sentences"]):
                d = durs[s["id"]]
                items_tl.append({"id": s["id"], "element": e["id"], "act": act, "role": role,
                                 "start": round(t, 3), "end": round(t + d, 3), "text": s["text"]})
                t += d
                t += PAUSE_AFTER.get(s["id"], 0.0)
                if k < len(e["sentences"]) - 1:
                    t += GAP_Q if s["text"].rstrip("”\" ").endswith("?") else GAP_SENT
            pending = (role, e["sentences"][-1]["text"])
        acts[act][1] = t

    end_voice = t
    total = end_voice + 1.0 + 5.0 + 3.0
    ED.w("timeline_s.json").write_text(json.dumps({
        "total": round(total, 3), "intro": 22.41, "items": items_tl, "markers": markers,
        "acts": {str(k): [round(a, 3), round(b, 3)] for k, (a, b) in acts.items()},
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    gaps = [b["start"] - a["end"] for a, b in zip(items_tl, items_tl[1:]) if a["act"] == b["act"]]
    med_gap = st.median(gaps)
    short_gap = sum(x < 0.40 for x in gaps) / len(gaps)
    print(f"A13: trung vị nghỉ {med_gap:.2f}s · <0,40s {short_gap:.0%}", flush=True)

    env = os.environ.copy()
    env["AE_EP"] = "54"; env["AE_LANG"] = LANG; env["AE_AUDIO_DIR"] = "audio_s_higgs"
    subprocess.run([sys.executable, str(HERE / "subtitles.py")], env=env, check=True)
    r = subprocess.run([sys.executable, str(HERE / "build_audio3.py")], env=env)
    if r.returncode != 0:
        print("!! build_audio3.py thất bại", flush=True)
        sys.exit(1)
    subprocess.run([sys.executable, str(HERE / "subtitles.py")], env=env, check=True)

    master_mp3 = OUT_DIR / f"Tap54{SUF}_master.mp3"
    master_wav = HERE / f"audio_master{SUF}_t54.wav"
    if master_wav.exists():
        shutil.copy2(master_wav, OUT_DIR / f"Tap54{SUF}_master.wav")

    import re
    ebur = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(master_mp3),
                           "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True)
    o = ebur.stderr
    # LƯU Ý: ebur128 in dòng "t: ... LRA: 0.0 LU" cho TỪNG khung hình ⇒ phải lấy
    # giá trị CUỐI CÙNG (khối Summary), không phải lần khớp đầu tiên.
    i_all = re.findall(r'Integrated loudness:\s+I:\s+([-\d\.]+)\s+LUFS', o)
    tp_all = re.findall(r'True peak:\s+Peak:\s+([-\d\.]+)\s+dBFS', o)
    lra_all = re.findall(r'LRA:\s+([-\d\.]+)\s+LU', o)
    int_l = i_all[-1] if i_all else "?"
    tp = tp_all[-1] if tp_all else "?"
    lra = lra_all[-1] if lra_all else "?"
    print(f"EBUR128: {int_l} LUFS | TP {tp} dBFS | LRA {lra} LU | {total:.1f}s", flush=True)

    cers = [r["cer"] for r in cer_rows]
    moss = [r.get("utmos", 0.0) for r in cer_rows if r.get("utmos", 0.0) > 0]
    can = [f"# Câu cần nghe — Tập 54 ({LANG.upper()}) (Higgs Audio v3) — {time.strftime('%d/%m/%Y')}\n",
           f"Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap54{SUF}/xuat_ban/Tap54{SUF}_master.mp3` · "
           f"{total:.1f} s (~{total/60:.1f} min) · {len(items_tl)} câu · lời cuối {end_voice:.1f} s\n",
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
            can.append(f"| {int(s0//60)}:{s0%60:05.2f} | {sid} | {r['role']} | {c*100:.1f}% | {mos:.2f} | "
                       f"{r['text'].replace('|','&#124;')} | {r['asr'].replace('|','&#124;')} | Nghe xác nhận |")
    (OUT_DIR / f"CanNghe_Tap54{SUF}_higgs.md").write_text("\n".join(can) + "\n", encoding="utf-8")

    role_f0 = {}
    for r in cer_rows:
        if r.get("f0", 0) > 0:
            role_f0.setdefault(r["role"], []).append(r["f0"])
    medians = {k: float(np.median(v)) for k, v in role_f0.items()}
    SUMMARY_P.write_text(json.dumps({
        "episode": "54", "lang": LANG, "sentences": len(cer_rows),
        "cer_median": round(float(np.median(cers)) * 100, 3),
        "cer_mean": round(float(np.mean(cers)) * 100, 3),
        "cer_max": round(float(np.max(cers)) * 100, 3),
        "cer_trigger_pct": CER_TRIGGER * 100,
        "utmos_mean": round(float(np.mean(moss)), 3),
        "utmos_min": round(float(np.min(moss)), 3) if moss else 0,
        "utmos_max": round(float(np.max(moss)), 3) if moss else 0,
        "f0_medians": {k: round(v, 1) for k, v in medians.items()},
        "timeline_total": round(total, 3),
        "pause_median": round(med_gap, 3), "pause_short_pct": round(short_gap * 100, 1),
        "lufs": int_l, "true_peak": tp, "lra": lra,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"FINALIZE xong: CER median {np.median(cers)*100:.2f}% · MOS {np.mean(moss):.2f} · {total:.1f}s", flush=True)


if __name__ == "__main__":
    {"gen": phase_gen, "asr": phase_asr, "pick": phase_pick,
     "utmos": phase_utmos, "finalize": phase_finalize}[PHASE]()
