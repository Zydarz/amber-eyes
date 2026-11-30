#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vòng multi-take Tập 28 — sinh lại câu có CER cao / MOS thấp và GIỮ take tốt hơn.

    AE_EP=28 AE_LANG=ja python3 .work/multitake_t28.py

Ngưỡng (QUY_TAC_HIGGS_MAC §6.4): EN CER > 2 % · VI/JA CER > 15 %. Bổ sung: MOS < 2,5
(câu nghe kém tự nhiên). Mỗi câu được sinh lại với seed mới (variant + 1); take mới
được giữ nếu tốt hơn (CER thấp hơn ≥ 0,5 điểm %, hoặc CER ngang và MOS cao hơn ≥ 0,05),
ngược lại trả lại bản cũ (kèm entry manifest cũ) ⇒ không bao giờ tệ hơn trước.

Bản cũ được sao lưu vào .work/_cu/t28_multitake/<lang>_<timestamp>/ (L5).
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
sys.path.insert(0, str(HERE))

EP = os.environ.get("AE_EP", "28")
LANG = os.environ.get("AE_LANG", "ja").strip().lower()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")
REPORT = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
MAN = AUDIO_DIR / "higgs_manifest.json"
BACKUP = HERE / "_cu" / "t28_multitake"

CER_MAX = 0.02 if LANG == "en" else 0.15
MOS_MIN = 2.5
CER_EPS, MOS_EPS = 0.005, 0.05


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def main():
    if not REPORT.exists() or not MAN.exists():
        print("!! Thiếu báo cáo QC hoặc manifest — chạy qc_t28.py trước.")
        sys.exit(1)
    rows = json.loads(REPORT.read_text(encoding="utf-8"))
    man = json.loads(MAN.read_text(encoding="utf-8"))
    by_file = {r["file"]: r for r in rows}

    cand = []
    for r in rows:
        if r.get("cer", 0) > CER_MAX or r.get("utmos", 0) < MOS_MIN:
            cand.append(r)
    if not cand:
        print(f"Không câu nào vượt ngưỡng (CER > {CER_MAX:.0%} hoặc MOS < {MOS_MIN}) → không cần multi-take.")
        return 0
    print(f"Cần multi-take: {len(cand)} câu (CER > {CER_MAX:.0%} hoặc MOS < {MOS_MIN})", flush=True)

    # 1. sao lưu bản cũ
    ts = time.strftime("%Y%m%d_%H%M%S")
    bak_dir = BACKUP / f"{LANG}_{ts}"
    bak_dir.mkdir(parents=True, exist_ok=True)
    ids_file = bak_dir / "ids.txt"
    ids_file.write_text("\n".join(r["id"] for r in cand) + "\n", encoding="utf-8")
    man_bak = bak_dir / "higgs_manifest.json.bak"
    shutil.copy2(MAN, man_bak)
    for r in cand:
        src = AUDIO_DIR / r["file"]
        if src.exists():
            shutil.copy2(src, bak_dir / r["file"])
    print(f"  Sao lưu: {bak_dir}", flush=True)

    # 2. sinh lại với seed mới (variant + 1)
    variants = [man.get(r["id"], {}).get("variant", 0) for r in cand]
    new_variant = max(variants) + 1
    env = dict(os.environ, AE_EP=EP, AE_LANG=LANG)
    rc = subprocess.run([VENV_PY, str(HERE / "generate_higgs_prod_t28.py"), "--regen", str(ids_file),
                         "--variant", str(new_variant)], cwd=str(ROOT), env=env).returncode
    if rc != 0:
        print(f"!! Sinh lại thất bại (mã {rc}) — giữ nguyên bản cũ.")
        for r in cand:
            b = bak_dir / r["file"]
            if b.exists():
                shutil.copy2(b, AUDIO_DIR / r["file"])
        shutil.copy2(man_bak, MAN)
        return rc

    # 3. đo lại CER/MOS cho các câu vừa sinh và giữ take tốt hơn
    import whisper_fast as whisper
    import utmosv2
    if LANG == "ja":
        import ja_cer as cer_mod
    elif LANG == "vi":
        import vi_cer as cer_mod
    else:
        import en_cer as cer_mod
    asr_model = whisper.load_model("base", device="cpu")
    utmos_model = utmosv2.create_model(pretrained=True)

    man_new = json.loads(MAN.read_text(encoding="utf-8"))
    kept_new, kept_old, n = [], [], 0
    for r in cand:
        sid = r["id"]
        new_wav = AUDIO_DIR / r["file"]
        hyp = asr_model.transcribe(str(new_wav), language=LANG)["text"].strip()
        cer_new = cer_mod.cer_pair(r.get("orig_text", ""), hyp)
        mos_new = float(utmos_model.predict(input_path=str(new_wav), device="cpu", verbose=False))
        better = (cer_new < r["cer"] - CER_EPS) or (abs(cer_new - r["cer"]) <= CER_EPS and mos_new > r["utmos"] + MOS_EPS)
        n += 1
        if better:
            kept_new.append(sid)
            r.update(asr_text=hyp, cer=cer_new, utmos=mos_new, _mtime=new_wav.stat().st_mtime)
        else:
            kept_old.append(sid)
            old = bak_dir / r["file"]
            if old.exists():
                shutil.copy2(old, new_wav)
            r["_mtime"] = new_wav.stat().st_mtime
        print(f"  [{n:03d}/{len(cand)}] {sid} · CER {r['cer']*100:.1f}%→{cer_new*100:.1f}% · "
              f"MOS {r['utmos']:.2f}→{mos_new:.2f} → {'GIỮ MỚI' if better else 'giữ cũ'}", flush=True)

    # 4. trả entry manifest cũ cho các câu giữ bản cũ
    man_old = json.loads(man_bak.read_text(encoding="utf-8"))
    for sid in kept_old:
        if sid in man_old:
            man_new[sid] = man_old[sid]
    MAN.write_text(json.dumps(man_new, ensure_ascii=False, indent=1), encoding="utf-8")

    # 5. cập nhật báo cáo QC
    REPORT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    cers = [r["cer"] for r in rows if r.get("orig_text")]
    moss = [r["utmos"] for r in rows if r.get("utmos", 0) > 0]
    print(f"\nKẾT QUẢ multi-take {LANG.upper()}: giữ mới {len(kept_new)} · giữ cũ {len(kept_old)}")
    print(f"  CER trung bình {sum(cers)/len(cers)*100:.2f}% · trung vị {sorted(cers)[len(cers)//2]*100:.2f}% · "
          f"trên ngưỡng {CER_MAX:.0%}: {sum(c > CER_MAX for c in cers)}/{len(cers)}")
    print(f"  MOS trung bình {sum(moss)/len(moss):.2f}/5.0 · dưới 3,0: {sum(m < 3.0 for m in moss)}/{len(moss)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
