# -*- coding: utf-8 -*-
"""Kiểm mp4 Tập 44: thời lượng hình/tiếng vs timeline, LUFS, TP, lỗi giải mã, khung thẻ kết + 3 khung sóng.
AE_EP=44 AE_LANG=.. py -3 .work/_verify_t44.py"""
import json, re, subprocess, sys
sys.path.insert(0, ".work")
import edition as ED, package as P
FF = str(P.FF); mp4 = ED.EP_DIR / "xuat_ban" / (ED.MASTER + ".mp4")
tl = json.loads(ED.w("timeline_s.json").read_text(encoding="utf-8"))
def dur(sel):
    e = subprocess.run([FF, "-v", "error", "-i", str(mp4), "-map", sel, "-f", "null", "-"], capture_output=True, text=True, errors="replace")
    return e.stderr
e = subprocess.run([FF, "-hide_banner", "-i", str(mp4)], capture_output=True, text=True, errors="replace").stderr
print("file:", re.search(r"Duration: [\d:.]+", e).group(0), "| timeline", tl["total"])
err = subprocess.run([FF, "-v", "error", "-i", str(mp4), "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr.strip()
print("lỗi giải mã:", len(err.splitlines()) if err else 0)
e = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(mp4), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
print("I", re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], "LUFS · TP", re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1], "dBFS")
qd = ED.EP_DIR / "xuat_ban" / "_qc_frames"; qd.mkdir(exist_ok=True)
t_end = tl["total"] - 2.0
it = next(i for i in tl["items"] if i["end"] - i["start"] > 4 and i["start"] > 300)
for name, t in [("endcard", t_end), ("wave1", it["start"] + 1.0), ("wave2", it["start"] + 1.2), ("wave3", it["start"] + 1.4)]:
    subprocess.run([FF, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(qd / f"{name}.png")], check=True)
print("khung ->", qd, "| câu sóng", it["id"], it["role"])
