# -*- coding: utf-8 -*-
"""Kiem hoi quy L9 cho doc.py: chay lai doc.py cho tap da cong bo (TK15/TK16),
so sanh ho so cu va khoi phuc ban goc.

    py -3 .work/_l9_doc_regress.py 15 16
"""
import difflib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
BK = ROOT / ".work" / "_cu" / "l9_doc"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def files_of(ep):
    out = []
    for folder, suf in ((f"Tap{ep}", ""), (f"Tap{ep}_EN", "_EN"), (f"Tap{ep}_JA", "_JA")):
        p = TIK / folder / f"KE_HOACH_CLIP_TAP{ep}{suf}.md"
        if p.exists():
            out.append(p)
    return out


def main():
    eps = sys.argv[1:] or ["15"]
    for ep in eps:
        fl = files_of(ep)
        old = {}
        for f in fl:
            d = BK / f"tk{ep}" / f.parent.name
            d.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, d / f.name)
            old[f.name] = f.read_text(encoding="utf-8").splitlines()
        print(f"=== TK{ep}: chay lai doc.py ===", flush=True)
        r = subprocess.run([sys.executable, str(ROOT / ".work/kaggle_voxcpm/tk/doc.py"), "--ep", ep],
                           cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(r.stdout.strip())
        if r.returncode != 0:
            print("doc.py that bai:", r.stderr[-1200:])
        for f in fl:
            new = f.read_text(encoding="utf-8").splitlines()
            diff = [x for x in difflib.unified_diff(old[f.name], new, "cu", "moi", lineterm="", n=0)]
            print(f"  [{f.name}] {'IDENTICAL' if not diff else str(len(diff)) + ' dong doi'}")
            for line in diff:
                print("      " + line[:400])
        for f in fl:
            shutil.copy2(BK / f"tk{ep}" / f.parent.name / f.name, f)
        print(f"  -> da khoi phuc {len(fl)} ho so ban cong bo cho TK{ep}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
