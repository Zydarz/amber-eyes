# -*- coding: utf-8 -*-
"""Sinh 3 nen DOC 9:16 Tap 07 con thieu bang Cloudflare Workers AI FLUX.

LY DO: MiniMax het allowance (402) o lo cuoi => dung Cloudflare FLUX (engine
duoc phep, KHONG dung Kaggle — memory "Chỉ chạy cloudflare không dùng kaggle").

KHAC BIET vs 9 nen MiniMax: Cloudflare FLUX khong nhan anh tham chieu 16:9
=> prompt phai MO TA DAY DU canh (khong viet "Picture 1") + chat kien thuc
graphic novel noir de dong bo voi bo nen hien co.

Output raw : .work/tk_img_raw_t07_cf/tk07_<ten>.jpg  (vuong 1024x1024)
Output final: assets/bg/tk07_<ten>.png 1080x1920 (sau khi crop 9:16 + hau ky noir)

usage: py -3 .work/_tk_gen_bg_t07_cf.py
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flux_client as fc  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t07_cf")

# Tien to phong cach (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §2.1)
STYLE = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, "
    "deep pitch-black shadows, "
)

# Hat nhan sang & bau khong giat (dung chung tap) — §2.2
MOOD = (
    "gloomy overcast suffocating pale grey sky, cold mist floating over the ground, unsettling silence, "
    "creeping psychological dread, hidden crime scene atmosphere, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
)

# Hau to phu dinh — §2.3 + luat chong chu (H26): BO co hoi ve chu
NEG = (
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "absolutely no writing anywhere: every visible surface is completely blank and unmarked, "
    "with no writing, no lettering, no characters, no numbers, no symbols and no glyphs of any kind, "
    "no signs, no banners, no placards, no posters, no labels, no stickers, no logos, no watermark, "
    "no screen content, no interface, no icons, no book or paper pages with print, "
    "no signage of any kind, no border, no letterbox bars, no collage, no split screen. "
)

# Khung: chu thang + 1/3 tren + 1/3 duoi phai toi & trong (vung dat chu TikTok)
FRAME = (
    "Vertical portrait composition for a phone screen: the subject sits in the middle band of the frame, "
    "while the upper third and the lower third are quiet, dark, low-contrast shadow areas with nothing in "
    "them, and the scene fills the whole frame edge to edge with no borders and no letterbox bars. "
)

SCENES = {
    "tk07_digital_lighthouse_beacon_wide": (
        "A lone stone lighthouse on a black rocky headland at night, seen from a much wider and more "
        "distant camera angle, its single rotating beam cutting a pale wedge across the vast dark sky "
        "over a black choppy ocean, thick fog rolling over the water, bare dead trees at the edge of the "
        "frame, a tiny cold blue phone glow barely visible far below in the foreground darkness, most of "
        "the picture given over to empty dark sky and empty black sea. No people in the image. "
    ),
    "tk07_vintage_tv_glee_glow": (
        "An old cathode television set with a rounded glass tube glowing in a dark empty living room, seen "
        "from a low three-quarter angle; the screen gives off only a soft unfocused wash of cold colour "
        "light with no picture, no figures, no faces and no graphics of any kind on it, a girl's dark "
        "silhouette seated very close to the tube seen from behind with no facial features visible, a bare "
        "plaster wall behind her with nothing mounted on it, an empty bare floor, stacked plain books on "
        "the floor beside the set with unmarked spines, cold light raking across the room. "
    ),
    "tk07_closing_rose_closed_dossier": (
        "A thick closed case dossier lying on a dark wooden desk with a single pale white rose resting on "
        "its cover, seen from a close low camera angle so the rose fills much of the middle of the frame, "
        "its petals bright against the dark cover, a black ribbon lying loose beside it, a lit candle in a "
        "holder at the edge of the frame, a shaft of cold light raking across the desk, drifting mist and "
        "the calm of a finished investigation. The dossier's cover is plain unmarked dark leather with no "
        "title, no label, no printing and no embossing of any kind. No people in the image. "
    ),
}

PAIRS = [
    ("tk07_digital_lighthouse_beacon_wide", "t7_digital_lighthouse_beacon.png"),
    ("tk07_vintage_tv_glee_glow", "t7_vintage_tv_glee_glow.jpg"),
    ("tk07_closing_rose_closed_dossier", "t7_closing_dossier_white_rose.png"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    todo = [(n, r) for n, r in PAIRS
            if not os.path.exists(os.path.join(OUT, n + ".jpg"))]
    print("can sinh %d nen bang Cloudflare FLUX (da co: %d)"
          % (len(todo), len(PAIRS) - len(todo)))
    ok = 0
    for name, ref in todo:
        prompt = STYLE + SCENES[name] + MOOD + FRAME + NEG
        dst = os.path.join(OUT, name + ".jpg")
        for attempt in (1, 2, 3):
            try:
                im = fc.generate_image(prompt, steps=4, timeout=120, max_retries=2)
                im.save(dst, "JPEG", quality=95)
                print("  OK %-42s %s  %d KB" % (name, im.size, os.path.getsize(dst) // 1024))
                ok += 1
                break
            except Exception as e:  # noqa: BLE001
                print("  FAIL %-40s attempt %d: %s" % (name, attempt, str(e)[:160]))
                if "hết hạn mức" in str(e) or "Quota Exhausted" in str(e):
                    print("  => het quota Cloudflare, DUNG.")
                    return
                time.sleep(3)
    print("\nTAO XONG: %d/%d" % (ok, len(todo)))


if __name__ == "__main__":
    main()
