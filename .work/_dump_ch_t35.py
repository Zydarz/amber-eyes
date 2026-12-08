#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mốc chương Tập 35 = câu thoại ĐẦU TIÊN của mỗi hồi trong timeline (package.act_start_times)."""
import json
from pathlib import Path

W = Path(__file__).resolve().parent


def chapters(name):
    tl = json.loads((W / name).read_text(encoding="utf-8"))
    st = {}
    for it in tl["items"]:
        a = it.get("act")
        if a and a not in st:
            st[a] = it["start"]
    out = []
    for a in sorted(st):
        t = int(st[a] + 0.5)
        out.append(f"{t // 60:02d}:{t % 60:02d}")
    return out, tl.get("total"), len(tl["items"])


for tag, f in (("vi", "timeline_s_t35.json"),
               ("en", "timeline_s_EN_t35.json"),
               ("ja", "timeline_s_JA_t35.json")):
    ch, total, n = chapters(f)
    print(f"{tag}: total={total:.2f} items={n} chapters={ch}")
