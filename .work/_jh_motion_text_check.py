#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra 2 dieu:
1) Camera co chuyen dong that khong (so pixel 3 frame lien tiep)
2) Zoom goc duoi-phai cua anh nen de tim chu AI ve (H26)
"""
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
B = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"


def frames(vid, ts, w=1080, h=1920):
    out = []
    for t in ts:
        raw = subprocess.run([FF, "-v", "error", "-ss", str(t), "-i", str(vid), "-vframes", "1",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, check=True).stdout
        out.append(np.frombuffer(raw, dtype=np.uint8).reshape(h, w, 3).astype(np.int16))
    return out


print("=== 1. CAMERA MOTION (so pixel 3 frame lien tiep) ===")
for lang in ("vi", "en"):
    for k in (1, 4, 7):
        vid = B / lang / f"TK{k}_video.mp4"
        if not vid.exists():
            continue
        fs = frames(vid, [10.0, 10.2, 10.4])
        d1 = np.abs(fs[1] - fs[0]).mean()
        d2 = np.abs(fs[2] - fs[1]).mean()
        print(f"{lang}/TK{k}: |f2-f1|={d1:.3f}  |f3-f2|={d2:.3f}  "
              f"{'CO chuyen dong' if max(d1, d2) > 0.05 else 'DUNG (still)'}")

print()
print("=== 2. ZOOM goc duoi-phai anh nen (nghi chu AI) ===")
BG = ROOT / "assets" / "bg"
for name in ["jhtk_tk4_02_singapore_datacenter", "jhtk_tk4_03_sealed_folder",
             "jhtk_tk4_05_two_over_blueprints", "jhtk_tk3_05_empty_head_chair"]:
    p = BG / (name + ".png")
    if not p.exists():
        continue
    im = Image.open(p).convert("RGB")
    w, h = im.size
    crop = im.crop((int(w * 0.72), int(h * 0.80), w, h)).resize((520, int(520 * (h * 0.20) / (w * 0.28))),
                                                    Image.LANCZOS)
    out = ROOT / ".work" / f"_jh_zoom_{name}.png"
    crop.save(out)
    # do bien do cuc bo trong vung nay
    a = np.asarray(crop.convert("L")).astype(np.float32)
    edge = float(np.abs(np.diff(a, axis=1)).mean())
    print(f"{name}: vung duoi-phai -> {out.name}  |bien do cuc bo|={edge:.2f} "
          f"{'CO KY TU (can soi)' if edge > 12 else 'phong toi'}")

print()
print("=== 3. Quet toan bo anh nen 9:16: vung nao bien do cuc bo cao (ung vien chu) ===")
res = []
for p in sorted(BG.glob("jhtk_*.png")):
    im = Image.open(p).convert("L")
    w, h = im.size
    reg = np.asarray(im.crop((int(w * 0.70), int(h * 0.78), w, h))).astype(np.float32)
    edge = float(np.abs(np.diff(reg, axis=1)).mean())
    res.append((edge, p.stem))
res.sort(reverse=True)
for e, n in res[:10]:
    print(f"  {e:6.2f}  {n}")
print(f"  ... (trung binh {np.mean([r[0] for r in res]):.2f})")
