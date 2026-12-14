# -*- coding: utf-8 -*-
"""Gop vung 1/3 tren / vung giua / 1/3 duoi cua cac nen Tap 17 co be mat de sinh chu (H2).

KHONG ket luan dat/khong dat - chi dua bang chung de nguoi dung (QC) tu quyet dinh.
usage: py -3 .work/_tk_text_zoom_t17.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
OUT = os.path.join(HERE, "_tk17_text_zoom")

# Cac nen Tap 17 co be mat de sinh chu (chon theo prompt: giay/thu/bang/may/chu/so/hop)
TARGETS = [
    "tk17_dispatcher_headset_trembling_desk",      # case sheet + but + coc
    "tk17_computer_engineer_desk_blueprints",       # so do mach + tai lieu + ban ve
    "tk17_financial_collapse_bankruptcy_notices",    # phong thu + to giay + day
    "tk17_sandcastle_day_school_sign_closed",       # don tu thuc + con dau do
    "tk17_two_year_escape_plan_secret_corner",      # but chi + manh giay
    "tk17_fourteen_felony_guilty_plea_docs",        # van ban toa + but
    "tk17_district_attorney_indictment_press",      # hoc + folder + micro
    "tk17_compartmentalization_two_drawers_void",    # anh gia dinh trong keo
    "tk17_evidence_photos_polaroid_clutch",         # anh chup trong nha
    "tk17_amber_eyes_closing_dossier_turpin",       # tap ho so + huy hiệu
    "tk17_inverted_day_night_clock_blinds",         # mat dong ho + rèm che
    "tk17_dispatcher_lifeline_monitor_night",       # man hinh GPS
    "tk17_broadcast_interview_studio_hope",         # micro phong van
    "tk17_hoarded_unopened_toys_boxes",             # hop do choi
    "tk17_complete_social_blindspot_concept",       # lo thuoc + ban chai
    "tk17_dark_house_twelve_siblings_void",         # ngoi nha kin +anh
    "tk17_house_of_horrors_dark_hallway",           # hanh lang + rac + cua
    "tk17_iron_chains_and_bedpost_shadows",         # xich + o khoa
    "tk17_escalation_ropes_to_iron_chains",         # day thung + xich + o khoa
    "tk17_coercive_control_matrix_diagram",         # luoi day + o khoa + cong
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
