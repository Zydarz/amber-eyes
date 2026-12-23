# -*- coding: utf-8 -*-
"""Xem cau truc tach muc cua ho so Tap15 (ranh gioi §4 -> §10)."""
import pathlib
import sys

p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1
                  else r"D:\TEST\Gax\amber-eyes\02_SAN_XUAT\TIKTOK\Tap15\KE_HOACH_CLIP_TAP15.md")
t = p.read_text(encoding="utf-8")
i = t.find("DUNG-VIDEO-TIKTOK")
print("index =", i)
seg = t[max(0, i - 200):i + 60]
print("--- raw (CRLF -> \\r, LF -> \\n) ---")
print(seg.replace("\r", "\\r").replace("\n", "\\n"))
print("--- cac dong '---' ---")
for k, line in enumerate(t.split("\n")):
    if line.strip() == "---":
        nxt = t.split("\n")[k + 1][:70]
        print(f"  line {k}: next = {nxt!r}")
