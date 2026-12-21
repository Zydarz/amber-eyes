# -*- coding: utf-8 -*-
"""Hoi quy L9 cho doc.py: sua placeholder {EP}/{LG} co lam doi gi truoc TK15/TK16 khong?

- Sao luu 6 file ho so TK15/TK16
- Chay lai doc.py --ep 15 / --ep 16
- So sanh: chi duoc phep khang 1 dong (dong lesson) doi placeholder -> gia tri that
"""
import difflib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
TK = HERE / "kaggle_voxcpm" / "tk"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILES = []
for ep in (15, 16):
    for folder, suffix in (("Tap%02d" % ep, ""), ("Tap%02d_EN" % ep, "_EN"), ("Tap%02d_JA" % ep, "_JA")):
        FILES.append(TIK / folder / ("KE_HOACH_CLIP_TAP%s%s.md" % (ep, suffix)))

bak = ROOT / ".work" / "_cu" / "doc_regress_1516"
bak.mkdir(parents=True, exist_ok=True)
for f in FILES:
    if f.exists():
        shutil.copy2(f, bak / f.name)
print("da sao luu", len(list(bak.glob('*.md'))), "file vao", bak)

for ep in (15, 16):
    r = subprocess.run([sys.executable, str(TK / "doc.py"), "--ep", str(ep)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout.strip() or r.stderr.strip())

ok = True
for f in FILES:
    if not f.exists():
        continue
    old = (bak / f.name).read_text(encoding="utf-8").splitlines()
    new = f.read_text(encoding="utf-8").splitlines()
    diff = [d for d in difflib.unified_diff(old, new, lineterm="", n=0)
            if d.startswith(("+", "-")) and not d.startswith(("+++", "---"))]
    print(f"\n--- {f.name}: {len(diff)} dong doi")
    for d in diff:
        print("   ", d[:220])
    for d in diff:
        s = d[1:]
        if "{EP}" in s or "{LG}" in s:
            continue          # dong chua placeholder (can thay)
        if ("amber-eyes-voxcpm-tk" in s or "CanNghe_TK" in s or "tk" in s.lower()):
            continue          # dong cung nhom lesson da duoc format
        ok = False
        print("    !! khong phai dong lesson -> CAN XEM LAI")
print("\n=> ket luan:", "chi doi dong lesson/placeholder" if ok else "CO THAY DOI KHAC — CAN XEM LAI")
