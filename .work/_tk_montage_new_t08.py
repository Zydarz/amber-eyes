# -*- coding: utf-8 -*-
"""Montage rieng cho nhom n moi sinh (13 len) de soi mat (H2/H19: 100% nen moi).

usage: py -3 .work/_tk_montage_new_t08.py
"""
import glob
import os
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
BG = os.path.normpath(os.path.join(HERE, "..", "assets", "bg"))
OUT = os.path.join(HERE, "qc_montage_t08")
os.makedirs(OUT, exist_ok=True)

# 11 nen sinh o vong 2 (12/12/2026 12:09-12:11)
NEW = [
    "tk08_hallucinogen_ritual_hall",
    "tk08_poa_twisted_doctrine",
    "tk08_broken_hippocratic_oath",
    "tk08_apocalypse_prophecy_scroll",
    "tk08_weapons_of_mass_destruction",
    "tk08_devotion_altar_kneeling",
    "tk08_dr_hayashi_umbrella_subway",
    "tk08_grand_courtroom_proceedings",
    "tk08_tokyo_court_witness_stand",
    "tk08_tokyo_court_gavel_strike",
    "tk08_thirteen_death_verdicts",
]


def main():
    files = [os.path.join(BG, n + ".png") for n in NEW]
    files = [f for f in files if os.path.exists(f)]
    cols, cell_w, cell_h, label_h = 3, 360, 640, 22
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        with Image.open(f) as im:
            im = im.convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 5), os.path.basename(f).replace(".png", ""), fill=(235, 235, 240))
    out = os.path.join(OUT, "montage_tk08_new.png")
    sheet.save(out, "PNG")
    print("so anh:", len(files), "->", out, sheet.size)


if __name__ == "__main__":
    main()
