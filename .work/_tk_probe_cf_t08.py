# -*- coding: utf-8 -*-
"""Probe Cloudflare FLUX: quota + chat/noir cho nen doc 9:16 Tap 08.

FLUX.1-schnell: bo "negation" (khong co); dung mo ta BE MAT TRONG + "blank/unmarked".
(00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §2.3 — "Negation vo hieu" với FLUX)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flux_client as fc  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t08_cf")
os.makedirs(OUT, exist_ok=True)

STYLE = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, "
)
MOOD = (
    "gloomy overcast suffocating pale grey sky, cold mist floating over the ground, unsettling silence, "
    "creeping psychological dread, hidden crime scene atmosphere, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
)
FRAME = (
    "Vertical portrait composition for a phone screen, the subject sits in the middle band of the frame, "
    "the upper third and the lower third are quiet dark empty shadow areas with nothing in them, "
    "the scene fills the whole frame edge to edge with no borders and no letterbox bars. "
)

SCENE = (
    "A dark subterranean ritual hall of low stone arches drowned in disorienting violet and amber haze, "
    "plain glass vials and metal syringes lying on a plain stone altar beside burning candles, "
    "distorted shadows thrown across the rough cavern walls. "
)

prompt = STYLE + SCENE + MOOD + FRAME
try:
    im = fc.generate_image(prompt, steps=4, timeout=180, max_retries=2)
    p = os.path.join(OUT, "_probe_cf.jpg")
    im.save(p, "JPEG", quality=95)
    print("OK", im.size, p, os.path.getsize(p) // 1024, "KB")
except Exception as e:  # noqa: BLE001
    print("FAIL:", str(e)[:400])
