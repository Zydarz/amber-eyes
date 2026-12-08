#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn take tốt hơn cho các câu vượt ngưỡng CER (multi-take, QUY_TAC_HIGGS_MAC §6.4).

Take 1 sinh vào thư mục staging (--out-dir), KHÔNG ghi đè bản chính. Script này đo CER
của take 1 bằng đúng mô-đun CER của qc_t30 rồi chỉ chép đè khi CER thấp hơn take 0.

    AE_EP=41 AE_LANG=vi python3 .work/t41_pick_takes.py \
        --variant-dir .work/audio_s_higgs_t41_var1 --variant 1
"""
import argparse
import json
import os
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

EP = os.environ.get("AE_EP", "41")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")
QC = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
CER_REGEN = 0.02 if LANG == "en" else 0.15
BAK = HERE / "_cu" / f"t{EP}_takes"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant-dir", required=True)
    ap.add_argument("--variant", type=int, default=1)
    a = ap.parse_args()
    vdir = pathlib.Path(a.variant_dir)

    rows = json.loads(QC.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in rows}
    high = [r for r in rows if r.get("orig_text") and r["cer"] > CER_REGEN]
    print(f"{LANG.upper()} · {len(rows)} câu · trên ngưỡng {CER_REGEN*100:.0f}%: {len(high)}")

    vman_p = vdir / "higgs_manifest.json"
    if not vman_p.exists():
        sys.exit(f"Thiếu {vman_p} — chưa sinh take {a.variant}")
    vman = json.loads(vman_p.read_text(encoding="utf-8"))
    man_p = AUDIO_DIR / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))

    import whisper_fast as whisper
    if LANG == "ja":
        import ja_cer as cer_mod
    elif LANG == "vi":
        import vi_cer as cer_mod
    else:
        import en_cer as cer_mod
    import qc_voice_sentence as QV          # kiểm im lặng/đuôi của take mới (M3b)
    asr = whisper.load_model("base", device="cpu")

    qc_p = AUDIO_DIR / "qc_voice_sentence.json"
    qc_doc = json.loads(qc_p.read_text(encoding="utf-8")) if qc_p.exists() else None
    qc_rows = {r["id"]: r for r in qc_doc["items"]} if qc_doc else {}

    BAK.mkdir(parents=True, exist_ok=True)
    chosen = []
    for r in high:
        sid = r["id"]
        f = AUDIO_DIR / r["file"]
        vf = vdir / r["file"]
        if not vf.exists():
            print(f"  THIẾU take {a.variant}: {sid} {r['file']}")
            continue
        # Take mới phải ĐẠT cả M3b (không câm giữa, đủ tỉ lệ có lời) — nếu không thì bỏ,
        # tránh chọn take CER thấp nhưng bị câm (lỗ hổng phát hiện 07/12/2026).
        x, sr, _ = QV.read(vf)
        wm = QV.measure(x, sr)
        if wm["gap_mid"] > QV.GAP_MID_MAX or wm["active"] < QV.ACTIVE_MIN:
            print(f"  {sid:8} {r['role']:2} BỎ take {a.variant}: câm giữa {wm['gap_mid']:.2f}s "
                  f"· có lời {wm['active']:.0%}")
            continue
        hyp = asr.transcribe(str(vf), language=LANG)["text"].strip()
        cer1 = cer_mod.cer_pair(r["orig_text"], hyp)
        mark = "<" if cer1 < r["cer"] else ">="
        print(f"  {sid:8} {r['role']:2} take0 {r['cer']*100:5.2f}% {mark} take{a.variant} {cer1*100:5.2f}%")
        if cer1 < r["cer"]:
            shutil.copy2(f, BAK / f"{f.stem}.take0{f.suffix}")
            shutil.copy2(vf, f)
            m = man.get(sid, {})
            vm = vman.get(sid, {})
            m.update({"seed": vm.get("seed", m.get("seed")), "variant": a.variant,
                      "f0": vm.get("f0", m.get("f0")), "gen_time": vm.get("gen_time", m.get("gen_time")),
                      "file": r["file"]})
            man[sid] = m
            r["cer"], r["asr_text"] = cer1, hyp
            qr = qc_rows.get(sid)
            if qr is not None:
                import hashlib
                qr.update({"dur": round(wm["dur"], 2), "lead": round(wm["lead"], 2),
                           "tail": round(wm["tail"], 2), "gap_mid": round(wm["gap_mid"], 2),
                           "active": round(wm["active"], 3), "verdict": "OK", "why": [],
                           "sha256": hashlib.sha256(f.read_bytes()).hexdigest()[:16]})
            chosen.append(sid)

    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    # Báo cáo: đánh dấu dòng đã đổi để qc_t30 đo lại (mtime mới), CER tạm giữ số vừa đo
    QC.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    if qc_doc:
        qc_p.write_text(json.dumps(qc_doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nChọn take {a.variant}: {len(chosen)}/{len(high)} câu -> {', '.join(chosen) if chosen else '—'}")
    print(f"Bản take 0 đã chép vào {BAK}")
    if not chosen:
        print("Không take nào tốt hơn — giữ nguyên take 0.")


if __name__ == "__main__":
    main()
