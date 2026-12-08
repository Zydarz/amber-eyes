#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Whisper CER + UTMOSv2 + F0/G9 QC for the Jensen Huang special (AE_EP=70).

Runs on CPU in a separate process after TTS (QUY_TAC_HIGGS_MAC M2/M5).
  AE_EP=70 AE_LANG=vi python3 .work/jh_qc_audio.py

Reads  .work/tts_manifest[_XX]_t70.json + .work/audio_s_higgs_jh_<lang>/
Writes .work/jh_qc_<lang>.json and prints a compact report.
"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

os.environ.setdefault("AE_EP", "70")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
os.environ["AE_LANG"] = LANG
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import edition as ED  # noqa: E402

LS = "" if LANG == "vi" else "_" + LANG.upper()
MAN = HERE / ("tts_manifest%s_t70.json" % LS)
AUDIO = HERE / ("audio_s_higgs_jh_%s" % LANG)
OUT = HERE / ("jh_qc_%s.json" % LANG)
CER = {"vi": "vi_cer", "en": "en_cer", "ja": "ja_cer"}[LANG]
cer_mod = __import__(CER)
LANG_CODE = {"vi": "vi", "en": "en", "ja": "ja"}[LANG]


def f0_of(path):
    import wave

    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        x = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    frame, hop = int(sr * 0.04), int(sr * 0.01)
    vals = []
    lo, hi = int(sr / 450), int(sr / 60)
    for i in range(0, len(x) - frame, hop):
        fr = x[i:i + frame]
        if np.std(fr) < 0.01:
            continue
        c = np.correlate(fr, fr, mode="full")[len(fr) - 1:]
        if len(c) <= hi:
            continue
        p = np.argmax(c[lo:hi]) + lo
        if c[0] > 0 and c[p] / c[0] > 0.4:
            vals.append(sr / p)
    return float(np.median(vals)) if vals else 0.0


def main():
    items = json.loads(MAN.read_text(encoding="utf-8"))
    print("QC %s · %d câu · %s" % (LANG.upper(), len(items), AUDIO), flush=True)
    t0 = time.time()
    import whisper_fast as whisper

    asr = whisper.load_model("base", device="cpu")
    rows = []
    for i, it in enumerate(items):
        p = AUDIO / it["file"]
        res = asr.transcribe(str(p), language=LANG_CODE)["text"].strip()
        c = cer_mod.cer_pair(it["text"], res)
        rows.append({**it, "asr": res, "cer": c, "f0": f0_of(p)})
        if c > 0.02:
            print("  CER>2%% %-8s %-2s %5.1f%% | %s" % (it["id"], it["role"], c * 100, res[:60]), flush=True)
        if (i + 1) % 25 == 0:
            print("  ... %d/%d (%.1f min)" % (i + 1, len(items), (time.time() - t0) / 60), flush=True)
    del asr
    print("Whisper done %.1f min" % ((time.time() - t0) / 60), flush=True)

    print("UTMOSv2 (CPU)...", flush=True)
    import utmosv2

    ut = utmosv2.create_model(pretrained=True)
    for i, r in enumerate(rows):
        try:
            r["utmos"] = float(ut.predict(input_path=str(AUDIO / r["file"]), device="cpu", verbose=False))
        except Exception as e:
            r["utmos"] = 0.0
            print("  UTMOS error %s: %s" % (r["id"], e), flush=True)
        if (i + 1) % 50 == 0:
            print("  ... %d/%d" % (i + 1, len(rows)), flush=True)
    del ut

    cers = [r["cer"] for r in rows]
    moss = [r["utmos"] for r in rows if r["utmos"] > 0]
    role_f0 = {}
    for r in rows:
        if r["f0"] > 0:
            role_f0.setdefault(r["role"], []).append(r["f0"])
    med = {k: float(np.median(v)) for k, v in sorted(role_f0.items())}
    pairs = []
    for a in med:
        for b in med:
            if a < b:
                pairs.append({"a": a, "b": b, "semitones": round(12 * np.log2(med[b] / med[a]), 2)})
    summary = {
        "lang": LANG, "n": len(rows),
        "cer_mean": float(np.mean(cers)), "cer_median": float(np.median(cers)),
        "cer_gt2": sum(c > 0.02 for c in cers), "cer_gt10": sum(c > 0.10 for c in cers),
        "utmos_mean": float(np.mean(moss)) if moss else 0.0,
        "utmos_min": float(np.min(moss)) if moss else 0.0,
        "f0": {k: round(v, 1) for k, v in med.items()},
        "pairs": pairs,
        "rows": rows,
    }
    OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nCER trung vị %.2f%% · trung bình %.2f%% · >2%%: %d · >10%%: %d"
          % (summary["cer_median"] * 100, summary["cer_mean"] * 100, summary["cer_gt2"], summary["cer_gt10"]))
    print("UTMOS trung bình %.2f (min %.2f)" % (summary["utmos_mean"], summary["utmos_min"]))
    print("F0:", summary["f0"])
    for p in pairs:
        flag = "OK" if p["semitones"] >= 4 else "THẤP"
        print("  %s-%s: %.2f nửa cung %s" % (p["a"], p["b"], p["semitones"], flag))
    print("->", OUT)


if __name__ == "__main__":
    main()
