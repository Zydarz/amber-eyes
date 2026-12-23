# -*- coding: utf-8 -*-
"""Kiem hoi quy L9 cho YIN vector hoa: chay lai QC tap da cong bo (TK15/TK16),
so sanh voi ban da cong bo, KHOI phuc lai nguyen ban goc.

    py -3 .work/_l9_yin_regress.py 15 16

Khong dung qc.py cho tap moi; chi cho tap da cong bo de kiem chung.
"""
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
BK = ROOT / ".work" / "_cu" / "l9_yin"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def published(ep):
    files = [TIK / f"BaoCao_QC_TK{ep}_3NN.json"]
    for lg in ("VI", "EN", "JA"):
        files.append(TIK / f"Tap{ep}" if False else TIK / f"Tap{ep}_{lg}" / f"CanNghe_TK{ep}_{lg}.md")
    return [f for f in files if f.exists()]


def snap(files, tag):
    out = {}
    for f in files:
        d = BK / tag / f.parent.name
        d.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, d / f.name)
        out[f.name] = f.read_bytes()
    return out


def main():
    eps = sys.argv[1:] or ["15"]
    rc_all = 0
    for ep in eps:
        files = published(ep)
        if not files:
            print(f"TK{ep}: KHONG co file da cong bo")
            continue
        old = snap(files, f"tk{ep}")
        print(f"=== TK{ep}: chay lai qc.py (YIN vector hoa) ===", flush=True)
        r = subprocess.run([sys.executable, str(ROOT / ".work/kaggle_voxcpm/tk/qc.py"), "--ep", ep],
                           cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(r.stdout[-2500:])
        if r.returncode != 0:
            print("qc.py that bai:", r.stderr[-1500:])
        diffs = []
        for f in files:
            new = f.read_bytes()
            if new == old[f.name]:
                print(f"  [OK] {f.name}: IDENTICAL")
                continue
            if f.suffix == ".json":
                a = json.loads(old[f.name].decode("utf-8"))
                b = json.loads(new.decode("utf-8"))
                # so sanh tung truong: thay doi so hoc nao?
                ch = []

                def walk(x, y, path=""):
                    if isinstance(x, dict) and isinstance(y, dict):
                        for k in set(x) | set(y):
                            walk(x.get(k), y.get(k), f"{path}.{k}")
                    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
                        for i, (u, v) in enumerate(zip(x, y)):
                            walk(u, v, f"{path}[{i}]")
                    elif x != y:
                        ch.append((path, x, y))
                walk(a, b)
                # bo qua truong mang gia tri thoi gian
                ch = [c for c in ch if "mtime" not in c[0] and "time" not in c[0].lower()]
                if ch:
                    diffs.append(f)
                    print(f"  [KHAC] {f.name}: {len(ch)} truong doi")
                    for p, x, y in ch[:25]:
                        print(f"        {p}: {x} -> {y}")
                else:
                    print(f"  [OK] {f.name}: gia tri JSON giong het (chi khac thu tu khoa)")
            else:
                diffs.append(f)
                print(f"  [KHAC] {f.name}")
                import difflib
                a = old[f.name].decode("utf-8").splitlines()
                b = f.read_text(encoding="utf-8").splitlines()
                for line in list(difflib.unified_diff(a, b, "cu", "moi", lineterm=""))[:40]:
                    print("        " + line)
        # KHOI PHUC ban da cong bo (L5)
        for f in files:
            d = BK / f"tk{ep}" / f.parent.name
            shutil.copy2(d / f.name, f)
        print(f"  -> da khoi phuc {len(files)} file ban cong bo cho TK{ep}")
        if diffs:
            rc_all = 1
    print("\nKET LUA:", "CO THAY DOI -> phai xem lai" if rc_all else "KHONG co thay doi -> L9 DAT")
    return rc_all


if __name__ == "__main__":
    sys.exit(main())
