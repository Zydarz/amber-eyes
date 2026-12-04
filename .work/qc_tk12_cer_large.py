#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng CER chính thức cho TikTok Tập 12 — đo bằng Whisper **large-v3** (chính xác nhất).

Vì sao không dùng `small`: đo trên 10 câu tệ nhất VI, `small` cho 15,04 % còn
`medium` 7,27 % và `large-v3` 5,1–7,5 % ⇒ phần lớn "lỗi đọc" của bản `small` là
lỗi NHẬN DẠNG, không phải lỗi phát âm (Q3/Q6). Vẫn lưu cả 3 cột để đối chiếu.

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk12_cer_large.py [--langs vi en ja]
"""
import argparse
import json
import pathlib
import sys
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer
import en_cer
import ja_cer
from voice_audition import cer as raw_cer

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}


def run(lang, model):
    d = HERE / f"audio_s_tk_t12_{lang}"
    man = json.loads((d / f"manifest_tk_t12_{lang}.json").read_text(encoding="utf-8"))
    out_p = d / "qc_cer_large.json"
    done = {}
    if out_p.exists():
        done = {r["id"]: r for r in json.loads(out_p.read_text(encoding="utf-8"))["items"]}
    rows = []
    for i, it in enumerate(man, 1):
        if it["id"] in done and done[it["id"]].get("model") == "large-v3":
            rows.append(done[it["id"]])
            continue
        t0 = time.time()
        segs, _ = model.transcribe(str(d / it["file"]), language=lang, beam_size=5)
        asr = " ".join(s.text for s in segs).strip()
        rows.append({
            "id": it["id"], "role": it["vai"], "text": it["text"], "asr": asr,
            "cer": round(MOD[lang].cer_pair(it["text"], asr), 4),
            "cer_raw": round(raw_cer(it["text"], asr), 4),
            "cer_small": it.get("cer"),
            "model": "large-v3", "asr_s": round(time.time() - t0, 1),
        })
        print(f"  [{i:02d}/{len(man)}] {it['id']:10} large={rows[-1]['cer']*100:5.2f}% "
              f"small={it['cer']*100:5.2f}% ({rows[-1]['asr_s']}s)", flush=True)
        if i % 5 == 0:
            out_p.write_text(json.dumps({"items": rows}, ensure_ascii=False, indent=1), encoding="utf-8")

    body = [r for r in rows if "Amber Eyes" not in r["text"] and "アンバー" not in r["text"]]
    cta = [r for r in rows if r not in body]
    summ = {
        "model": "large-v3",
        "n": len(rows),
        "avg_cer": float(np.mean([r["cer"] for r in rows])),
        "median_cer": float(np.median([r["cer"] for r in rows])),
        "max_cer": float(np.max([r["cer"] for r in rows])),
        "avg_cer_small": float(np.mean([r["cer_small"] for r in rows if r["cer_small"] is not None])),
        "body_avg": float(np.mean([r["cer"] for r in body])),
        "cta_avg": float(np.mean([r["cer"] for r in cta])),
        "n_gt2pct": sum(1 for r in rows if r["cer"] > 0.02),
        "n_gt10pct": sum(1 for r in rows if r["cer"] > 0.10),
        "worst": sorted([{"id": r["id"], "cer": r["cer"]} for r in rows], key=lambda x: -x["cer"])[:8],
    }
    out_p.write_text(json.dumps({"summary": summ, "items": rows}, ensure_ascii=False, indent=1),
                     encoding="utf-8")
    print(f"[{lang.upper()}] large-v3: avg {summ['avg_cer']*100:.2f}% (small {summ['avg_cer_small']*100:.2f}%) "
          f"med {summ['median_cer']*100:.2f}% max {summ['max_cer']*100:.1f}% "
          f"| thân bài {summ['body_avg']*100:.2f}% | CTA {summ['cta_avg']*100:.2f}% "
          f"| >2%: {summ['n_gt2pct']}/49 | >10%: {summ['n_gt10pct']}", flush=True)
    return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"])
    a = ap.parse_args()
    from faster_whisper import WhisperModel
    print("[load] Whisper large-v3 (int8, CPU)...", flush=True)
    t0 = time.time()
    model = WhisperModel("large-v3", device="cpu", compute_type="int8")
    print(f"[load] {time.time()-t0:.1f}s", flush=True)
    allsum = {}
    for lang in a.langs:
        print(f"\n=== {lang.upper()}", flush=True)
        allsum[lang] = run(lang, model)
    (HERE / "qc_cer_large_tk12.json").write_text(
        json.dumps(allsum, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n" + json.dumps(allsum, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
