#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật MỐC CHƯƠNG trong generator mô tả Tập 32 theo timeline MỚI (đo từ file mp4 master).

    py -3 .work/_t32_fix_chapters.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / ".work/_make_desc_t32_v2.py"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}


def mmss(t):
    """Làm tròn giây (giống package.mmss) — tránh cắt cụt."""
    total = int(t + 0.5)
    return f"{total // 60:02d}:{total % 60:02d}"


def main():
    lines = GEN.read_text(encoding="utf-8").split("\n")
    # các dòng mốc chương, theo thứ tự: VI (5), EN (5), JA (5)
    idx = [i for i, l in enumerate(lines)
           if re.match(r"^\s*\d\d:\d\d (Hồi \d|Act \d|第\d幕)", l)]
    if len(idx) != 15:
        sys.exit(f"cần 15 dòng mốc chương, tìm thấy {len(idx)}")
    new = {}
    for lang in ("vi", "en", "ja"):
        tl = json.loads((ROOT / f".work/timeline_s{SUF[lang]}_t32.json").read_text(encoding="utf-8"))
        starts = {}
        for it in tl["items"]:
            a = str(it["act"])
            if a not in starts:
                starts[a] = it["start"]
        new[lang] = [mmss(starts[a]) for a in sorted(starts)]
        print(f"[{lang}] mốc chương mới: {new[lang]}  (tổng {tl['total']}s)")
    blocks = {"vi": idx[0:5], "en": idx[5:10], "ja": idx[10:15]}
    for lang, ii in blocks.items():
        for k, i in enumerate(ii):
            old = lines[i]
            lines[i] = re.sub(r"(\d\d:\d\d)", new[lang][k], old, count=1)
            print(f"   {old.strip()}\n→  {lines[i].strip()}")
    GEN.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print("đã cập nhật", GEN.name)


if __name__ == "__main__":
    main()
