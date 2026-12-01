# -*- coding: utf-8 -*-
"""Chuan bi ANH THAM CHIEU cho MiniMax: cat vien den (letterbox) + vien trang truoc khi upload.

LY DO:
  · t8_matsumoto_court_dossier co KHUNG TRANG ~45 px (Danh_Sach_Anh_Tap08.md) => MiniMax
    se ve lai khung trang tren nen 9:16 => vi pham H26 (nen full-bleed, khong vien).
  · Nhieu anh goc co vach den letterbox (iron_gate_closing: 182..1354) => MiniMax co the
    ve lai vach den => nen 9:16 co duong lien.
  · Anh tham chieu SACH CHU hon => it chuyen chu xuong nen 9:16.

Output: .work/tk_img_ref_t08/<ten>.jpg (anh 16:9 da cat vien, quality 95)

usage: py -3 .work/_tk_prep_ref_t08.py
"""
import os
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t08 import PAIRS  # noqa: E402

RAW = os.path.normpath(os.path.join(HERE, "..", "assets", "bg", "_raw"))
OUT = os.path.join(HERE, "tk_img_ref_t08")
os.makedirs(OUT, exist_ok=True)

# Anh goc co vien TRANG deu (can cat truoc khi upload): theo Danh_Sach_Anh_Tap08.md
WHITE_FRAME = {"t8_matsumoto_court_dossier": 50}


def find(name):
    """`name` co the co san duoi .jpg/.png — thu ca hai dang."""
    base, ext = os.path.splitext(name)
    cands = [name] if ext else []
    cands += [base + e for e in (".jpg", ".png", ".jpeg")]
    for c in cands:
        p = os.path.join(RAW, c)
        if os.path.exists(p):
            return p
    return None


def content_box(gray, pad=0):
    """Boc vach den (hang/cot max <= 30) + vien trang deu (min >= 200, phan bo sau)."""
    h, w = gray.shape
    rows = np.where(gray.max(axis=1) > 30)[0]
    cols = np.where(gray.max(axis=0) > 30)[0]
    t = int(rows[0]) if len(rows) else 0
    b = int(rows[-1]) + 1 if len(rows) else h
    l = int(cols[0]) if len(cols) else 0
    r = int(cols[-1]) + 1 if len(cols) else w

    # vien trang deu: hang/cot lien tu vien, sang & phan bo nho
    def row_ok(y):
        seg = gray[y]
        return seg.min() >= 195 and seg.max() - seg.min() <= 45

    def col_ok(x):
        seg = gray[:, x]
        return seg.min() >= 195 and seg.max() - seg.min() <= 45

    guard = 0
    while t < b - 1 and row_ok(t) and guard < 120:
        t += 1
        guard += 1
    guard = 0
    while b > t + 1 and row_ok(b - 1) and guard < 120:
        b -= 1
        guard += 1
    guard = 0
    while l < r - 1 and col_ok(l) and guard < 120:
        l += 1
        guard += 1
    guard = 0
    while r > l + 1 and col_ok(r - 1) and guard < 120:
        r -= 1
        guard += 1

    if pad:
        t, l = max(0, t - pad), max(0, l - pad)
        b, r = min(h, b + pad), min(w, r + pad)
    return t, b, l, r


def main():
    print("%-44s %-24s %-24s" % ("nen", "goc", "sau cat vien"))
    for name, ref in PAIRS:
        src = find(ref)
        if not src:
            print("MISSING", ref)
            continue
        dst = os.path.join(OUT, name + ".jpg")
        with Image.open(src) as im:
            im = im.convert("RGB")
            g = np.asarray(im.convert("L"), dtype=np.uint8)
            t, b, l, r = content_box(g)
            if WHITE_FRAME.get(ref.replace(".jpg", "").replace(".png", "")):
                k = WHITE_FRAME[ref.replace(".jpg", "").replace(".png", "")]
                t, l = max(0, t - k), max(0, l - k)
                b, r = min(g.shape[0], b + k), min(g.shape[1], r + k)
            sub = im.crop((l, t, r, b))
            sub.save(dst, "JPEG", quality=95)
            print("%-44s %-24s %-24s %dx%d" % (
                name, "%dx%d" % im.size, "%dx%d" % sub.size, sub.size[0], sub.size[1]))


if __name__ == "__main__":
    main()
