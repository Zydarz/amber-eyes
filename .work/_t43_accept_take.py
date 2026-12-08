#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nhận take đã được NGHE xác nhận là sạch cho Tập 43 VI → dựng lại master.

Dùng:  python3 .work/_t43_accept_take.py vi 3.02#2 2.08#2
       python3 .work/_t43_accept_take.py ja 9 2.05#4 1.04#6     (nhận từ take var9)
       python3 .work/_t43_accept_take.py ja 10 3.07#2            (nhận từ take var10)
Yêu cầu: take đã nằm trong .work/audio_s_higgs<SUF>_t43_var<V>/ + đã có
         .work/higgs_cer_rows_<TAG>_audio_s_higgs<SUF>_t43_var<V>.json (sinh bởi --phase asr).
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
PY = "/Users/duonganhhai/ai/.venv/bin/python3"
EP = "43"
LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]

# argv[2] có thể là số variant (9, 10, ...) ⇒ lấy take từ thư mục var<V>;
# nếu không phải số thì mặc định var9 (hành vi cũ).
_rest = sys.argv[2:]
VARIANT = 9
_MULTI_FLAG = False
if _rest and _rest[0] == "multi":
    # chế độ multi: mỗi id dạng "<id>@<variant>" ⇒ lấy take từ đúng thư mục var
    _MULTI_FLAG = True
    _rest = _rest[1:]
elif _rest and _rest[0].isdigit():
    VARIANT = int(_rest[0])
    _rest = _rest[1:]
SIDS = _rest

MAIN = WORK / f"audio_s_higgs{SUF}_t{EP}"
VARDIR = WORK / f"audio_s_higgs{SUF}_t{EP}_var{VARIANT}"
CER_P = WORK / f"higgs_cer_rows_{TAG}.json"
CER_VAR_P = WORK / f"higgs_cer_rows_{TAG}_{VARDIR.name}.json"
QC_P = WORK / f"quality_qc_utmos_ep{EP}_{LANG}.json"

# Chế độ "multi": mỗi id dạng "<id>@<variant>" ⇒ lấy take từ đúng thư mục var,
# cho phép nhận take v9 và v10 trong MỘT lần dựng lại master (tiết kiệm thời gian).
MULTI = _MULTI_FLAG or bool(SIDS and "@" in SIDS[0])


def fname(sid):
    a, k = sid.split("#")
    b, r = a.split(".")
    return f"s{b}_{r}_{int(k):02d}.wav"


def vardir_of(v):
    return WORK / f"audio_s_higgs{SUF}_t{EP}_var{v}"


def main():
    if not SIDS:
        raise SystemExit("cần ít nhất 1 sentence id")
    man_p = MAIN / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))
    cer = json.loads(CER_P.read_text(encoding="utf-8"))
    cer_by = {r["id"]: r for r in cer}

    # nạp sẵn dữ liệu (CER + manifest) theo từng variant cần dùng
    vardata = {}

    def load_var(v):
        vd = vardir_of(v)
        if v in vardata:
            return vardata[v]
        cp = WORK / f"higgs_cer_rows_{TAG}_{vd.name}.json"
        mp = vd / "higgs_manifest.json"
        data = (json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else {},
                json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {})
        vardata[v] = data
        return data

    if not MULTI:
        vrows, vman = load_var(VARIANT)
        var = {r["id"]: r for r in vrows}

    # ---- UTMOS riêng cho các câu được nhận (không chạy lại 240 câu)
    import utmosv2
    model = utmosv2.create_model(pretrained=True)

    for raw in SIDS:
        if MULTI:
            sid, _, vs = raw.partition("@")
            v = int(vs)
            # LOẠI take lỗi M3b (bài học 08/12/2026: M3b phải chạy TRƯỚC khi nhận)
            fail_p = WORK / f"_t43_m3b_fail_{LANG}_var{v}.txt"
            if fail_p.exists():
                bad = set(fail_p.read_text(encoding="utf-8").split())
                if sid in bad:
                    print(f"✗ {sid} (var{v}): take lỗi M3b — bỏ qua, giữ file hiện tại")
                    continue
            vrows, vman = load_var(v)
            var = {r["id"]: r for r in vrows}
            vdir = vardir_of(v)
        else:
            sid = raw
            v = VARIANT
            vdir = VARDIR
        src = vdir / fname(sid)
        if not src.exists():
            print(f"✗ {sid}: không có {src}")
            continue
        dst = MAIN / fname(sid)
        shutil.copy2(src, dst)
        vm = vman.get(sid, {})
        man[sid].update({"seed": vm.get("seed"), "variant": vm.get("variant", v),
                          "f0": vm.get("f0", man[sid].get("f0", 0.0))})
        r = cer_by[sid]
        r.update({"cer": var[sid]["cer"], "asr": var[sid]["asr"],
                  "f0": var[sid].get("f0", r.get("f0", 0.0)),
                  "variant": var[sid].get("variant", v), "seed": var[sid].get("seed")})
        mos = float(model.predict(input_path=str(dst), device="cpu", verbose=False))
        r["utmos"] = mos
        print(f"✓ nhận {sid} (var{v}): CER {r['cer']*100:.2f}% · MOS {mos:.2f} · F0 {r['f0']:.1f}Hz")

    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    CER_P.write_text(json.dumps(cer, ensure_ascii=False, indent=1), encoding="utf-8")
    if QC_P.exists():
        qc = json.loads(QC_P.read_text(encoding="utf-8"))
        qmap = {r["id"]: r for r in qc}
        for sid in SIDS:
            if sid in qmap:
                qmap[sid].update({"cer": cer_by[sid]["cer"], "asr": cer_by[sid]["asr"],
                                  "f0": cer_by[sid].get("f0", 0.0),
                                  "utmos": cer_by[sid].get("utmos", 0.0)})
        QC_P.write_text(json.dumps(qc, ensure_ascii=False, indent=1), encoding="utf-8")

    import numpy as np
    cers = [r["cer"] for r in cer]
    moss = [r.get("utmos", 0.0) for r in cer if r.get("utmos", 0.0) > 0]
    print(f"\nCER median {np.median(cers)*100:.2f}% · mean {np.mean(cers)*100:.2f}% · "
          f"max {np.max(cers)*100:.1f}%")
    print(f"UTMOS TB {np.mean(moss):.2f} · min {np.min(moss):.2f} · max {np.max(moss):.2f}")

    # ---- dựng lại master (timeline + srt + trộn)
    env = {**os.environ, "AE_EP": EP, "AE_LANG": LANG, "AE_AUDIO_DIR": "audio_s_higgs"}
    r = subprocess.run([PY, str(WORK / "generate_higgs_prod_t43.py"),
                        "--lang", LANG, "--phase", "finalize"],
                       env=env, capture_output=True, text=True)
    print(r.stdout[-2500:])
    if r.returncode != 0:
        print("STDERR:", r.stderr[-1500:])
        raise SystemExit(1)
    # ---- M3b lại + G9 + A13
    for cmd, lbl in (
        ([PY, str(WORK / "qc_voice_sentence.py"), "--dir", str(MAIN),
          "--manifest", str(WORK / f"tts_manifest{SUF}_t{EP}.json")], "M3b"),
        ([PY, str(WORK / "qc_g9_t43.py")], "G9"),
        ([PY, str(WORK / "qc_pause_gate.py")], "A13"),
    ):
        rr = subprocess.run(cmd, env=env, capture_output=True, text=True)
        print(f"\n===== {lbl} rc={rr.returncode} =====")
        print((rr.stdout + rr.stderr)[-1200:])


if __name__ == "__main__":
    main()
