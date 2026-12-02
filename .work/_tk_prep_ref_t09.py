# -*- coding: utf-8 -*-
"""Chuan bi ANH THAM CHIEU cho MiniMax Tap 09: cat vien den (letterbox) + vien trang truoc khi upload.

LY DO:
  · Anh nguon 16:9 cua Tap 09 co vien TRANG deu (cielo_drive_estate_night, spahn_ranch...) =>
    MiniMax se ve lai khung trang tren nen 9:16 => vi pham H26 (nen full-bleed, khong vien).
  · Anh nguon 16:9 co vach den letterbox => MiniMax co the ve lai vach den => nen 9:16 co duong lien.
  · Anh tham chieu SACH CHU hon => it chuyen chu xuong nen 9:16.

Output: .work/tk_img_ref_t09/tk09_<ten>.jpg (anh 16:9 da cat vien, quality 95)

usage: py -3 .work/_tk_prep_ref_t09.py
"""
import os
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t09 import NO_REFERENCE, PAIRS  # noqa: E402

RAW = os.path.normpath(os.path.join(HERE, "..", "assets", "bg", "_raw"))
OUT = os.path.join(HERE, "tk_img_ref_t09")
os.makedirs(OUT, exist_ok=True)

# Anh goc co vien TRANG deu duoc cat truoc khi upload (do 50px). Danh sach rong:
# tu dong phat hien vien trang deu bang content_box() o duoi.
WHITE_FRAME = {}


def find(name):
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

    def row_ok(y):
        seg = gray[y]
        return seg.min() >= 195 and seg.max() - seg.min() <= 45

    def col_ok(x):
        seg = gray[:, x]
        return seg.min() >= 195 and seg.max() - seg.min() <= 45

    # Vien KEM SANG (co phan do, khong deu) — vi du t9_cielo_drive_estate_night (72px).
    # Khong dung duoc row_ok vi min < 195. Dung nguang "sang va doc" de lat vien:
    #   mean >= 195 · min >= 160 · max-min <= 90
    def row_cream(y):
        seg = gray[y].astype(np.int32)
        return (seg.mean() >= 195 and seg.min() >= 160 and (seg.max() - seg.min()) <= 90)

    def col_cream(x):
        seg = gray[:, x].astype(np.int32)
        return (seg.mean() >= 195 and seg.min() >= 160 and (seg.max() - seg.min()) <= 90)

    guard = 0
    while t < b - 1 and (row_ok(t) or row_cream(t)) and guard < 120:
        t += 1
        guard += 1
    guard = 0
    while b > t + 1 and (row_ok(b - 1) or row_cream(b - 1)) and guard < 120:
        b -= 1
        guard += 1
    guard = 0
    while l < r - 1 and (col_ok(l) or col_cream(l)) and guard < 120:
        l += 1
        guard += 1
    guard = 0
    while r > l + 1 and (col_ok(r - 1) or col_cream(r - 1)) and guard < 120:
        r -= 1
        guard += 1

    if pad:
        t, l = max(0, t - pad), max(0, l - pad)
        b, r = min(h, b + pad), min(w, r + pad)
    return t, b, l, r


def main():
    print("%-44s %-14s %-14s %-16s" % ("nen", "goc", "sau cat vien", "can cat vien"))
    for name, ref in PAIRS:
        if name in NO_REFERENCE:
            print("%-44s %-14s %-14s %-16s" % (name, "-", "-", "SINH THUAN (bo anh tham chieu)"))
            continue
        src = find(ref)
        if not src:
            print("MISSING", ref)
            continue
        dst = os.path.join(OUT, name + ".jpg")
        with Image.open(src) as im:
            im = im.convert("RGB")
            g = np.asarray(im.convert("L"), dtype=np.uint8)
            t, b, l, r = content_box(g)
            key = ref.replace(".jpg", "").replace(".png", "")
            if key in WHITE_FRAME:
                k = WHITE_FRAME[key]
                t, l = max(0, t - k), max(0, l - k)
                b, r = min(g.shape[0], b + k), min(g.shape[1], r + k)
            sub = im.crop((l, t, r, b))
            sub.save(dst, "JPEG", quality=95)
            cut = ""
            if (l, t, r, b) != (0, 0, im.size[0], im.size[1]):
                cut = "cat %d/%d/%d/%d" % (l, t, r, b)
            print("%-44s %-14s %-14s %-16s" % (
                name, "%dx%d" % im.size, "%dx%d" % sub.size, cut))


if __name__ == "__main__":
    main()
