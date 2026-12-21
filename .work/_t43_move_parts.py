# -*- coding: utf-8 -*-
"""Dọn thư mục part nằm nhầm ở gốc repo (do AE_VID tương đối trong _t43_render_chain.py)
→ chuyển vào .work/<vid>/ đúng chỗ (giống bố cục Tập 43 VI).

    py -3 .work/_t43_move_parts.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"

for vid in ("video3_EN_t43", "video3_JA_t43"):
    src = ROOT / vid
    if not src.exists():
        print(f"[skip] khong co {vid} o goc repo")
        continue
    dst = WORK / vid
    dst.mkdir(parents=True, exist_ok=True)
    moved = 0
    for p in sorted(src.iterdir()):
        if p.is_file():
            shutil.move(str(p), str(dst / p.name))
            moved += 1
    shutil.rmtree(src, ignore_errors=True)
    total = sum(f.stat().st_size for f in dst.glob("*") if f.is_file())
    print(f"[ok] {vid}: chuyen {moved} file vao {dst} ({total/1024/1024:.0f} MB) · xoa thu muc goc repo")
