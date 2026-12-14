# -*- coding: utf-8 -*-
"""Gop vung 1/3 tren cua cac nen co be mat de sinh chu de soi bang mat (H2).

KHONG ket luan dat/khong dat - chi dua bang chung de nguoi dung (QC) tu quyet dinh.
usage: py -3 .work/_tk_text_zoom_t14.py
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
OUT = os.path.join(HERE, "_tk14_text_zoom")

TARGETS = [
    "tk14_c04_betty_teaching_kindergarten_classroom",
    "tk14_cornell_harvard_diplomas",
    "tk14_b4_police_station_lobby_glass_counter",
    "tk14_surrender_police_headquarters",
    "tk14_eroding_confidence_mirror",
    "tk14_b5_leather_bound_journal_fountain_pen",
    "tk14_crested_stationery_threatening_letters",
    "tk14_legal_brief_restraining_orders",
    "tk14_fine_deduction_ledger",
    "tk14_c03_young_dan_med_books_studying",
    "tk14_b4_oak_witness_box_empty_microphone",
    "tk14_daughter_kim_witness_stand",
]

# vung can cat: (y0, y1) theo 1080x1920
CROP_TOP = (0, 640)          # 1/3 tren
CROP_MID = (560, 1200)       # vung giua (san ban, giay to, khung tranh)
CROP_BOT = (1150, 1920)      # 1/3 duoi

CELL_W, CELL_H = 520, 300   # cat 1/3 tren, gap 40px, nang sang 2.0x
GAP = 40
COLS = 3


def bright(im, f=2.0):
    return im.point(lambda v: min(255, int(v * f)))


def main():
    os.makedirs(OUT, exist_ok=True)
    for tag, (y0, y1) in (("top", CROP_TOP), ("mid", CROP_MID), ("bot", CROP_BOT)):
        cells = []
        for name in TARGETS:
            p = os.path.join(BG, name + ".png")
            if not os.path.exists(p):
                print("THIEU", name)
                continue
            with Image.open(p) as im:
                reg = im.convert("RGB").crop((0, y0, im.width, y1))
                reg = bright(reg, 2.0).resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
            cells.append((name, reg))
        rows = (len(cells) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * CELL_W, rows * (CELL_H + GAP)), (12, 12, 14))
        from PIL import ImageDraw
        d = ImageDraw.Draw(sheet)
        for i, (name, cell) in enumerate(cells):
            x = (i % COLS) * CELL_W
            y = (i // COLS) * (CELL_H + GAP)
            sheet.paste(cell, (x, y + GAP))
            d.text((x + 4, y + 12), name[:52], fill=(240, 240, 245))
        out = os.path.join(OUT, "zoom_%s_bright.png" % tag)
        sheet.save(out, "PNG")
        print("->", out, sheet.size, "cells", len(cells))


if __name__ == "__main__":
    main()
