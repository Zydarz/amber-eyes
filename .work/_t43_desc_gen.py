#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh mô tả (description) cho một tập/ngôn ngữ mà KHÔNG đụng thumbnail.

- Đọc AE_EP / AE_LANG từ môi trường (giống package.py).
- Redirect OUT_DIR sang thư mục tạm ⇒ không ghi đè mo_ta.txt / thumbnail đã xuất.
- Copy kết quả ra file đích (argv[1]).

Dùng cho: (1) kiểm hồi quy Tập 01 (L9) — so byte trước/sau khi sửa package.py;
          (2) sinh mô tả Tập 43.
"""
import shutil
import sys
import tempfile
from pathlib import Path

WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))

import package as PK  # noqa: E402  (đọc AE_EP/AE_LANG lúc import)
import edition as ED  # noqa: E402

dst = Path(sys.argv[1]).resolve()
tmp = Path(tempfile.mkdtemp(prefix="ae_desc_"))
real = len(sys.argv) > 2 and sys.argv[2] == "real"
if not real:
    PK.OUT_DIR = tmp
    PK.OUT_DIR.mkdir(parents=True, exist_ok=True)

if ED.EN:
    PK.description_en()
    produced = tmp / "description.txt"
elif ED.JA:
    PK.description_ja()
    produced = tmp / "description.txt"
elif ED.KO:
    PK.description_ko()
    produced = tmp / "description.txt"
else:
    PK.description()
    produced = tmp / "mo_ta.txt"

dst.parent.mkdir(parents=True, exist_ok=True)
if not real:
    shutil.copyfile(produced, dst)
    shutil.rmtree(tmp, ignore_errors=True)

txt = dst.read_text(encoding="utf-8")
first = txt.split("\n", 1)[0]
print(f"[{ED.LANG}/ep{ED.EPN}] -> {dst}")
print(f"  len={len(txt)}  title_len={len(first)}")
