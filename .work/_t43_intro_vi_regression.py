# -*- coding: utf-8 -*-
"""Kiểm tra hồi quy Tập 01 (L9) cho bản vá font nhãn trong .work/make_intro.py.

Sinh intro VI (Tập 01) ra 2 file TẠM:
  A) code đã vá (label_font chọn font theo script)
  B) code trước khi vá (label_font luôn dùng Consolas)
rồi so byte A vs B. Nếu trùng ⇒ bản vá KHÔNG đổi output VI/EN (nhãn Latin).
Thêm: so A với asset đang dùng assets/brand/intro_kenh.mov (để biết generator
có còn tái tạo đúng asset đang ship không).

    py -3 .work/_t43_intro_vi_regression.py
"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))

OUT_A = WORK / "_intro_vi_A_patched.mov"
OUT_B = WORK / "_intro_vi_B_consolas.mov"


def sha256_of(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for blk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(blk)
    return h.hexdigest()


def gen(out_path, patched):
    env = dict(os.environ)
    env.update({"AE_EP": "01", "AE_LANG": "vi", "PYTHONIOENCODING": "utf-8"})
    code = (
        "import sys;sys.path.insert(0, r'%s');"
        "import edition as ED;ED.INTRO_MOV=__import__('pathlib').Path(r'%s');"
        "import make_intro as MI;MI.ED=ED;"
        "%s"
        "MI.main()" % (
            str(WORK), str(out_path),
            "" if patched else "MI.label_font=lambda t: MI.font('consola.ttf',34);",
        )
    )
    r = subprocess.run([sys.executable, "-c", code], env=env, cwd=str(ROOT),
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stdout[-1500:])
        print(r.stderr[-1500:])
        raise SystemExit("generate fail")


print("=== A) code da va (label_font theo script) ===", flush=True)
gen(OUT_A, True)
print("=== B) code truoc khi va (Consolas) ===", flush=True)
gen(OUT_B, False)

a, b = sha256_of(OUT_A), sha256_of(OUT_B)
ship = ROOT / "assets" / "brand" / "intro_kenh.mov"
s = sha256_of(ship) if ship.exists() else None
print(f"A (patched)   : {a}")
print(f"B (consolas)  : {b}")
print(f"giong nhau   : {a == b}   <-- True = ban va khong doi output VI/EN")
print(f"asset ship   : {s}")
print(f"A == ship    : {a == s}")
