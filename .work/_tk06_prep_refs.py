# -*- coding: utf-8 -*-
"""Chuan bi 11 anh tham chieu 16:9 cho nen DOC 9:16 Tap 06 (cat vien/letterbox that).

Ly do: nhieu anh 16:9 goc co vien den/trang deu (ke ca vien TRONG) => model hay
ve lai vien/letterbox tren nen doc 9:16. Cat sach vien truoc khi upload.

Cach do: quet TINH tu mep vao trong, dung khi hang do KHONG con "vach deu"
(std < 6) va den/sang tuyet doi (mean < 16 hoac > 240). Khong dung file goc.

Output: .work/tk06_refs/<ten>.jpg  (vien da cat, chuan 16:9 1536x864)
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = ROOT / "assets" / "bg" / "_raw"
OUT = HERE / "tk06_refs"

REFS = [
    "t6_crawlspace_subterranean_tunnel.png",
    "t6_forensic_trowel_damp_soil.jpg",
    "t6_flashlight_beam_lime_dust.png",
    "t6_gacy_house_daylight_winter.jpg",
    "t6_psychological_floor_cross_section.jpg",
    "t5_two_faces_silhouette.jpg",
    "t6_redflag_externalized_blame.png",
    "t6_dossier_gacy_case_06.png",
    "t6_gas_station_neon_midnight.png",
    "t6_police_entry_summerdale.jpg",
    "t6_diner_booth_confrontation.jpg",
]

STD_MAX = 6.0
DARK_MAX = 16.0
BRIGHT_MIN = 240.0


def scan_from_start(prof):
    """So hang deu tuyet doi (vien) lien tuoc tu dau. Tra ve so hang bo cat."""
    n = 0
    for m, s in prof:
        if s < STD_MAX and (m < DARK_MAX or m > BRIGHT_MIN):
            n += 1
        else:
            break
    return n


def scan_from_end(prof):
    n = 0
    for m, s in reversed(prof):
        if s < STD_MAX and (m < DARK_MAX or m > BRIGHT_MIN):
            n += 1
        else:
            break
    return n


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in REFS:
        src = RAW / f
        with Image.open(src) as im:
            im = im.convert("RGB")
            a = np.asarray(im, dtype=np.float32)
        h, w, _ = a.shape
        rows = list(zip(a.mean(axis=(1, 2)), a.std(axis=(1, 2))))
        cols = list(zip(a.mean(axis=(0, 2)), a.std(axis=(0, 2))))
        t = scan_from_start(rows)
        b = scan_from_end(rows)
        l = scan_from_start(cols)
        r = scan_from_end(cols)
        # khong cat qua 12% khung (an toan)
        t = min(t, int(h * 0.12))
        b = min(b, int(h * 0.12))
        l = min(l, int(w * 0.12))
        r = min(r, int(w * 0.12))
        if t + b >= h or l + r >= w:
            t = b = l = r = 0
        with Image.open(src) as im:
            im = im.convert("RGB")
            if t or b or l or r:
                im = im.crop((l, t, w - r, h - b))
            sw, sh = im.size
            target = sw * 9 / 16
            if sh > target:
                top = int((sh - target) / 2)
                im = im.crop((0, top, sw, top + int(target)))
            else:
                nw = int(sh * 16 / 9)
                left = int((sw - nw) / 2)
                im = im.crop((left, 0, left + nw, sh))
            im = im.resize((1536, 864), Image.Resampling.LANCZOS)
            dst = OUT / (src.stem + ".jpg")
            im.save(dst, "JPEG", quality=94)
        print("  %-42s vien T%3d B%3d L%3d R%3d -> %s %dx%d"
              % (f, t, b, l, r, dst.name, im.size[0], im.size[1]))


if __name__ == "__main__":
    main()
