# -*- coding: utf-8 -*-
"""Truy mau 4 ma nguon khong ton tai trong master Tap06: 4.14#1, 4.14#3-4, 5.01#1, 5.01#3.

Tim cau tuong ung trong master (timeline_s_t06.json + script_tap06.json) bang noi dung.
Dung: py -3 .work/_tk06_trace_sources.py
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

tl = json.loads((HERE / "timeline_s_t06.json").read_text(encoding="utf-8-sig"))
items = tl["items"]

TARGETS = [
    ("TK5.01#2", "4.14#1", "Ngày 12 tháng 3 năm 1980, bồi thẩm đoàn bác bỏ hoàn toàn lập luận mất trí của Gacy."),
    ("TK5.01#3", "4.14#3-4", "Hắn bị tuyên có tội cho cả ba mươi ba vụ sát hại và nhận mức án cao nhất: tử hình."),
    ("TK5.01#4", "5.01#1", "Suốt mười bốn năm chờ thi hành án ở Menard, hắn không hề gửi một lời xin lỗi nào."),
    ("TK5.01#5", "5.01#3", "Ngược lại, hắn vẽ hơn hai nghìn bức tranh Chú hề Pogo để bán đấu giá kiếm tiền."),
]

KEYS = {
    "TK5.01#2": ["12", "1980", "bồi thẩm", "mất trí", "bác bỏ"],
    "TK5.01#3": ["ba mươi ba", "tử hình", "tuyên có tội", "án"],
    "TK5.01#4": ["Menard", "mười bốn năm", "xin lỗi", "chờ thi hành"],
    "TK5.01#5": ["hai nghìn", "Pogo", "tranh", "đấu giá"],
}

for lid, src, v2text in TARGETS:
    print("=" * 78)
    print("%s  <- ma nguon %s" % (lid, src))
    print("v2: %s" % v2text)
    print("-" * 78)
    for kws in [KEYS[lid]]:
        scored = []
        for it in items:
            t = it["text"]
            score = sum(1 for k in kws if k.lower() in t.lower())
            if score:
                scored.append((score, it["id"], t))
        scored.sort(key=lambda x: -x[0])
        for s, i, t in scored[:5]:
            print("  [%d] %-10s %s" % (s, i, t[:150]))

print("\n" + "=" * 78)
print("CAU TRONG MASTER CO '12 thang 3 nam 1980' / 'Menard' / 'hai nghin tranh':")
for it in items:
    t = it["text"]
    if any(k in t for k in ("1980", "Menard", "hai nghìn", "tử hình")):
        print("  %-10s %s" % (it["id"], t[:160]))
