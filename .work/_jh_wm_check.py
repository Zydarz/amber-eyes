#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chung minh H29: logo kenh (96 px, 35%, goc tren-phai x684 y60) co that trong video 9:16.

Cach: dung lai Y EXAC frame 0 theo cong thuc cua _build_tk_jh.py (bg -> resize -> camera_box
-> alpha_composite watermark), roi so pixel-by-pixel voi frame that tu video.
- Neu khop 100% => video dung cong thuc, logo da duoc ghep.
- In them vung logo: so sanh frame video voi frame KHONG co watermark (cung phong) => do lon sai lech.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"
FF = sorted(str(p) for p in (ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]
W, H, FPS, PAD = 1080, 1920, 30, 1.12
WM_SIZE, WM_POS = 96, (684, 60)


def camera_box(cam, p, W0, H0):
    z = {"push": 1.0 + 0.05 * p, "pull": 1.05 - 0.05 * p, "pan": 1.03, "still": 1.0}.get(cam, 1.0)
    cw, ch = W0 / z, H0 / z
    ox = (W0 - cw) / 2 + ((-60 + 120 * p) if cam == "pan" else 0)
    oy = (H0 - ch) / 2
    return (max(0.0, min(ox, W0 - cw)), max(0.0, min(oy, H0 - ch)),
            max(0.0, min(ox, W0 - cw)) + cw, max(0.0, min(oy, H0 - ch)) + ch)


def main():
    vid = B / "vi" / "TK1_video.mp4"
    segs = json.loads((B / "vi" / "TK1_shots.json").read_text(encoding="utf-8"))
    s = segs[0]
    bg = Image.open(ROOT / "assets" / "bg" / (s["bg"] + ".png")).convert("RGB")
    bg = bg.resize((int(W * PAD), int(H * PAD)), Image.LANCZOS)
    p = 0.0  # frame 0
    frame_no_wm = bg.resize((W, H), Image.BILINEAR, box=camera_box(s["cam"], p, bg.width, bg.height)).convert("RGB")
    frame_wm = frame_no_wm.convert("RGBA")
    wm = Image.open(ROOT / "assets" / "brand" / "watermark.png").convert("RGBA").resize((WM_SIZE, WM_SIZE), Image.LANCZOS)
    frame_wm.alpha_composite(wm, WM_POS)
    frame_wm = frame_wm.convert("RGB")

    # lay frame 0 tu video (deu video -> chinh xac 1 frame)
    raw = subprocess.run([FF, "-v", "error", "-i", str(vid), "-vf", "select=eq(n\\,0)", "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    vf = np.frombuffer(raw, dtype=np.uint8).reshape(H, W, 3).astype(np.int16)
    wm_ref = np.asarray(frame_wm).astype(np.int16)
    nw_ref = np.asarray(frame_no_wm).astype(np.int16)

    d_wm = np.abs(vf - wm_ref).mean()
    d_nw = np.abs(vf - nw_ref).mean()
    # rieng vung logo
    reg = (slice(WM_POS[1], WM_POS[1] + WM_SIZE), slice(WM_POS[0], WM_POS[0] + WM_SIZE))
    d_reg_wm = np.abs(vf[reg] - wm_ref[reg]).mean()
    d_reg_nw = np.abs(vf[reg] - nw_ref[reg]).mean()
    print(f"frame 0 · clip {s['bg']} · cam={s['cam']}")
    print(f"  sai lech toan khung  : co logo = {d_wm:.3f} | khong logo = {d_nw:.3f}  (dau = {d_wm < d_nw})")
    print(f"  sai lech VUNG LOGO  : co logo = {d_reg_wm:.3f} | khong logo = {d_reg_nw:.3f}  (dau = {d_reg_wm < d_reg_nw})")
    print(f"  => logo co tren khung: {'CO' if d_reg_wm < d_reg_nw else 'KHONG'}")
    print(f"  vi tri logo: x {WM_POS[0]}-{WM_POS[0]+WM_SIZE}, y {WM_POS[1]}-{WM_POS[1]+WM_SIZE} (H29: 684-780 / 60-156)")


if __name__ == "__main__":
    main()
