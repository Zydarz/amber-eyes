#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sao lưu + khôi phục mô tả Tập 32 (package.py --mux có thể ghi đè khung rỗng — T13/T15)."""
import shutil
import sys
from pathlib import Path

ROOT = Path("D:/TEST/Gax/amber-eyes")
P = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham"
BAK = ROOT / ".work/_cu/t32_desc_20261211"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILES = []
for d in ("Tap32", "Tap32_EN", "Tap32_JA"):
    for n in ("mo_ta.txt", "description.txt", "description_EN.txt", "nguon_tham_khao.md", "nguon_mo_ta.txt"):
        FILES.append(P / d / n)
    FILES += [P / d / "xuat_ban" / n for n in ("mo_ta.txt", "description.txt", "nguon_tham_khao.md")]


def backup():
    BAK.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in FILES:
        if f.exists() and f.stat().st_size > 0:
            dst = BAK / f"{f.parent.name}__{f.name}"
            shutil.copy2(f, dst)
            print(f"  sao lưu {f.relative_to(ROOT)}  ({f.stat().st_size} B)")
            n += 1
    print(f"sao lưu {n} file vào {BAK}")


def restore():
    n = 0
    for dst in BAK.glob("*__*"):
        name = dst.name.split("__", 1)[1]
        folder = dst.name.split("__", 1)[0]
        base = P / folder
        target = base / "xuat_ban" / name if (base / "xuat_ban").exists() and \
            (base / folder) is None else base / name
        # ưu tiên đường dẫn đã lưu đúng chỗ
        for cand in (base / name, base / "xuat_ban" / name):
            if cand.parent.exists():
                target = cand
                break
        shutil.copy2(dst, target)
        print(f"  khôi phục {target.relative_to(ROOT)}  ({dst.stat().st_size} B)")
        n += 1
    print(f"khôi phục {n} file")


if __name__ == "__main__":
    (backup if sys.argv[1:] == ["backup"] else restore)()
