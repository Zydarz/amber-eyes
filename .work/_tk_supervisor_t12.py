# -*- coding: utf-8 -*-
"""Supervisor cho vong sinh nen TikTok Tap 12 (MiniMax).

Gioi han 3600s moi job nen phai "noi lai" nhieu lan. Supervisor nay:
  1. Thu MiniMax lap lai (moi ~10 phut) cho den khi du 24 anh tho.
     Moi lan goi 1 subprocess `_tk_gen_bg_t12.py` voi timeout 600s — het timeout
     (nghia la vong do dang nam cho) thi dung vong do va thu lai vong moi.
  2. Khi du 24 anh tho: chay `_tk_postprocess_t12.py` (9:16 + noir + provenance)
     roi `_tk_deliver_qc_t12.py` (gom QC + contact sheet + BANG_KIEM_TRA.md).
  3. Script bo qua anh da co -> chay lai supervisor bat ky luc nao deu tiep tuc.

usage: py -3 .work/_tk_supervisor_t12.py [run_tag]
"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

from _tk_src_t12 import PAIRS  # noqa: E402

RAW = os.path.join(HERE, "tk_img_raw_t12")
RUN = sys.argv[1] if len(sys.argv) > 1 else "a"
ATTEMPT_TIMEOUT = 600  # ~1 lan goi API + 1 lan cho giua cac vong


def have():
    """Dem so nen tho da co va DOC DUOC."""
    from PIL import Image
    n = 0
    for name, _ in PAIRS:
        for ext in (".jpg", ".png"):
            p = os.path.join(RAW, name + ext)
            if os.path.exists(p):
                try:
                    with Image.open(p) as im:
                        im.load()
                    n += 1
                    break
                except Exception:  # noqa: BLE001
                    pass
    return n


def run(cmd, timeout=1800):
    print("\n>>> %s" % " ".join(cmd), flush=True)
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        for line in ((p.stdout or "") + (p.stderr or "")).splitlines():
            print("    " + line, flush=True)
        return p.returncode
    except subprocess.TimeoutExpired as e:
        print("    [het %ds - vong dang cho allowance, dung vong do va thu lai]" % timeout, flush=True)
        out = e.stdout or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        for line in str(out).splitlines():
            print("    " + line, flush=True)
        return -1
    finally:
        print("    (%.0fs)" % (time.time() - t0), flush=True)


def main():
    total = len(PAIRS)
    n = have()
    print("=== supervisor Tap 12 (run %s) · can %d nen · hien co %d ===" % (RUN, total, n), flush=True)
    round_no = 0
    while n < total:
        round_no += 1
        print("\n########## VONG %d | %s | con thieu %d nen | %s ##########"
              % (round_no, RUN, total - n, time.strftime("%H:%M:%S")), flush=True)
        run([sys.executable, os.path.join(HERE, "_tk_gen_bg_t12.py"),
             "4", "600", "%s%02d" % (RUN, round_no)], timeout=ATTEMPT_TIMEOUT)
        n = have()
        print("--- het vong: %d/%d nen tho" % (n, total), flush=True)

    print("\n=== du 24 nen tho · chay hau ky + giao QC ===", flush=True)
    print("\n>>> hau ky 9:16 + provenance", flush=True)
    run([sys.executable, os.path.join(HERE, "_tk_postprocess_t12.py")], timeout=1800)
    print("\n>>> giao thu muc QC + contact sheet", flush=True)
    run([sys.executable, os.path.join(HERE, "_tk_deliver_qc_t12.py")], timeout=1800)
    print("\n=== HOAN TAT Tap 12: 24 nen 9:16 + QC ===", flush=True)


if __name__ == "__main__":
    main()
