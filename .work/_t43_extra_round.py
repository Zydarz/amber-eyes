#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vòng take bổ sung cho các câu lỗi cứng còn lại của Tập 43 (EN/JA), ngoài 3 vòng của run_audio_qc.
Chỉ nhận take đạt decide() của run_audio_qc (M3b != REGEN + đầu câu OK); bản gốc sao lưu _truoc_doi_take/extra1/ (L5).
Sau vòng này KHÔNG finalize ở đây — chạy riêng --phase asr/utmos/finalize để CER/MOS/timeline/master khớp bộ file cuối (A16)."""
import json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PY = sys.executable
sys.path.insert(0, str(HERE))
import run_audio_qc as R  # decide(), read_m3b/read_head/read_cer

LANG = sys.argv[1]
assert LANG in ("en", "ja")
P = R.Paths(43, LANG)
ketqua = (HERE / "logs" / f"run_audio_qc_{P.tag}_ketqua.md").read_text(encoding="utf-8")
ids = sorted({m.group(1) for m in re.finditer(r"^- `([^`]+)`: CỨNG", ketqua, re.M)})
print(f"{P.tag}: {len(ids)} câu cứng còn lại", flush=True)
if not ids:
    sys.exit(0)

n = P.next_var()
vdir = P.main.parent / f"{P.main.name}_var{n}"
vdir.mkdir(exist_ok=True)
ids_p = HERE / f"_regen_extra1_{P.tag}.txt"
ids_p.write_text("\n".join(ids) + "\n", encoding="utf-8")
man = json.loads(P.manifest.read_text(encoding="utf-8"))
man = man if isinstance(man, list) else man.get("items", [])
sub_man = vdir / "_manifest_vong.json"
sub_man.write_text(json.dumps([m for m in man if m["id"] in ids], ensure_ascii=False, indent=1), encoding="utf-8")
gen_script = str(HERE / f"generate_higgs_prod_t{43}.py")


def run(step, cmd):
    print(f"▶ {step}: {' '.join(cmd[1:])}", flush=True)
    r = subprocess.run(cmd)
    print(f"■ {step}: rc={r.returncode}", flush=True)
    return r.returncode


run("gen", [PY, gen_script, "--lang", LANG, "--phase", "gen", "--regen", str(ids_p),
            "--variant", str(n), "--out-dir", str(vdir)])
run("M3b", [PY, str(HERE / "qc_voice_sentence.py"), "--dir", str(vdir), "--manifest", str(sub_man), "--fix", "--asr"])
run("ASR", [PY, gen_script, "--lang", LANG, "--phase", "asr", "--dirs", str(vdir)])
cer_v = HERE / f"higgs_cer_rows_{P.tag}_{vdir.name}.json"
run("HEAD", [PY, str(HERE / "qc_head_gate.py"), "--lang", LANG, "--dir", str(vdir), "--manifest", str(sub_man),
             "--tail", "--cer-rows", str(cer_v), "--ids", str(ids_p)])

tm3b, thead, tcer = R.read_m3b(vdir), R.read_head(vdir), R.read_cer(cer_v)
vman = json.loads((vdir / "higgs_manifest.json").read_text(encoding="utf-8")) if (vdir / "higgs_manifest.json").exists() else {}
mman_p = P.main / "higgs_manifest.json"
mman = json.loads(mman_p.read_text(encoding="utf-8"))
bak = P.main / "_truoc_doi_take" / "extra1"
took, kept = [], []
for sid in ids:
    src = vdir / R.fname(sid)
    reasons = ["CỨNG đầu câu bị cắt (extra1)"]
    ok, why = (False, "take không có file") if not src.exists() else R.decide(
        reasons, tm3b.get(sid, {}).get("verdict"), thead.get(sid, {}).get("verdict"),
        tcer.get(sid, {}).get("cer"), None)
    if not ok:
        kept.append((sid, why))
        continue
    bak.mkdir(parents=True, exist_ok=True)
    dst = P.main / R.fname(sid)
    if dst.exists():
        shutil.copy2(dst, bak / dst.name)
    shutil.copy2(src, dst)
    if sid in mman and sid in vman:
        mman[sid].update({k: vman[sid].get(k) for k in ("seed", "variant", "f0") if k in vman[sid]})
    took.append((sid, why))
mman_p.write_text(json.dumps(mman, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"EXTRA1 {P.tag}: nhận {len(took)}/{len(ids)} → {vdir.name} (sao lưu: {bak if took else '-'})", flush=True)
for sid, why in took:
    print(f"  nhận {sid}: {why}", flush=True)
for sid, why in kept:
    print(f"  giữ   {sid}: {why}", flush=True)
