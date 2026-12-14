# -*- coding: utf-8 -*-
"""Sinh cac script t15 tu ban goc t14 (chi doi ten, giu nguyen logic)."""
import io
import os

HERE = r"D:/TEST/Gax/amber-eyes/.work"

REPL = [
    ("_tk_src_t14", "_tk_src_t15"),
    ("tk_img_raw_t14", "tk_img_raw_t15"),
    ("tk14_", "tk15_"),
    ("t14_", "t15_"),
    ("Tap14", "Tap15"),
    ("Tap 14", "Tap 15"),
    ("TAP14", "TAP15"),
    ("tap14", "tap15"),
    ("_tk14_measure_36", "_tk15_measure_36"),
    ("_tk14_text_zoom", "_tk15_text_zoom"),
    ('"2026-12-08"', '"2026-12-09"'),
    ("qc_montage_t14", "qc_montage_t15"),
]

JOBS = [
    ("_tk_postprocess_t14.py", "_tk_postprocess_t15.py"),
    ("_tk_deliver_t14.py", "_tk_deliver_t15.py"),
    ("_tk_measure_t14.py", "_tk_measure_t15.py"),
    ("_tk_text_zoom_t14.py", "_tk_text_zoom_t15.py"),
]

for src, dst in JOBS:
    p = os.path.join(HERE, src)
    txt = io.open(p, encoding="utf-8").read()
    for a, b in REPL:
        txt = txt.replace(a, b)
    out = os.path.join(HERE, dst)
    io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
    print("->", out, len(txt))
