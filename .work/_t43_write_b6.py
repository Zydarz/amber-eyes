# -*- coding: utf-8 -*-
"""Sinh mục B6 (số đo file thành phẩm) cho 3 hồ sơ tập 43 từ số đo thật.

    py -3 .work/_t43_write_b6.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
PROD = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"

VID = json.loads((WORK / "_t43_video_measure.json").read_text(encoding="utf-8"))
ACTS = json.loads((WORK / "_t43_act_starts.json").read_text(encoding="utf-8"))
MAST = json.loads((WORK / "_t43_master_measure.json").read_text(encoding="utf-8"))

LANGNAME = {"vi": "Tiếng Việt", "en": "Tiếng Anh", "ja": "Tiếng Nhật"}
DOCS = {
    "vi": PROD / "Tap43" / "KeHoach_Video_Tap43.md",
    "en": PROD / "Tap43_EN" / "Production_Plan_Tap43_EN.md",
    "ja": PROD / "Tap43_JA" / "Production_Plan_Tap43_JA.md",
}


def mmss(t):
    n = int(t + 0.5)
    return f"{n // 60:02d}:{n % 60:02d}"


rows = []
for lang in ("vi", "en", "ja"):
    v = VID[lang]
    m = MAST[lang]
    rows.append(
        f"| {LANGNAME[lang]} | {v['duration_s']:.3f} s ({mmss(v['duration_s'])}) | "
        f"{v['timeline_total']:.3f} s | {v['diff_vs_timeline_s']:+.3f} s | "
        f"{v['integrated_lufs']} LUFS | {v['true_peak_dbtp']} dBTP | "
        f"{v['sample_peak_db']} dBFS | {v['size_mb']} MB |"
    )

table = (
    "\n## B6. Số đo file thành phẩm (18/12/2026)\n\n"
    "| Ngôn ngữ | Thời lượng MP4 | `timeline.total` | Lệch | LUFS | True peak | Sample peak | Dung lượng |\n"
    "|---|---|---|---|---|---|---|---|\n"
    + "\n".join(rows) + "\n\n"
    "Cấu hình: 1920×1080 @ 30 fps · H.264 (`libopenh264`, 3000 k) · AAC 192 k stereo · "
    "`+faststart` · limiter `alimiter … :latency=1` khi ghép.\n"
    "Mốc chapter trong mô tả lấy từ câu thoại đầu tiên của từng hồi (`package.act_start_times`).\n"
)

for lang, p in DOCS.items():
    # T19: giữ nguyên EOL gốc (hồ sơ dùng CRLF) — đọc/ghi với newline=''
    raw = p.read_bytes()
    crlf = b"\r\n" in raw[:4000]
    with open(p, "r", encoding="utf-8", newline="") as f:
        txt = f.read()
    if "## B6. Số đo file thành phẩm" in txt:
        head, _, _ = txt.partition("## B6. Số đo file thành phẩm")
        txt = head.rstrip() + ("\r\n" if crlf else "\n")
    else:
        txt = txt.rstrip() + ("\r\n" if crlf else "\n")
    add = table.replace("\r\n", "\n").replace("\n", "\r\n") if crlf else table
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(txt + add)
    print("da them B6 ->", p.name)
print(table)
