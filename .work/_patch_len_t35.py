#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rút gọn mô tả Tập 35 cho vừa trần 5000 ký tự: bỏ khối "đối chiếu tên" trong mô tả
(giữ trong file nguồn riêng) + rút 2 câu. Có backup."""
import shutil
import sys
from pathlib import Path

P = Path(__file__).resolve().parent / "_make_desc_t35.py"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPL = [
    # ---- VI: bỏ khối đối chiếu tên khỏi mô tả
    ("▸ Ghi chú đối chiếu tên\n"
     "• Tên trong video là bản Việt hóa: Phàn Mẫn Nghi = Fan Man-yee · Trần Văn Nhạc = Chan Man-lok · Lương Thắng Tổ = Leung Shing-cho · Lương Vĩ Luân = Leung Wai-lun · A Phương = Lau Ming-fong.\n",
     ""),
    # ---- EN: bỏ khối đối chiếu tên + rút câu
    ("▸ Name cross-check\n"
     "• Names in the video are Vietnamese renderings: Fan Man-yee = Phan Man Nghi · Chan Man-lok = Tran Van Nhac · Leung Shing-cho = Luong Thang To · Leung Wai-lun = Luong Vi Luan · Lau Ming-fong = A Phuong.\n",
     ""),
    ("Inside, beside the body parts, investigators found a large Hello Kitty mermaid plush toy",
     "Inside, investigators found a large Hello Kitty mermaid plush toy"),
    ("no intent to defame, condemn, or glorify anyone.",
     "no intent to defame or glorify anyone."),
    # ---- JA: bỏ khối đối chiếu tên
    ("▸ 名前の対応\n"
     "• 動画内の名前はベトナム語表記：Phan Man Nghi = Fan Man-yee · Tran Van Nhac = Chan Man-lok · Luong Thang To = Leung Shing-cho · Luong Vi Luan = Leung Wai-lun · A Phuong = Lau Ming-fong。\n",
     ""),
]

src = P.read_text(encoding="utf-8")
bk = P.parent / "_cu" / "t35_desc_20261207"
bk.mkdir(parents=True, exist_ok=True)
if not (bk / "_make_desc_t35.py.bak2").exists():
    shutil.copy2(P, bk / "_make_desc_t35.py.bak2")

for old, new in REPL:
    n = src.count(old)
    if n != 1:
        print(f"BỎ QUA (không tìm thấy đúng 1 lần, thấy {n}): {old[:60]!r}")
        continue
    src = src.replace(old, new)
    print(f"đã sửa: {old[:60]!r} -> ({len(new)} ký tự)")

P.write_text(src, encoding="utf-8", newline="\n")
print("ghi ->", P)
