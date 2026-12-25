#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xổ số take cho 11 câu EN Tập 43 có nguy cơ mất từ đầu / thừa đuôi thật (2.10#4, 4.09#6...).
Tối đa 2 vòng; chỉ nhận take M3b != REGEN + head-gate OK (kể cả --tail). Bản gốc sao lưu _truoc_doi_take/lottery/."""
import json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
sys.path.insert(0, str(HERE))
import run_audio_qc as R

P = R.Paths(43, "en")
remaining = ["2.06#4", "2.06#9", "2.10#4", "2.10#5", "3.07#2", "3.07#4",
             "3.09#3", "4.09#2", "4.09#5", "4.09#6", "4.09#11"]

def run(cmd):
    r = subprocess.run(cmd)
    print(f"  rc={r.returncode} {' '.join(cmd[1:4])}...", flush=True)
    return r.returncode

for rnd in (1, 2):
    if not remaining:
        break
    n = P.next_var()
    vdir = P.main.parent / f"{P.main.name}_var{n}"
    vdir.mkdir(exist_ok=True)
    ids_p = HERE / f"_regen_lottery{rnd}_EN_t43.txt"
    ids_p.write_text("\n".join(remaining) + "\n", encoding="utf-8")
    man = json.loads(P.manifest.read_text(encoding="utf-8"))
    man = man if isinstance(man, list) else man.get("items", [])
    sub_man = vdir / "_manifest_vong.json"
    sub_man.write_text(json.dumps([m for m in man if m["id"] in remaining], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"=== LOTTERY vòng {rnd}: {len(remaining)} câu → {vdir.name} ===", flush=True)
    run([PY, str(HERE / "generate_higgs_prod_t43.py"), "--lang", "en", "--phase", "gen",
         "--regen", str(ids_p), "--variant", str(n), "--out-dir", str(vdir)])
    run([PY, str(HERE / "qc_voice_sentence.py"), "--dir", str(vdir), "--manifest", str(sub_man), "--fix", "--asr"])
    run([PY, str(HERE / "generate_higgs_prod_t43.py"), "--lang", "en", "--phase", "asr", "--dirs", str(vdir)])
    cer_v = HERE / f"higgs_cer_rows_{P.tag}_{vdir.name}.json"
    run([PY, str(HERE / "qc_head_gate.py"), "--lang", "en", "--dir", str(vdir), "--manifest", str(sub_man),
         "--tail", "--cer-rows", str(cer_v), "--ids", str(ids_p)])
    tm3b, thead = R.read_m3b(vdir), R.read_head(vdir)
    vman = json.loads((vdir / "higgs_manifest.json").read_text(encoding="utf-8")) if (vdir / "higgs_manifest.json").exists() else {}
    mman_p = P.main / "higgs_manifest.json"
    mman = json.loads(mman_p.read_text(encoding="utf-8"))
    bak = P.main / "_truoc_doi_take" / "lottery"
    still = []
    for sid in remaining:
        src = vdir / R.fname(sid)
        ok = src.exists() and tm3b.get(sid, {}).get("verdict") != "REGEN" and thead.get(sid, {}).get("verdict") == "OK" \
            and tm3b.get(sid, {}).get("verdict") is not None
        print(f"  {sid}: m3b={tm3b.get(sid,{}).get('verdict')} head={thead.get(sid,{}).get('verdict')} off={thead.get(sid,{}).get('offset')} -> {'NHẬN' if ok else 'giữ'}", flush=True)
        if not ok:
            still.append(sid)
            continue
        bak.mkdir(parents=True, exist_ok=True)
        dst = P.main / R.fname(sid)
        if dst.exists():
            shutil.copy2(dst, bak / dst.name)
        shutil.copy2(src, dst)
        if sid in mman and sid in vman:
            mman[sid].update({k: vman[sid].get(k) for k in ("seed", "variant", "f0") if k in vman[sid]})
    mman_p.write_text(json.dumps(mman, ensure_ascii=False, indent=1), encoding="utf-8")
    remaining = still
print("CÒN LẠI:", remaining, flush=True)
