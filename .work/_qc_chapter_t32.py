#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 32 — kiểm chứng mốc chương trên CHÍNH mp4 (A11 #71).
Trích khung tại mỗi mốc chương (t-2, t-1, t, t+1) cho VI/EN/JA, ghép montage có nhãn.
Chỉ đọc — không sửa file thành phẩm."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[1]
W = R / ".work"
P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
FF = W / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"
OUT = W / "_qc_chapter_t32"
OUT.mkdir(exist_ok=True)

LANGS = {
    "vi": ("timeline_s_t32.json", P / "Tap32" / "xuat_ban" / "Tap32_master.mp4"),
    "en": ("timeline_s_EN_t32.json", P / "Tap32_EN" / "xuat_ban" / "Tap32_EN_master.mp4"),
    "ja": ("timeline_s_JA_t32.json", P / "Tap32_JA" / "xuat_ban" / "Tap32_JA_master.mp4"),
}
OFFSETS = [-2.0, -1.0, 0.0, 1.0]
W_, H_ = 480, 270


def act_starts(tl):
    st = {}
    for it in tl["items"]:
        st.setdefault(it["act"], it["start"])
    return st


def grab(mp4, t, dst):
    cmd = [str(FF), "-y", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", str(mp4),
           "-frames:v", "1", "-vf", f"scale={W_}:{H_}", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0 and dst.exists()


try:
    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
except Exception:
    font = ImageFont.load_default()

report = {}
for lang, (tlf, mp4) in LANGS.items():
    tl = json.loads((W / tlf).read_text(encoding="utf-8"))
    st = act_starts(tl)
    rows = []
    for a in sorted(st):
        t = st[a]
        rows.append((a, t, [t + o for o in OFFSETS]))
    sheet = Image.new("RGB", (W_ * len(OFFSETS), (H_ + 26) * len(rows)), (16, 16, 16))
    d = ImageDraw.Draw(sheet)
    for ri, (a, t, ts) in enumerate(rows):
        for ci, tt in enumerate(ts):
            f = OUT / f"{lang}_act{a}_{tt:08.3f}.png"
            ok = grab(mp4, tt, f)
            y0 = ri * (H_ + 26)
            if ok:
                sheet.paste(Image.open(f).convert("RGB"), (ci * W_, y0 + 26))
            lab = f"act{a} t={t:.2f}s  frame@{tt:.2f}s ({tt/60:.2f}min)"
            d.text((ci * W_ + 6, y0 + 3), lab, fill=(255, 220, 120), font=font)
    out = OUT / f"montage_{lang}.png"
    sheet.save(out)
    report[lang] = {"acts": {a: round(t, 3) for a, t, _ in rows}, "montage": str(out)}
    print(lang, json.dumps(report[lang]["acts"]), "->", out)

(OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print("OK")
