# -*- coding: utf-8 -*-
"""Backup + xoa 3 nen Tap 08 can SINH LAI (vi pham H26 chu AI) de loop sinh lai.

KHONG xoa truc tiep: chuyen vao .work/_cu/tk08_replaced_<ngay>/ truoc (L5).
Xoa file tho (.work/tk_img_raw_t08/*.jpg) va file thanh (.assets/bg/tk08_*.png).

usage: py -3 .work/_tk_regen_prep_t08.py
"""
import os
import pathlib
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _tk_src_t08 import REGEN  # noqa: E402

ROOT = HERE.parent
RAW = HERE / "tk_img_raw_t08"
DST = ROOT / "assets" / "bg"


def main():
    stamp = time.strftime("%Y%m%d_%H%M")
    bak = HERE / "_cu" / ("tk08_replaced_%s" % stamp)
    bak.mkdir(parents=True, exist_ok=True)

    for name in sorted(REGEN):
        raw = RAW / (name + ".jpg")
        if raw.exists():
            shutil.copy2(raw, bak / raw.name)
            raw.unlink()
            print("  raw  -> backup + xoa: %s" % raw.name)
        png = DST / (name + ".png")
        if png.exists():
            shutil.copy2(png, bak / png.name)
            png.unlink()
            print("  png  -> backup + xoa: %s" % png.name)

    print("\nbackup:", bak)
    print("con thieu sau khi xoa:")
    for name in sorted(REGEN):
        print("   ", name, "raw co:", (RAW / (name + ".jpg")).exists(),
              "png co:", (DST / (name + ".png")).exists())


if __name__ == "__main__":
    main()
