#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vá THẺ KẾT (H12) cho shots_*_t36.json sau khi map_shot_anh.py sinh lại.

map_shot_anh.py tạo thẻ kết với template=null, segments=[] ⇒ vi phạm H12
(thẻ kết phải có chữ). Lỗi đã biết từ 03/12/2026, chưa sửa script dùng chung.

Dùng: py -3 .work/_t36_fix_endcard.py [vi|en|ja ...]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TEXTS = {
    "vi": [["bold", "HỒ SƠ TẬP 36 · ĐÃ ĐÓNG"],
           ["ital", "AMBER EYES · Phân tích tâm lý tội phạm qua những hồ sơ có thật"]],
    "en": [["bold", "CASE FILE 36 · CONCLUDED"],
           ["ital", "AMBER EYES · True Crime Criminal Psychology Analysis"]],
    "ja": [["ital", "事件ファイル · 終結"], ["bold", "第36話"],
           ["ital", "AMBER EYES · 実録の事件記録から読み解く犯罪心理学"]],
}
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def main():
    langs = sys.argv[1:] or ["vi", "en", "ja"]
    for lang in langs:
        suf = SUF[lang]
        p = ROOT / f".work/shots{suf}_t36.json"
        d = json.load(open(p, encoding="utf-8"))
        last = d["shots"][-1]
        if last.get("template") == "T2" and last.get("segments"):
            print(f"[{lang}] thẻ kết đã có chữ — không sửa")
            continue
        last["template"] = "T2"
        last["variant"] = ""
        last["segments"] = [{"at_sentence": None, "elems": TEXTS[lang]}]
        last["beat_text"] = "—"
        last["camera"] = "still"
        json.dump(d, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
        print(f"[{lang}] ĐÃ VÁ thẻ kết: {last['id']} · template=T2 · {len(last['segments'][0]['elems'])} dòng chữ")


if __name__ == "__main__":
    main()
