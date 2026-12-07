#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sheet soi 2 nua (tren/duoi) cho 5 anh vua sinh lai — de soi mat H26."""
import pathlib
import sys

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG = ROOT / "assets" / "bg"
OUT = ROOT / ".work" / "_jh_text_zoom"

NAMES = [
    "jhtk_tk2_01_penthouse_window",
    "jhtk_tk3_01_three_boxes",
    "jhtk_tk4_02_singapore_datacenter",
    "jhtk_tk6_02_hourglass",
    "jhtk_tk6_06_founders_workshop",
]

W = 900
for name in NAMES:
    im = Image.open(BG / f"{name}.png").convert("RGB")
    w, h = im.size
    top = im.crop((0, 0, w, int(h * 0.52))).resize((W, int(W * 0.52)), Image.LANCZOS)
    bot = im.crop((0, int(h * 0.48), w, h)).resize((W, int(W * 0.52)), Image.LANCZOS)
    sheet = Image.new("RGB", (W, top.height + bot.height + 28), (16, 16, 18))
    d = ImageDraw.Draw(sheet)
    d.text((6, 4), name.replace("jhtk_", "") + "  [TREN]", fill=(235, 200, 110))
    d.text((6, top.height + 16), name.replace("jhtk_", "") + "  [DUOI]", fill=(235, 200, 110))
    sheet.paste(top, (0, 14))
    sheet.paste(bot, (0, top.height + 26))
    out = OUT / f"NEW_{name}.png"
    sheet.save(out)
    print(out.name, sheet.size)
print("xong")
