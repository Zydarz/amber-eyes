# -*- coding: utf-8 -*-
"""Sinh 4 nen DOC 9:16 "canh bao do" (redflag) Tap 07 bang Cloudflare Workers AI FLUX.

LY DO: MiniMax het credit ("image generation needs at least 100 credits") =>
dung Cloudflare FLUX (engine duoc phep, KHONG dung Kaggle).

KHAC BIET vs MiniMax: Cloudflare FLUX khong nhan anh tham chieu => prompt phai
MO TA DAY DU canh (khong viet "Picture 1") + chat kien thuc graphic novel noir
de dong bo voi bo nen hien co.

Output raw : .work/tk_img_raw_t07_rf_cf/tk07_<ten>.jpg (vuong 1024x1024)
Output final: assets/bg/tk07_<ten>.png 1080x1920 (sau khi crop 9:16 + hau ky noir)

usage: py -3 .work/_tk_gen_bg_t07_rf_cf.py
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flux_client as fc  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t07_rf_cf")

# Tien to phong cach (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §2.1)
STYLE = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, "
    "deep pitch-black shadows, "
)

MOOD = (
    "gloomy overcast suffocating pale grey sky, cold mist floating over the ground, unsettling silence, "
    "creeping psychological dread, hidden crime scene atmosphere, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
)

NEG = (
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no warm orange sunrise, no sepia, no warm brown light, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "absolutely no writing anywhere: every visible surface is completely blank and unmarked, "
    "with no writing, no lettering, no characters, no numbers, no symbols and no glyphs of any kind, "
    "no signs, no banners, no placards, no posters, no labels, no stickers, no logos, no watermark, "
    "no screen content, no interface, no icons, no book or paper pages with print, "
    "no signage of any kind, no border, no letterbox bars, no collage, no split screen. "
)

FRAME = (
    "Vertical portrait composition for a phone screen: the subject sits in the middle band of the frame, "
    "while the upper third and the lower third are quiet, dark, low-contrast shadow areas with nothing in "
    "them, and the scene fills the whole frame edge to edge with no borders and no letterbox bars. "
)

SCENES = {
    # TK5.01#3 · #4 · #9 — "Cam bao do 1: Su co lap co he thong"
    "tk07_redflag1_isolated_virtual_bubble": (
        "A single small human figure standing completely alone inside a glowing translucent digital "
        "bubble, the bubble hovering in the dark among bare twisted trees in a dead forest, its pale "
        "light cutting a clean circle out of the surrounding blackness while every other tree and every "
        "distant space stays completely dark and unreachable. The figure is a fully dark silhouette seen "
        "from behind, with no facial features and no visible eyes. The bubble's surface is smooth and "
        "empty with no symbols, no glyphs and no writing of any kind on it. No people visible elsewhere. "
    ),
    # TK5.01#5 — "Cam bao do 2: Kiem soat cuong che doi lot quan tam"
    "tk07_redflag2_manipulative_text_provocation": (
        "A smartphone lying face-down on a rough wooden table in a dark alley, so that its screen faces "
        "down and cannot be seen at all — only the plain dark blank back of the device and a thin cold "
        "rim of light escaping around its edges onto the wood. Beside it a cold shaft of light falls "
        "across the empty table. Behind the table stands a tall figure in a long coat and a hat, seen "
        "entirely from behind as a flat black silhouette with no facial features, looming over the "
        "phone. The alley walls are bare brick and plaster with nothing on them, no posters and no "
        "notices. "
    ),
    # TK5.01#6 — "Cam bao do 3: Tan cong long tu trong va dao nguoc vi the dao duc"
    "tk07_redflag3_performative_grief_stage": (
        "A bare wooden lectern on an empty stage with a single old microphone standing upright on it "
        "and a black mourning ribbon draped over the wood, seen from a low camera position in the empty "
        "auditorium looking up at the stage. The rows of vacant seats in the foreground are lost in "
        "darkness, and a thin cold spotlight falls on the lectern alone while every camera and every "
        "flashbulb in the scene stays switched off and unlit, so nothing in the picture is blown out to "
        "white. The stage backdrop is a plain dark curtain with no banners, no symbols and no "
        "lettering. "
    ),
    # TK5.01#7 — "Cam bao do 4: Nuoi duong bong toi thay vi tim giai phap y te"
    "tk07_redflag4_disconnect_phone_dawn": (
        "A smartphone switched off and disconnected, lying flat on a bare wooden windowsill with its "
        "screen completely dark and blank — no light from it at all, no interface, no icons and no "
        "numbers — beside it a torn sheer curtain hanging still in a draught. Through the window a cold "
        "pale grey-blue dawn is breaking over a distant empty hillside, the light flat and lifeless "
        "rather than warm or golden, with heavy grey clouds above it. The room behind is dark and bare, "
        "a stripped bed frame and nothing else. "
    ),
}

PAIRS = [
    ("tk07_redflag1_isolated_virtual_bubble", "t7_redflag1_isolated_virtual_bubble.png"),
    ("tk07_redflag2_manipulative_text_provocation", "t7_redflag2_manipulative_text_provocation.png"),
    ("tk07_redflag3_performative_grief_stage", "t7_redflag3_performative_grief_stage.png"),
    ("tk07_redflag4_disconnect_phone_dawn", "t7_redflag4_disconnect_phone_dawn.png"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    todo = [(n, r) for n, r in PAIRS if not os.path.exists(os.path.join(OUT, n + ".jpg"))]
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
                print("  OK %-46s %s  %d KB" % (name, im.size, os.path.getsize(dst) // 1024))
                ok += 1
                break
            except Exception as e:  # noqa: BLE001
                print("  FAIL %-42s attempt %d: %s" % (name, attempt, str(e)[:160]))
                if "hết hạn mức" in str(e) or "Quota Exhausted" in str(e):
                    print("  => het quota Cloudflare, DUNG.")
                    return
                time.sleep(3)
    print("\nTAO XONG: %d/%d" % (ok, len(todo)))


if __name__ == "__main__":
    main()
