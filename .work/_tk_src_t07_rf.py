# -*- coding: utf-8 -*-
"""Nguon nen DOC 9:16 cho 4 nen "CANH BAO DO" (redflag) cua Tap 07 — SPEC v1 (25/11, JA 01/12).

Tinh hinh: KE HOACH md Tap07 (VI) da viet lai 30/11 bo 4 nen redflag, NHUNG
SPEC_AUDIO_CLIP_TAP07.json (ca 3 ngon ngu) van tro toi chung => build video
TK5 bao "thieu anh nen". => Sinh 4 nen nay de SPEC khop du.

QUY TAC CHONG CHU (H26 + memory "bo hanh co hoi ve chu" — 4 buoc):
  1. BO CHU KHOI PROMPT
  2. MOTA BE MAT TRONG TRON
  3. CAU PHU DINH MANH
  4. DAY VAT MANG CHU RA KHOI KHUNG / DOI GOC MAY
     · redflag2: man hinh dien thoai QUAY LUU (chi thay mat lung + quang sang vien)
     · redflag4: dien thoai TAT (man hinh den, khong sang) + sang ban mai LAMNH
     · redflag3: bo den flash / van sang trang, giu tuong toi

ANH THAM CHIEU: assets/bg/_raw/t7_redflag*.png — giu dung bang mau + net muc cua tap.
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"
RAW = os.path.join(ROOT, "assets/bg/_raw")

STYLE = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, "
    "deep pitch-black shadows, cold desaturated grey-blue palette, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
    "gloomy overcast suffocating atmosphere, cold mist, unsettling silence, creeping psychological dread, "
    "hidden crime scene atmosphere, "
)

FRAME = (
    "Recompose the scene of Picture 1 as a full-bleed vertical 9:16 illustration for a mobile phone video. "
    "Keep exactly the same ink linework, palette, lighting direction and level of detail as Picture 1, "
    "but follow the scene description above for the subject and the camera angle. "
    "Extend the scene upward and downward so it fills the vertical frame naturally: "
    "continue the wall, the floor, the ceiling, the trees and the background, no letterboxing, no black bars, "
    "no borders, no frame. Place the main subject in the middle band of the frame and keep the upper "
    "third and the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
    "If a person is present, keep them a fully dark silhouette seen from behind or in profile, with no "
    "facial features visible, no visible eyes and no expression. "
)

NEG = (
    "Absolutely no writing anywhere: every visible surface is completely blank and unmarked, "
    "with no writing, no lettering, no characters, no numbers, no symbols and no glyphs of any kind. "
    "No signs, no banners, no placards, no posters, no labels, no stickers, no tags, no logos, no watermark, "
    "no captions, no subtitles, no title, no serial numbers, no license plates, no emblems or badges, "
    "no screen content, no interface, no menus, no icons, no book or paper pages with print, "
    "no signage of any kind. "
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no warm orange sunrise, no sepia, no warm brown light, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "no border, no letterbox bars, no collage, no split screen"
)

PAIRS = [
    ("tk07_redflag1_isolated_virtual_bubble", "t7_redflag1_isolated_virtual_bubble.png"),
    ("tk07_redflag2_manipulative_text_provocation", "t7_redflag2_manipulative_text_provocation.png"),
    ("tk07_redflag3_performative_grief_stage", "t7_redflag3_performative_grief_stage.png"),
    ("tk07_redflag4_disconnect_phone_dawn", "t7_redflag4_disconnect_phone_dawn.png"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

SCENE_NEW = {
    # TK5.01#3 · #4 · #9 — "Cam bao do 1: Su co lap co he thong"
    # Nguon 16:9: rung cay toi + mot bong bong ky thuat so. Giu nguyen, chi canh 9:16.
    "tk07_redflag1_isolated_virtual_bubble": (
        "Transform Picture 1 into a new scene: a single small human figure standing completely alone "
        "inside a glowing translucent digital bubble, the bubble hovering in the dark among bare twisted "
        "trees in a dead forest, its pale light cutting a clean circle out of the surrounding blackness "
        "while every other tree and every distant space stays completely dark and unreachable. "
        "The figure is a fully dark silhouette seen from behind, no facial features visible, no visible "
        "eyes and no expression. The bubble's surface is smooth and empty with no symbols, no glyphs and "
        "no writing of any kind on it. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the trees and the mist upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the bubble and the isolated figure in the middle band of the frame and keep the upper "
        "third and the lower third as quiet, dark, low-contrast shadow areas where captions can be "
        "overlaid. " + NEG
    ),
    # TK5.01#5 — "Cam bao do 2: Kiem soat cuong che doi lot quan tam"
    # Nguon 16:9: dien thoai tren ban go + bong ngu mat lu. MAN HINH PHAI QUAY LUU.
    "tk07_redflag2_manipulative_text_provocation": (
        "Transform Picture 1 into a new scene: a smartphone lying face-down on a rough wooden table in a "
        "dark alley, so that its SCREEN FACES DOWN and CANNOT BE SEEN AT ALL — the viewer sees only the "
        "plain dark blank back of the device and a thin cold rim of light escaping around its edges onto "
        "the wood. Beside it, a cold shaft of light falls across the empty table. Behind the table stands "
        "a tall figure in a long coat and a hat, seen entirely from behind as a flat black silhouette with "
        "no facial features visible, looming over the phone. The alley walls are bare brick and plaster "
        "with nothing on them, no posters and no notices. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the alley and the walls upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the phone and the standing figure in the middle band of the frame and keep the upper third "
        "and the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No faces, no facial features, no visible eyes. " + NEG
    ),
    # TK5.01#6 — "Cam bao do 3: Tan cong long tu trong va dao nguoc vi the dao duc"
    # Nguon 16:9: bom micro + camera + den flash + bui co ruy bang den.
    # DOI GOC (tu phia khong gia, nhin len bo die) va BO den flash sang trang de giu noir.
    "tk07_redflag3_performative_grief_stage": (
        "Transform Picture 1 into a new scene: a bare wooden lectern on an empty stage, a single old "
        "microphone standing upright on it with a black mourning ribbon draped over the wood, seen from a "
        "LOW camera position in the empty auditorium looking up at the stage. The rows of vacant seats in "
        "the foreground are lost in darkness, and a thin cold spotlight falls on the lectern alone while "
        "every camera and every flashbulb in the scene remains switched off and unlit, so nothing in the "
        "picture is blown out to white. The stage backdrop is a plain dark curtain with no banners, no "
        "symbols and no lettering. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the stage and the dark auditorium upward "
        "and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the lectern and the ribbon in the middle band of the frame and keep the upper third and "
        "the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No people in this image. " + NEG
    ),
    # TK5.01#7 — "Cam bao do 4: Nuoi duong bong toi thay vi tim giai phap y te"
    # Nguon 16:9: dien thoai tren ban cua so + bau tri binh minh. MAN HINH TAT + SANG LAMNH.
    "tk07_redflag4_disconnect_phone_dawn": (
        "Transform Picture 1 into a new scene: a smartphone switched off and disconnected, lying flat on "
        "a bare wooden windowsill with its screen completely dark and blank — no light from it at all, no "
        "interface, no icons and no numbers — beside it a torn sheer curtain hanging still in a draught. "
        "Through the window a COLD PALE GREY-BLUE dawn is breaking over a distant empty hillside, the "
        "light flat and lifeless rather than warm or golden, with heavy grey clouds above it. The room "
        "behind is dark and bare, a stripped bed frame and nothing else. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the window, the curtain and the sky upward "
        "and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the phone and the windowsill in the middle band of the frame and keep the upper third and "
        "the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No people in this image. " + NEG
    ),
}


def prompt_for(name):
    return SCENE_NEW.get(name, STYLE + FRAME + NEG)


def src_path(ref):
    return os.path.join(RAW, ref)


def missing_sources():
    return [(n, r) for n, r in PAIRS if not os.path.exists(src_path(r))]


if __name__ == "__main__":
    print("so nen can sinh:", len(PAIRS))
    miss = missing_sources()
    print("thieu nguon 16:9:", miss if miss else "khong co")
    for n, r in PAIRS:
        p = src_path(r)
        print("  %-46s <- %-46s %6d KB"
              % (n, r, os.path.getsize(p) // 1024 if os.path.exists(p) else 0))
