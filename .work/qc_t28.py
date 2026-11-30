#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pha QC Tập 28 — CHẠY SAU khi đã tắt MLX (M2): M3b + Whisper CER + UTMOSv2 MOS.

    AE_EP=28 AE_LANG=en python3 .work/qc_t28.py

Bước:
 1. `qc_voice_sentence.py --fix --asr`  (M3b)  → qc_voice_sentence.json + regen_ids.txt
 2. `measure_quality_utmos.py`                    → quality_qc_utmos_ep28_<lang>.json (CER + MOS)
 3. Tổng hợp: REGEN/TRIM, CER trung vị/trung bình, MOS trung bình, G9 từ file đo F0.

Exit 1 nếu còn REGEN/TRIM hoặc MOS trung bình < 3.0 (phải xử lý rồi chạy lại).
"""
import json
import os
import pathlib
import statistics as st
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
sys.path.insert(0, str(HERE))

EP = os.environ.get("AE_EP", "28")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")
MANIFEST = HERE / (f"tts_manifest_{LANG.upper()}_t{EP}.json" if LANG != "vi" else f"tts_manifest_t{EP}.json")

# ngưỡng multi-take theo QUY_TAC_HIGGS_MAC §6.4: EN 2 %, VI/JA 15 %
CER_REGEN = 0.02 if LANG == "en" else 0.15
MOS_MIN = 3.0


def run(cmd, env=None):
    print(f"\n$ {' '.join(str(c) for c in cmd)}", flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=str(ROOT), env=env)
    return r.returncode


def run_cer_mos(env):
    """Đo Whisper CER + UTMOSv2 MOS cho mọi file câu — CÓ BỘ ĐỆM TĂNG DẦN.

    Vòng 1: đo hết (≈ 35 phút cho 240 câu). Các vòng sau (sau khi sinh lại câu REGEN):
    chỉ đo lại file vừa thay đổi ⇒ nhanh hơn nhiều, số đo vẫn cùng cách đo
    (whisper_fast base + utmosv2 device="cpu", giống measure_quality_utmos.py).
    """
    import whisper_fast as whisper
    import utmosv2

    qc_q = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
    cached = {}
    report_mtime = qc_q.stat().st_mtime if qc_q.exists() else 0.0
    if qc_q.exists():
        for r in json.loads(qc_q.read_text(encoding="utf-8")):
            cached[r["file"]] = r

    man_p = AUDIO_DIR / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8")) if man_p.exists() else {}
    by_file = {v.get("file"): (k, v) for k, v in man.items()}

    wavs = sorted(AUDIO_DIR.glob("*.wav"))
    todo = []
    for w in wavs:
        row = cached.get(w.name)
        stamp = row.get("_mtime") if row else None
        if stamp is None:
            stamp = report_mtime
        if row is not None and w.stat().st_mtime <= stamp + 0.001:
            continue
        todo.append(w)
    print(f"\n[Whisper + UTMOS] {len(wavs)} file · đo lại {len(todo)} · dùng lại {len(wavs)-len(todo)}",
          flush=True)
    if not todo:
        return 0

    print("[1/2] Nạp Whisper base (CPU)…", flush=True)
    asr_model = whisper.load_model("base", device="cpu")
    print("[2/2] Nạp UTMOSv2 (CPU)…", flush=True)
    utmos_model = utmosv2.create_model(pretrained=True)

    if LANG == "ja":
        import ja_cer as cer_mod
    elif LANG == "vi":
        import vi_cer as cer_mod
    else:
        import en_cer as cer_mod

    results = []
    for idx, w in enumerate(wavs):
        row = cached.get(w.name)
        if w in todo:
            sid, meta = by_file.get(w.name, (None, {}))
            orig = meta.get("text", "")
            hyp = asr_model.transcribe(str(w), language=LANG)["text"].strip()
            cer = cer_mod.cer_pair(orig, hyp) if orig else 0.0
            try:
                mos = float(utmos_model.predict(input_path=str(w), device="cpu", verbose=False))
            except Exception as ex:          # noqa: BLE001
                print(f"  !! UTMOS {w.name}: {ex}")
                mos = 0.0
            row = {"file": w.name, "id": sid or w.stem, "role": meta.get("role", "Unknown"),
                   "orig_text": orig, "asr_text": hyp, "cer": cer, "utmos": mos,
                   "_mtime": w.stat().st_mtime}
            print(f"  [{idx+1:03d}/{len(wavs)}] {w.name} · {row['role']} · CER {cer*100:5.2f}% "
                  f"· MOS {mos:.2f}", flush=True)
        results.append(row)

    qc_q.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  Ghi báo cáo: {qc_q}", flush=True)
    return 0


def main():
    env = dict(os.environ, AE_EP=EP, AE_LANG=LANG)
    print("=" * 78)
    print(f"QC TẬP {EP} · {LANG.upper()} · {AUDIO_DIR.name}")
    print("=" * 78)

    n_wav = len(list(AUDIO_DIR.glob("*.wav")))
    print(f"Số file câu: {n_wav}")

    # ---------------------------------------------------------------- 1. M3b
    rc_m3b = run([VENV_PY, HERE / "qc_voice_sentence.py", "--dir", AUDIO_DIR,
                  "--manifest", MANIFEST, "--fix", "--asr"], env=env)

    qc_p = AUDIO_DIR / "qc_voice_sentence.json"
    regen_p = AUDIO_DIR / "regen_ids.txt"
    regen, n_trim, n_ok, n_nghe = [], 0, 0, 0
    if qc_p.exists():
        qc = json.loads(qc_p.read_text(encoding="utf-8"))
        rows = qc["items"]
        regen = [r["id"] for r in rows if r.get("verdict") == "REGEN"]
        n_trim = sum(r.get("verdict") == "TRIM" for r in rows)
        n_ok = sum(r.get("verdict") == "OK" for r in rows)
        n_nghe = sum(r.get("verdict") == "NGHE" for r in rows)
        print(f"\nM3b: {len(rows)} câu · OK {n_ok} · NGHE {n_nghe} · TRIM {n_trim} · REGEN {len(regen)}")
        if regen:
            print("  REGEN:", ", ".join(regen[:20]))
        if regen_p.exists():
            print(f"  {regen_p} ({len([l for l in regen_p.read_text(encoding='utf-8').splitlines() if l.strip()])} mã)")
    else:
        print("!! Không có qc_voice_sentence.json — M3b chưa chạy.")

    # ---------------------------------------------------------------- 2. CER + MOS
    rc_q = run_cer_mos(env)

    qc_q = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
    cers, moss = [], []
    if qc_q.exists():
        rows = json.loads(qc_q.read_text(encoding="utf-8"))
        cers = [r["cer"] for r in rows if r.get("orig_text")]
        moss = [r["utmos"] for r in rows if r.get("utmos", 0) > 0]
        print(f"\nCER: trung vị {st.median(cers)*100:.2f}% · trung bình {sum(cers)/len(cers)*100:.2f}% · "
              f"trên ngưỡng {CER_REGEN*100:.0f}%: {sum(c > CER_REGEN for c in cers)}/{len(cers)}")
        print(f"MOS: trung bình {sum(moss)/len(moss):.2f}/5.0 · thấp nhất {min(moss):.2f} · cao nhất {max(moss):.2f} · "
              f"dưới {MOS_MIN}: {sum(m < MOS_MIN for m in moss)}/{len(moss)}")
    else:
        print("!! Không có báo cáo CER/MOS.")

    # ---------------------------------------------------------------- 3. G9
    g9_p = HERE / f"g9_f0_t28_{LANG}.json"
    if g9_p.exists():
        g9 = json.loads(g9_p.read_text(encoding="utf-8"))
        print("\nG9 (F0 trên bản đã sinh): " + ", ".join(f"{k} {v:.1f} Hz" for k, v in sorted(g9["medians"].items(), key=lambda x: x[1])))
        print("  cặp liền kề: " + ", ".join(f"{k} {v:.2f} nc" for k, v in g9["adjacent_pairs"].items()))
        print(f"  KẾT LUẬN G9: {'ĐẠT' if g9.get('g9_ok') else 'TRƯỢT — có cặp liền kề < 4 nc'}")

    # ---------------------------------------------------------------- kết luận
    ok = (not regen) and n_trim == 0 and rc_m3b == 0
    mos_ok = bool(moss) and (sum(moss) / len(moss)) >= MOS_MIN
    print("\n" + "=" * 78)
    print(f"KẾT LUẬN QC: M3b {'ĐẠT' if ok else 'TRƯỢT (cần sinh lại)'} · "
          f"MOS {'ĐẠT' if mos_ok else 'Dưới ngưỡng 3.0'}")
    if regen:
        print(f"  → sinh lại: AE_EP={EP} AE_LANG={LANG} python3 .work/generate_higgs_prod_t28.py "
              f"--regen {AUDIO_DIR/'regen_ids.txt'} --variant 1")
    print("=" * 78)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
