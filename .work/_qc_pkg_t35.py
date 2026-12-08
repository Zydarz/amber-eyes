#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QC sau dong goi Tap 35 (VI/EN/JA): lech hinh-tieng, LUFS, true peak, giai ma,
the ket (H12) va bang chung song badge (H24).

  py -3 .work/_qc_pkg_t35.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / ".work"
P = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham"
OUT = W / "_t35"
OUT.mkdir(exist_ok=True)


def run(args):
    return subprocess.run([FF, "-hide_banner"] + args, capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stderr


def grab(mp4, t, out, crop=None, w=960):
    cmd = ["-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1"]
    if crop:
        cmd += ["-vf", f"crop={crop}"]
    cmd += [str(out)]
    run(cmd)
    return out


allok = True
ONLY = [a.upper() for a in sys.argv[1:]] if len(sys.argv) > 1 else None
for lang, d, m, tl in (("VI", "Tap35", "Tap35_master", "timeline_s_t35.json"),
                       ("EN", "Tap35_EN", "Tap35_EN_master", "timeline_s_EN_t35.json"),
                       ("JA", "Tap35_JA", "Tap35_JA_master", "timeline_s_JA_t35.json")):
    if ONLY and lang not in ONLY:
        continue
    mp4 = P / d / "xuat_ban" / (m + ".mp4")
    if not mp4.exists():
        print(f"{lang}: CHUA CO {mp4.name} — bo qua")
        continue
    total = json.loads((W / tl).read_text(encoding="utf-8"))["total"]
    info = run(["-i", str(mp4)])
    vd = ad = None
    for kind in ("v", "a"):
        s = run(["-i", str(mp4), "-map", f"0:{kind}:0", "-c", "copy", "-f", "null", "-"])
        t = re.findall(r"time=(\d+):(\d+):([\d.]+)", s)
        h, mi, se = t[-1]
        val = int(h) * 3600 + int(mi) * 60 + float(se)
        if kind == "v":
            vd = val
        else:
            ad = val
    e = run(["-i", str(mp4), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"])
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    dec = run(["-v", "error", "-i", str(mp4), "-f", "null", "-"]).strip()
    nerr = len(dec.splitlines()) if dec else 0
    res = re.search(r"Video: (\w+).*?(\d{3,4}x\d{3,4}).*?([\d.]+) fps", info)

    # thẻ kết: 2 khung (total - 2 s) và (total - 7 s)
    grab(mp4, total - 2.0, OUT / f"qc_endcard_{lang}_t-2.png", w=1280)
    grab(mp4, total - 7.0, OUT / f"qc_endcard_{lang}_t-7.png", w=1280)

    # bằng chứng sóng badge: 3 khung liên tiếp trong lúc có lời (giữa hồi 1)
    # Vùng đo = DẢI SÓNG thật (y=118..170), không phải cả khối badge.
    # (Đo cả khối 500x150@60,40 như bản đầu sẽ bắt chiều cao của phần chữ
    #  tĩnh -> 3 khung ra cùng profile -> báo TRUOT sai.)
    WAVE_BOX = (60, 118, 500, 52)      # x, y, w, h
    t_wave = 40.0
    waves = []
    for i in range(3):
        p = grab(mp4, t_wave + i * 0.12, OUT / f"qc_wave_{lang}_{i}.png",
                 crop=f"{WAVE_BOX[2]}:{WAVE_BOX[3]}:{WAVE_BOX[0]}:{WAVE_BOX[1]}")
        waves.append(p)
    # ghép 3 khung dọc + đo profile chiều cao cột của dải sóng
    ims = [Image.open(p) for p in waves]
    w0 = max(i.width for i in ims)
    h0 = sum(i.height for i in ims) + 2 * 8
    sheet = Image.new("RGB", (w0, h0), (12, 12, 16))
    yy = 0
    for i in ims:
        sheet.paste(i, (0, yy))
        yy += i.height + 8
    sheet.save(OUT / f"qc_wave_{lang}_sheet.png")
    # đo: profile số điểm sáng theo từng cột (nền tối <70, sóng sáng >140)
    import numpy as np
    profs = []
    for im in ims:
        g = np.asarray(im.convert("L"), dtype=np.float32)
        profs.append((g > 140).sum(axis=0).astype(np.float32))
    diffs = [np.abs(profs[i + 1] - profs[i]) for i in range(2)]
    chg = [int((d > 0).sum()) for d in diffs]
    tot = [float(d.sum()) for d in diffs]
    spread = profs[0].copy()
    base = profs[0].copy()
    for p in profs[1:]:
        spread = np.maximum(spread, p)
        base = np.minimum(base, p)
    vary = int((spread - base > 0).sum())
    wave_ok = all(t > 0 for t in tot) and vary > 0
    heights = [(chg[0], tot[0]), (chg[1], tot[1]), (vary, 0)]

    ok = (abs(vd - ad) <= 0.05 and abs(vd - total) <= 0.05 and -17 <= lufs <= -15
          and tp <= -1.5 and nerr == 0 and wave_ok)
    allok = allok and ok
    print(f"{lang}: {res.groups() if res else '?'} | video {vd:.3f}s audio {ad:.3f}s "
          f"timeline {total:.2f}s | lech V-A {abs(vd - ad) * 1000:.0f} ms | {lufs} LUFS "
          f"| TP {tp} dBTP | loi giai ma {nerr} | {mp4.stat().st_size / 1e6:.0f} MB "
          f"| song: cot-thay-doi {chg} tong-chenh {tot[0]:.0f}/{tot[1]:.0f}px bien-thien {vary} "
          f"| {'ĐẠT' if ok else 'TRƯỢT'}")
    print(f"   the ket: {OUT / f'qc_endcard_{lang}_t-2.png'} | {OUT / f'qc_endcard_{lang}_t-7.png'}")
    print(f"   bang chung song: {OUT / f'qc_wave_{lang}_sheet.png'}")

print("\nKẾT QUẢ: " + ("TẤT CẢ ĐẠT" if allok else "CÓ MỤC TRƯỢT"))
