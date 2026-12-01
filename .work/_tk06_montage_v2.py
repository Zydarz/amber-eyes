# -*- coding: utf-8 -*-
"""Montage 23 nen DOC 9:16 Tap 06 (kich ban v2) de QC soi mat.

O 512 px, 4 cot x 6 hang -> 2100 x 3500.
Output: .work/_tk06_montage_v2.png
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DST = ROOT / "assets" / "bg"

MAP = json.loads((HERE / "_tk06_v2_map.json").read_text(encoding="utf-8"))
NEED = sorted(MAP["VI"]["per_bg"].keys())

CW, CH = 480, 853
COLS = 4
PAD = 10
LAB = 30


def main():
    rows = (len(NEED) + COLS - 1) // COLS
    W = COLS * (CW + PAD) + PAD
    H = rows * (CH + LAB + PAD) + PAD
    sheet = Image.new("RGB", (W, H), (14, 14, 18))
    d = ImageDraw.Draw(sheet)
    for i, name in enumerate(NEED):
        r, c = divmod(i, COLS)
        x = PAD + c * (CW + PAD)
        y = PAD + r * (CH + LAB + PAD)
        p = DST / (name + ".png")
        if not p.exists():
            d.text((x + 4, y + CH // 2), "THIEU " + name, fill=(255, 90, 90))
            continue
        with Image.open(p) as im:
            im = im.convert("RGB").resize((CW, CH), Image.Resampling.LANCZOS)
            sheet.paste(im, (x, y))
        ids = MAP["VI"]["per_bg"][name]
        d.text((x + 3, y + CH + 8), "%02d. %s" % (i + 1, name.replace("tk06_", "")), fill=(230, 230, 235))
        d.text((x + 3, y + CH + 20), "    %d shot: %s" % (len(ids), " ".join(ids)), fill=(150, 150, 158))
    out = HERE / "_tk06_montage_v2.png"
    sheet.save(out, "PNG")
    print("%s  %dx%d  (%d nen)" % (out, W, H, len(NEED)))


if __name__ == "__main__":
    main()
