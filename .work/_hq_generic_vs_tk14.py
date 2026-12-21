# -*- coding: utf-8 -*-
"""HOI QUY: chay pipeline generic (.work/kaggle_voxcpm/tk/) tren du lieu TK14 da duoc duyet.

Muc tieu: so sanh ket qua do bang script generic voi baseline TK14
(BAO_CAO_AUDIO_TK14_3NN.md) — F0, G9/G14, cong master, CER.

An toan (L5): sao luu file TK14 bi ghi de truoc khi chay, khoi phuc lai sau khi so.
"""
import json
import pathlib
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
BACKUP = HERE / "_cu" / "tk14_hq_backup"
PY = sys.executable
GEN = HERE / "kaggle_voxcpm" / "tk"

FILES = [
    TIK / "BaoCao_QC_TK14_3NN.json",
    TIK / "Tap14" / "CanNghe_TK14_VI.md",
    TIK / "Tap14_EN" / "CanNghe_TK14_EN.md",
    TIK / "Tap14_JA" / "CanNghe_TK14_JA.md",
]


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        if f.exists():
            dst = BACKUP / f.parent.name / f.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)
            print("backup:", dst)

    env = dict(__import__("os").environ)
    env["AE_TK_VOICE_ROOT"] = str((HERE / "kaggle_voxcpm" / "tk14" / "out_tk14" / "out").resolve())
    env["AE_TK_NO_PAR"] = ""          # bat ky: dung pool song song (nhanh)
    r = subprocess.run([PY, str(GEN / "qc.py"), "--ep", "14"], env=env, cwd=str(GEN))
    print("qc.py rc =", r.returncode)
    if r.returncode != 0:
        for f in FILES:
            src = BACKUP / f.parent.name / f.name
            if src.exists():
                shutil.copy2(src, f)
        print("qc.py that bai — da khoi phuc file goc TK14")
        return 1

    new = json.loads((TIK / "BaoCao_QC_TK14_3NN.json").read_text(encoding="utf-8"))

    # --- so voi baseline da cong bo trong BAO_CAO_AUDIO_TK14_3NN.md ---
    md = (TIK / "BAO_CAO_AUDIO_TK14_3NN.md").read_text(encoding="utf-8")
    base_f0 = {}
    for line in md.splitlines():
        if line.startswith("F0 theo vai:"):
            for part in line.replace("F0 theo vai:", "").split("·"):
                part = part.strip()
                if part:
                    k, v = part.split()
                    base_f0[k] = float(v.replace("Hz", ""))
    print("\nF0 baseline (tu bao cao TK14):", base_f0)
    print("\nSo sanh F0 generic vs baseline:")
    ok_all = True
    for lang in ("vi", "en", "ja"):
        got = new["langs"][lang]["f0_median"]
        for k, v in base_f0.items():
            if k not in got:
                continue
            if k == "H" and lang != "vi":
                continue          # baseline chi ghi 1 lan cho H
        # baseline chi co 1 bo F0 (cua VI) — so voi VI
        if lang == "vi":
            for k, v in base_f0.items():
                g = got.get(k)
                if g is None:
                    continue
                d = abs(g - v)
                flag = "OK" if d <= 0.6 else "LECH"
                if d > 0.6:
                    ok_all = False
                print(f"  {k}: baseline {v} · generic {g} · lech {d:.1f} Hz  {flag}")

    print("\nG9/G14 generic (VI):")
    for g in new["langs"]["vi"]["g9"]:
        print(f"  G9 {g['pair']} = {g['nc']} {'OK' if g['pass'] else 'TRUOT'}")
    bad = [g for g in new["langs"]["vi"]["g14"] if not g["pass"]]
    print("  G14 truot:", bad if bad else "khong co")

    print("\nMaster VI:")
    for cid, m in new["langs"]["vi"]["masters"].items():
        print(f"  {cid}: {m.get('dur_s')}s I={m.get('lufs')} TP={m.get('true_peak')} "
              f"sil={m.get('silence_gt_0.3s')} pass={m.get('pass')}")

    print("\nSo dong voi baseline bao cao TK14 (gia tri nhac):")
    for lang in ("vi", "en", "ja"):
        d = new["langs"][lang]
        print(f"  {lang.upper()}: lines {d['lines']} FLAG {d['flag']} (that {d['flag_real']}) "
              f"FAIL {d['fail']} CER>{0.12} {d['cer_over_th']} artifact {d['asr_artifact']} "
              f"master {sum(1 for m in d['masters'].values() if m.get('pass'))}/6")

    # --- khoi phuc file goc ---
    print("\nKhoi phuc file goc TK14 ...")
    for f in FILES:
        src = BACKUP / f.parent.name / f.name
        if src.exists():
            shutil.copy2(src, f)
            print("  restored:", f)
    print("\nHOI QUY", "PASS" if ok_all else "CO LECH — xem lai")


if __name__ == "__main__":
    main()
