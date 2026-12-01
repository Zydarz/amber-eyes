# -*- coding: utf-8 -*-
"""Montage 11 anh nen 16:9 GOC can sinh AI cho Tap 06 (de viet prompt khop canh).

Output: .work/_tk06_src_montage.png  (4 cot x 3 hang, o 420 px)
"""
import pathlib

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = ROOT / "assets" / "bg" / "_raw"

SRC = [
    ("tk06_crawlspace_subterranean_tunnel", "t6_crawlspace_subterranean_tunnel.png"),
    ("tk06_forensic_trowel_damp_soil", "t6_forensic_trowel_damp_soil.jpg"),
    ("tk06_flashlight_beam_lime_dust", "t6_flashlight_beam_lime_dust.png"),
    ("tk06_gacy_house_daylight_winter", "t6_gacy_house_daylight_winter.jpg"),
    ("tk06_compartmentalization_floor_section", "t6_psychological_floor_cross_section.jpg"),
    ("tk06_two_faces_silhouette", "t5_two_faces_silhouette.jpg"),
    ("tk06_redflag_externalized_blame", "t6_redflag_externalized_blame.png"),
    ("tk06_dossier_gacy_case_06", "t6_dossier_gacy_case_06.png"),
    ("tk06_gas_station_neon_midnight", "t6_gas_station_neon_midnight.png"),
    ("tk06_police_entry_summerdale", "t6_police_entry_summerdale.jpg"),
    ("tk06_diner_counter_officers", "t6_diner_booth_confrontation.jpg"),
]

CW, CH = 420, 236
COLS = 4
PAD = 8
LAB = 26


def main():
    rows = (len(SRC) + COLS - 1) // COLS
    W = COLS * (CW + PAD) + PAD
    H = rows * (CH + LAB + PAD) + PAD
    sheet = Image.new("RGB", (W, H), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    for i, (name, ref) in enumerate(SRC):
        r, c = divmod(i, COLS)
        x = PAD + c * (CW + PAD)
        y = PAD + r * (CH + LAB + PAD)
        p = RAW / ref
        with Image.open(p) as im:
            im = im.convert("RGB")
            sw, sh = im.size
            scale = max(CW / sw, CH / sh)
            im = im.resize((int(sw * scale), int(sh * scale)), Image.Resampling.LANCZOS)
            im = im.crop(((im.width - CW) // 2, (im.height - CH) // 2,
                          (im.width - CW) // 2 + CW, (im.height - CH) // 2 + CH))
            sheet.paste(im, (x, y))
        d.text((x + 3, y + CH + 6), "%d. %s" % (i + 1, name.replace("tk06_", "")), fill=(225, 225, 230))
    out = HERE / "_tk06_src_montage.png"
    sheet.save(out, "PNG")
    print("%s  %dx%d" % (out, W, H))


if __name__ == "__main__":
    main()
