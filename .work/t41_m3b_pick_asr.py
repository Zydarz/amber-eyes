#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn take cho các câu M3b gắn REGEN vì **ASR báo đuôi/khe** (không phải câm thật).

Cổng M3b (qc_voice_sentence.py) gắn REGEN khi `tail = dur − end(từ cuối ASR) > 0,8 s`
hoặc `gap giữa 2 từ > 1,5 s`. Với EN, ASR (Whisper base) hay bỏ đuôi từ cuối ⇒ REGEN oan,
nhưng vẫn phải có take ĐẠT cổng. Script này đo **cùng thước** (Whisper word_timestamps)
trên take 0 và take mới, chỉ chép đè khi take mới ĐẠT cổng (hoặc đuôi ngắn hơn rõ rệt).

    AE_EP=41 AE_LANG=en python3 .work/t41_m3b_pick_asr.py --variant-dir .work/audio_s_higgs_EN_t41_m3b_v1
"""
import argparse
import json
import os
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qc_voice_sentence as Q  # noqa: E402

EP = os.environ.get("AE_EP", "41")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")
BAK = HERE / "_cu" / f"t{EP}_takes"


def asr_tail_gap(model, path):
    res = model.transcribe(str(path), word_timestamps=True, language=None, fp16=False)
    ws = [w for s in res.get("segments", []) for w in s.get("words", [])]
    if not ws:
        return None, None
    import soundfile as sf
    dur = sf.info(str(path)).duration
    tail = dur - ws[-1]["end"]
    gap = max([b["start"] - c["end"] for c, b in zip(ws, ws[1:])] or [0.0])
    return round(tail, 2), round(gap, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant-dir", required=True)
    a = ap.parse_args()
    vdir = pathlib.Path(a.variant_dir)

    qc_p = AUDIO_DIR / "qc_voice_sentence.json"
    qc = json.loads(qc_p.read_text(encoding="utf-8"))
    rows = {r["id"]: r for r in qc["items"]}
    man_p = AUDIO_DIR / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))
    vman_p = vdir / "higgs_manifest.json"
    vman = json.loads(vman_p.read_text(encoding="utf-8")) if vman_p.exists() else {}

    import whisper_fast as whisper
    model = whisper.load_model("base", device="cpu")
    BAK.mkdir(parents=True, exist_ok=True)
    changed = []

    for sid, row in rows.items():
        if row["verdict"] != "REGEN":
            continue
        why = " ".join(row.get("why", []))
        if "ASR" not in why:                       # chỉ xử lý loại ASR đuôi/khe
            continue
        vf = vdir / row["file"]
        if not vf.exists():
            print(f"  {sid:8} thiếu take mới")
            continue
        t0, g0 = asr_tail_gap(model, AUDIO_DIR / row["file"])
        t1, g1 = asr_tail_gap(model, vf)
        x, sr, _ = Q.read(vf)
        m = Q.measure(x, sr)
        wave_ok = m["gap_mid"] <= Q.GAP_MID_MAX and m["active"] >= Q.ACTIVE_MIN
        asr_ok = t1 is not None and t1 <= Q.ASR_TAIL_MAX and g1 <= Q.ASR_GAP_MAX
        better = wave_ok and (asr_ok or (t0 is not None and t1 is not None and t1 < t0 - 0.05))
        print(f"  {sid:8} {row['role']:2} đuôi ASR {t0}->{t1} · khe {g0}->{g1} · "
              f"active {row.get('active')}->{m['active']:.3f} · gap {row.get('gap_mid')}->{m['gap_mid']:.2f} · "
              f"{'CHỌN' if better else 'giữ'} · {'ĐẠT ASR' if asr_ok else 'chưa ĐẠT ASR'}")
        if not better:
            continue
        f = AUDIO_DIR / row["file"]
        shutil.copy2(f, BAK / f"{f.stem}.m3b_asr_take0{f.suffix}")
        shutil.copy2(vf, f)
        m2 = man.get(sid, {})
        vm = vman.get(sid, {})
        m2.update({"seed": vm.get("seed", m2.get("seed")), "variant": vm.get("variant", 1),
                   "f0": vm.get("f0", m2.get("f0")), "gen_time": vm.get("gen_time", m2.get("gen_time")),
                   "file": row["file"]})
        man[sid] = m2
        row.update({"dur": round(m["dur"], 2), "lead": round(m["lead"], 2), "tail": round(m["tail"], 2),
                    "gap_mid": round(m["gap_mid"], 2), "active": round(m["active"], 3),
                    "asr_tail": t1, "asr_gap": g1,
                    "verdict": "OK" if (asr_ok and wave_ok) else "REGEN",
                    "why": [] if (asr_ok and wave_ok) else row.get("why", [])})
        changed.append(sid)

    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    qc_p.write_text(json.dumps(qc, ensure_ascii=False, indent=1), encoding="utf-8")
    still = [r["id"] for r in qc["items"] if r["verdict"] == "REGEN"]
    (AUDIO_DIR / "regen_ids.txt").write_text("\n".join(still) + ("\n" if still else ""), encoding="utf-8")
    print(f"\nĐổi {len(changed)} câu: {', '.join(changed) if changed else '—'}")
    print(f"Còn REGEN: {len(still)} {still}")


if __name__ == "__main__":
    main()
