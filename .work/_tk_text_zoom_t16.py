# -*- coding: utf-8 -*-
"""Gop vung 1/3 tren / vung giua / 1/3 duoi cua cac nen Tap 16 co be mat de sinh chu (H2).

KHONG ket luan dat/khong dat - chi dua bang chung de nguoi dung (QC) tu quyet dinh.
usage: py -3 .work/_tk_text_zoom_t16.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
OUT = os.path.join(HERE, "_tk16_text_zoom")

# 16 nen Tap 16 co be mat de sinh chu (chon theo prompt: giay/thu/bang/may/chu/so)
TARGETS = [
    "tk16_a1_c07_snow_covered_porch_unread_mail",     # phong bi + bao + thu tren buoc
    "tk16_a1_c04_unemployment_bank_deficit_letters",   # phong bi sa thai + thu no
    "tk16_accountant_ledger_red_deficit_ink",          # so ke toan + but muc
    "tk16_a1_c06_patricia_theater_script_bedroom",    # tap kich ban + radio
    "tk16_a1_c11_confession_letter_five_pages_pastor",# thu 5 trang + kinh luc
    "tk16_a2_c06_vintage_radio_humming_hymns",         # dial radio
    "tk16_a2_c13_cognitive_dissonance_moral_trap",     # can + sach + chia khoa
    "tk16_a3_c08_selfish_preservation_masked_piety",   # ghi chu + ve + ban tho
    "tk16_a2_c11_detectives_studying_ocpd_profile",   # ho so + kinh luc
    "tk16_a4_c03_richard_walter_profiler_notes",       # bao cao chan doan
    "tk16_a4_c01_yellowed_mugshot_challenge",          # anh luu tru + hop thu
    "tk16_vintage_crt_television_broadcast_amw",       # man hinh CRT
    "tk16_a4_c05_americas_most_wanted_broadcast_screen",  # man hinh phat song
    "tk16_richmond_accounting_office_desk_arrest",     # may cong + giay + coc tay
    "tk16_a4_c11_fingerprint_card_matching_records",   # the lan tay
    "tk16_a5_c03_trenton_prison_cemetery_tombstone",   #bia da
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
        d = ImageDraw.Draw(sheet)
        for i, (name, cell) in enumerate(cells):
            x = (i % COLS) * CELL_W
            y = (i // COLS) * (CELL_H + GAP)
            sheet.paste(cell, (x, y + GAP))
            d.text((x + 4, y + 12), name[:50], fill=(240, 240, 245))
        out = os.path.join(OUT, "zoom_%s_bright.png" % tag)
        sheet.save(out, "PNG")
        print("->", out, sheet.size, "cells", len(cells))


if __name__ == "__main__":
    main()
