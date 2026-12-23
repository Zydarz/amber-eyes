# -*- coding: utf-8 -*-
"""So sánh khung hình asset intro JA cũ (ô vuông) với bản mới (font CJK).

Dùng bộ lọc psnr của ffmpeg để biết khung nào khác nhau và khác bao nhiêu.
Kỳ vọng: khác biệt CHỈ ở vùng nhãn đỏ (card A 4,0–12,6 s · card B 12,25–21,6 s),
tức là các khung mà nhãn đang hiện; ngoài đó hai bản phải giống hệt.

    py -3 .work/_t43_intro_ja_diff.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FF = ROOT / ".work" / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"
OLD = ROOT / ".work" / "_cu" / "intro_kenh_JA_t43_pre_cjk_20261218.mov"
NEW = ROOT / "assets" / "brand" / "intro_kenh_JA_t43.mov"

r = subprocess.run([str(FF), "-hide_banner", "-nostats", "-i", str(OLD), "-i", str(NEW),
                    "-lavfi", "psnr=stats_file=-", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
# stats_file=- ⇒ per-frame stats ra STDOUT; stderr chỉ có summary
vals = []
for m in re.finditer(r"n:\s*(\d+).*?psnr_avg:\s*([\d.]+|inf)", r.stdout):
    vals.append((int(m.group(1)), m.group(2)))
if not vals:
    print("KHONG parse duoc stats (stdout rong) — stderr tail:")
    print(r.stderr[-800:])
    vals = []

diff = [(n, v) for n, v in vals if v != "inf"]
same = len(vals) - len(diff)
print(f"tong khung so sanh: {len(vals)}")
print(f"khung giong het: {same} · khung khac: {len(diff)}")
if diff:
    ns = [n for n, _ in diff]
    ts = [n / 30.0 for n in ns]
    print(f"khung khac: {min(ns)}..{max(ns)}  ({min(ts):.2f}s..{max(ts):.2f}s)")
    worst = sorted(diff, key=lambda x: float(x[1]))[:5]
    print("5 khung khac nhieu nhat (psnr thap nhat):", worst)
    print("vi tri theo giay:", sorted({round(t, 1) for t in ts}))
else:
    print("KHONG co khac nao (canh bao: file chua doi)")
sys.exit(0)
