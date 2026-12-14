# -*- coding: utf-8 -*-
"""Gop vung 1/3 tren / vung giua / 1/3 duoi cua cac nen Tap 18 co be mat de sinh chu (H2).

KHONG ket luan dat/khong dat - chi dua bang chung de nguoi dung (QC) tu quyet dinh.
usage: py -3 .work/_tk_text_zoom_t18.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BG = os.path.join(ROOT, "assets", "bg")
OUT = os.path.join(HERE, "_tk18_text_zoom")

# Cac nen Tap 18 co be mat de sinh chu (chon theo prompt: giay/thu/bang/sach/hop/giay to)
TARGETS = [
    "tk18_missing_children_flyers_wet_pole",        # to giay dan tim tre + cot
    "tk18_fbi_taskforce_map_multistate_flight",     # ban do + giay phu + pushpin
    "tk18_b1_chalk_timeline_blackboard_dark",        # bang den + phan + nut
    "tk18_amber_eyes_closing_dossier_vallow",       # tap ho so + huy hiệu
    "tk18_b2_forensic_evidence_boxes_stacked",      # hop bia carton + nhan
    "tk18_springville_cemetery_tammy_exhumation",   # bia da + man che
    "tk18_b2_shattered_family_tree_sketch",         # ve cay gia pha
    "tk18_light_dark_matrix_ledger_scales",         # so tay da + cot bang
    "tk18_one_hundred_forty_four_thousand_scroll",  # cuon giay da
    "tk18_life_insurance_policy_payout_checks",     # hop dong + the bay + but
    "tk18_social_security_bank_statements_fraud",   # sao ke + kinh luong
    "tk18_wiretap_log_dual_motive_dossier",         # bao cao + de + but + recorder
    "tk18_b3_unmarked_ledger_closed_vault",         # so che + khoa
    "tk18_ada_courtroom_prosecution_evidence_stacks",  # hop ho so + hop bia + o dia
    "tk18_judge_gavel_triple_life_verdict",         # bua + to giay
    "tk18_chad_daybell_trial_death_penalty_notice",  # to don tu + ban lam viec
    "tk18_death_row_order_fremont_seal",            # lenh toa + dan dau vang
    "tk18_tylee_and_jj_memorial_bronze_plaque",     # bia dong tuong niem
    "tk18_golden_rule_child_safety_crest",          # huy hieu + bo luat
    "tk18_rexburg_townhome_empty_lock_police_door",  # cua + o khoa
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
