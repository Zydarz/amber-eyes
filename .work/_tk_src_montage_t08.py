# -*- coding: utf-8 -*-
"""Montage 27 anh nen 16:9 goc cua Tap 08 de soi mat truoc khi viet prompt.

Input : assets/bg/_raw/t8_*  (27 anh duoc trong KE_HOACH_CLIP_TAP08.md)
Output: .work/tk_src_montage_t08/<ten>.png  (mot anh moi, nhan vien de doc)
"""
import io
import os
import pathlib
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = ROOT / "assets" / "bg" / "_raw"
OUT = HERE / "tk_src_montage_t08"
OUT.mkdir(parents=True, exist_ok=True)

# 27 nen theo KE_HOACH_CLIP_TAP08.md (bản 2 — 01/12/2026)
NAMES = [
    "t8_todai_red_gate_shadow",
    "t8_asahara_shadow_profile",
    "t8_dossier_elite_scientists",
    "t8_cardiac_surgery_theatre",
    "t8_tokyo_stock_crash_1990",
    "t8_moral_rationalization_books",
    "t8_fragile_boundary_mirror",
    "t8_intellectual_hubris_chess",
    "t8_tokyo_dawn_restored_peace",
    "t8_concrete_cell_isolation",
    "t8_frontal_lobe_brain_scan",
    "t8_hidden_ceiling_hideout",
    "t8_psi_headgear_electrodes",
    "t8_hallucinogen_ritual_hall",
    "t8_poa_twisted_doctrine",
    "t8_buddhist_mandala_distortion",
    "t8_broken_hippocratic_oath",
    "t8_apocalypse_prophecy_scroll",
    "t8_weapons_of_mass_destruction",
    "t8_devotion_altar_kneeling",
    "t8_dr_hayashi_umbrella_subway",
    "t8_grand_courtroom_proceedings",
    "t8_tokyo_court_witness_stand",
    "t8_tokyo_court_gavel_strike",
    "t8_thirteen_death_verdicts",
    "t8_iron_gate_closing",
    "t8_matsumoto_court_dossier",
]

CELL = 640
PAD = 8
LABEL_H = 30


def find(name):
    for ext in (".jpg", ".png", ".jpeg"):
        p = RAW / (name + ext)
        if p.exists():
            return p
    return None


def main():
    miss = []
    for name in NAMES:
        src = find(name)
        if src is None:
            miss.append(name)
            continue
        with Image.open(src) as im:
            im = im.convert("RGB")
            im = im.resize((CELL, int(CELL * im.size[1] / im.size[0])), Image.Resampling.LANCZOS)
            canvas = Image.new("RGB", (CELL, im.size[1] + LABEL_H), (12, 12, 14))
            canvas.paste(im, (0, LABEL_H))
            d = ImageDraw.Draw(canvas)
            d.text((6, 8), name, fill=(230, 230, 235))
            canvas.save(OUT / (name + ".png"), "PNG")
    print("da tao %d anh trong %s" % (len(NAMES) - len(miss), OUT))
    if miss:
        print("THIEU:", miss)


if __name__ == "__main__":
    main()
