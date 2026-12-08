#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích danh sách take LỖI M3b (REGEN thật, không phải "thiếu file") từ log M3b
của thư mục take → `.work/_t43_m3b_fail_<lang>_var<v>.txt`.

Bài học 08/12/2026: script nhận take chạy M3b SAU khi đã ghi đè file main ⇒ 5
take lỗi M3b (1.11#1 JA; 3.05#3, 4.03#8, 4.09#9, 2.11#1 VI) đã lọt vào master.
⇒ phải LOẠI take lỗi M3b TRƯỚC khi nhận.

Dùng:  python3 .work/_t43_m3b_fail.py <vi|en|ja> <vartag>
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
VARTAG = sys.argv[2] if len(sys.argv) > 2 else "9"
LOG = HERE / "_log_t43" / f"m3b_{LANG}_var{VARTAG}.log"

regen = {}
if LOG.exists():
    for line in LOG.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*REGEN\s+(\S+)\s+(.*)", line)
        if m and "thiếu file" not in m.group(2):
            regen[m.group(1)] = m.group(2).strip()

out = HERE / f"_t43_m3b_fail_{LANG}_var{VARTAG}.txt"
out.write_text("\n".join(sorted(regen)) + ("\n" if regen else ""), encoding="utf-8")
print(f"[{LANG}/var{VARTAG}] {len(regen)} take lỗi M3b → {out.name}")
for k, v in sorted(regen.items()):
    print(f"    {k}: {v}")
