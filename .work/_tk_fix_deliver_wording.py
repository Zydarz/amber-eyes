# -*- coding: utf-8 -*-
"""Sua cac chu con 'Tap 14' trong _tk_deliver_t15.py (sang Tap 15)."""
import io

p = r"D:/TEST/Gax/amber-eyes/.work/_tk_deliver_t15.py"
t = io.open(p, encoding="utf-8").read()

rep = [
    ("TAP 14 (TikTok)", "TAP 15 (TikTok)"),
    ("T\u1eadp 14", "T\u1eadp 15"),
    ("Tap 14", "Tap 15"),
    ("(147 prompt", "(150 prompt"),
]
for a, b in rep:
    t = t.replace(a, b)

t = t.replace('L.append("## Danh s\u00e1ch 36 n\u1ec1n theo clip")',
              'L.append("## Danh s\u00e1ch %d n\u1ec1n theo clip" % len(PAIRS))')

io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("patched")
for i, line in enumerate(t.splitlines(), 1):
    if "Tap 1" in line or "TAP 1" in line or "147" in line or "Danh s" in line:
        print(i, ":", line.strip()[:140])
