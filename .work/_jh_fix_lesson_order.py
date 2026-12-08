#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dua dong bai hoc #204 vao ngay sau #203 (trong cung mot bang markdown)."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
P = pathlib.Path(r"D:/TEST/Gax/amber-eyes/00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md")
lines = P.read_text(encoding="utf-8").split("\n")

i204 = next(i for i, l in enumerate(lines) if l.startswith("| 204 |"))
i203 = next(i for i, l in enumerate(lines) if l.startswith("| 203 |"))
row = lines.pop(i204)
# xoa dong trong ngay truoc (neu co)
if i204 - 1 >= 0 and lines[i204 - 1].strip() == "":
    lines.pop(i204 - 1)
i203 = next(i for i, l in enumerate(lines) if l.startswith("| 203 |"))
lines.insert(i203 + 1, row)
P.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("ok — #204 ngay sau #203; #203 dong %d, #204 dong %d"
      % (i203 + 1, i203 + 2))
