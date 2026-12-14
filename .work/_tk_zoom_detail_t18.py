# -*- coding: utf-8 -*-
"""Soi chi tiet 3x (sang 3.0x) cho 6 nen Tap 18 co be mat de sinh chu — bang chung de nguoi dung QC.

KHONG ket luan dat/khong dat - chi dua bang chung de nguoi dung tu quyet dinh.
usage: py -3 .work/_tk_zoom_detail_t18.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
QC = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK", "Tap18", "QC_NEN_9x16")

# (ten nen, nhan can soi) — cat vung giua sat vat the
TARGETS = [
    ("tk18_missing_children_flyers_wet_pole", "to giay dan tim tre tren cot"),
    ("tk18_light_dark_matrix_ledger_scales", "so tay da + cot bang"),
    ("tk18_one_hundred_forty_four_thousand_scroll", "cuon giay so lau"),
    ("tk18_social_security_bank_statements_fraud", "sao ke ngan hang + kinh luong"),
    ("tk18_death_row_order_fremont_seal", "lenh toa + dan dau vang"),
    ("tk18_tylee_and_jj_memorial_bronze_plaque", "bia dong tuong niem"),
]

# cat vung giua: x 22%-78%, y 32%-68% cua 1080x1920
CROP = (int(1080 * 0.22), int(1920 * 0.32), int(1080 * 0.78), int(1920 * 0.68))
CELL_W, CELL_H = 980, 500
GAP = 34
COLS = 1


def bright(im, f=3.0):
    return im.point(lambda v: min(255, int(v * f)))


def main():
    os.makedirs(QC, exist_ok=True)
    cells = []
    for name, why in TARGETS:
        p = os.path.join(BG, name + ".png")
        if not os.path.exists(p):
            print("THIEU", name)
            continue
        with Image.open(p) as im:
            reg = im.convert("RGB").crop(CROP)
            reg = bright(reg, 3.0).resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
        cells.append((name + "  —  " + why, reg))

    rows = (len(cells) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL_W, rows * (CELL_H + GAP)), (12, 12, 14))
    d = ImageDraw.Draw(sheet)
    for i, (label, cell) in enumerate(cells):
        x = (i % COLS) * CELL_W
        y = (i // COLS) * (CELL_H + GAP)
        sheet.paste(cell, (x, y + GAP))
        d.text((x + 4, y + 10), label[:120], fill=(240, 240, 245))
    out = os.path.join(QC, "Zoom_chi_tiet_bright.png")
    sheet.save(out, "PNG")
    print("->", out, sheet.size, "cells", len(cells))


if __name__ == "__main__":
    main()
