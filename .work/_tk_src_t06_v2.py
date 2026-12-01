# -*- coding: utf-8 -*-
"""Prompt + danh sach nen AI THAT cho 11 nen DOC 9:16 Tap 06 (kich ban v2).

Kich ban v2 (30/11/2026) dung 23 nen; 12 da la AI that, 11 con la CROP 16:9
du phong (bao cao 24/11: MiniMax het allowance => phai sinh lai).

ANH THAM CHIEU: assets/bg/_raw/t6_* (vien da cat boi _tk06_prep_refs.py) — giu
dung bo net muc + bang mau cua tap (dong phong cach graphic novel noir).

QUY TAC CHONG CHU (H26 + memory "bo hanh co hoi ve chu"):
  1. BO CHU KHOI PROMPT — mo ta san va/canh co the co chu thi KHONG nhac
     "sign", "banner", "police tape", "license plate", "notice", "label"...
  2. MOTA BE MAT TRONG TRON — "plain unmarked blank surface", "smooth blank
     concrete wall", "unmarked plaster wall", "featureless dark glass".
  3. CAU PHU DINH MANH — "completely blank and unmarked, with no writing,
     no lettering, no characters and no symbols of any kind anywhere".
  4. DAY VAT MANG CHU RA KHOI KHUNG — biển số/hiệu xe chi giai quyet duoc
     bang DOI GOC MAY (memory) => prompt yeu cau goc nhin khong the lo
     bien so / hieu xe.
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"
REFS = os.path.join(ROOT, ".work", "tk06_refs")

# ---------------------------------------------------------------- style chung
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
    "Keep exactly the same subject, mood, ink linework, palette, lighting direction and level of detail "
    "as Picture 1. Extend the scene upward and downward so it fills the vertical frame naturally: "
    "continue the wall, the floor, the ceiling and the background, no letterboxing, no black bars, "
    "no borders, no frame. Place the main subject in the middle band of the frame and keep the upper "
    "third and the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
    "If a person is present, keep them a fully dark silhouette seen from behind or in profile, with no "
    "facial features visible, no visible eyes and no expression. "
)

# Phu dinh MANH (khong dung "no text" don le — memory: phai bo co hoi ve chu)
NEG = (
    "Absolutely no writing anywhere: every visible surface is completely blank and unmarked, "
    "with no writing, no lettering, no characters, no numbers, no symbols and no glyphs of any kind. "
    "No signs, no banners, no placards, no posters, no labels, no stickers, no tags, no logos, no watermark, "
    "no captions, no subtitles, no title, no serial numbers, no license plates, no emblems or badges, "
    "no screen content, no book or paper pages with print, no signage of any kind. "
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "no border, no letterbox bars, no collage, no split screen"
)

# ---------------------------------------------- 11 nen can sinh (v2 script)
# (ten nen doc 9:16, ten file anh tham chieu trong .work/tk06_refs)
PAIRS = [
    # --- TK2.01#9 · TK4.01#1 · TK4.01#8 : hang som / khe hoang ---
    ("tk06_crawlspace_subterranean_tunnel", "t6_crawlspace_subterranean_tunnel.jpg"),
    # --- TK4.01#2 : xuong hoa so ---
    ("tk06_forensic_trowel_damp_soil", "t6_forensic_trowel_damp_soil.jpg"),
    # --- TK4.01#4 : den pin soi vat ---
    ("tk06_flashlight_beam_lime_dust", "t6_flashlight_beam_lime_dust.jpg"),
    # --- TK4.01#5 · TK4.01#9 : ngoi nha ---
    ("tk06_gacy_house_daylight_winter", "t6_gacy_house_daylight_winter.jpg"),
    # --- TK4.01#6 : mat cat nganh tam tri ---
    ("tk06_compartmentalization_floor_section", "t6_psychological_floor_cross_section.jpg"),
    # --- TK4.01#7 : mat chia doi ---
    ("tk06_two_faces_silhouette", "t5_two_faces_silhouette.jpg"),
    # --- TK5.01#6 : doi loi ---
    ("tk06_redflag_externalized_blame", "t6_redflag_externalized_blame.jpg"),
    # --- TK1.01#9 · TK5.01#2 : ho so ---
    ("tk06_dossier_gacy_case_06", "t6_dossier_gacy_case_06.jpg"),
    # --- TK3.01#2 : tram xang ---
    ("tk06_gas_station_neon_midnight", "t6_gas_station_neon_midnight.jpg"),
    # --- TK3.01#6 · TK3.01#9 · TK5.01#3 : xe canh sat ---
    ("tk06_police_entry_summerdale", "t6_police_entry_summerdale.jpg"),
    # --- TK3.01#7 : quay doi goc ---
    ("tk06_diner_counter_officers", "t6_diner_booth_confrontation.jpg"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT RIENG cho nen nao doi CHU DE / DOI GOC (theo tinh huong shot trong
# kich ban v2). Nen giu nguyen chu de thi dung PROMPT_KEEP.
# --------------------------------------------------------------------------
PROMPT_KEEP = STYLE + FRAME + NEG

SCENE_NEW = {
    # TK4.01#6 — "chia ngan nhan thuc": mat cat ngang nha, khoang am bi che giu
    "tk06_compartmentalization_floor_section": (
        "Transform Picture 1 into a new scene: a dark architectural cross-section cutaway of a modest "
        "suburban house, revealing a hidden crawlspace beneath the living room floor and a narrow secret "
        "tunnel running under the bedroom, a dim trapdoor opening in the wooden floorboards above. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the wall, the floor and the background "
        "upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
        "can be overlaid. No people in this image. " + NEG
    ),
    # TK4.01#7 — "hai ngan keo biet lap": mat bo chia doi
    "tk06_two_faces_silhouette": (
        "Transform Picture 1 into a new scene: a single man's dark silhouette whose face is split down "
        "the middle into two completely separate halves, one mask-like half hanging loose and detached, "
        "cold empty clinical room shadow behind him. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the wall and the floor upward and downward, "
        "no letterboxing, no black bars, no borders, no frame. "
        "Place the silhouette in the middle band of the frame and keep the upper third and the lower third "
        "as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No facial features, no visible eyes, no expression. " + NEG
    ),
    # TK3.01#7 — goc nhin moi cung booc: vien canh sat nhu khán giả
    "tk06_diner_counter_officers": (
        "Recompose the SAME scene of Picture 1 from a DIFFERENT camera angle: a wide view from behind two "
        "uniformed police officers seated at the diner counter as an audience, the man in the booth seen "
        "beyond them as a dark silhouette, empty glasses and a beer mug on the counter. "
        "Keep the same booth, the same ink linework, palette, lighting direction and level of detail as "
        "Picture 1. Build a full-bleed vertical 9:16 composition, continue the wall, the floor, the ceiling "
        "and the background upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
        "can be overlaid. "
        "All people are fully dark silhouettes seen from behind, no facial features, no visible eyes, "
        "no expression. " + NEG
    ),
    # TK3.01#6 · TK3.01#9 — xe canh sat: DOI GOC de khong lo bien so / hieu xe
    "tk06_police_entry_summerdale": (
        "Recompose the SAME scene of Picture 1 from a DIFFERENT, LOWER camera angle placed BEHIND the "
        "parked cars, so that ONLY their unlit rear silhouettes and the red tail-light glow are visible "
        "with the snow-covered house and the bare trees beyond. The camera must be low and close behind "
        "the vehicles so no license plate, no door panel, no emblem and no badge of any kind can be seen. "
        "Keep the same ink linework, palette, chiaroscuro lighting and level of detail as Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the snow, the house, the fence and the "
        "background upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
        "can be overlaid. " + NEG
    ),
    # TK3.01#2 — tram xang: mat bien "GAS" (chu) ra khoi khung, doi goc
    "tk06_gas_station_neon_midnight": (
        "Recompose the SAME scene of Picture 1 from a DIFFERENT camera angle: a LOW camera position on the "
        "wet empty forecourt looking up along the underside of the fuel canopy, the cold fluorescent tubes "
        "and the bare support columns in frame, the wet asphalt with sharp reflections in the foreground, "
        "thick fog and dead trees around. The camera must be framed so that the roof fascia of the canopy "
        "is completely out of view and no overhead sign or lettering can appear anywhere in the image. "
        "Keep the same ink linework, palette, lighting direction and level of detail as Picture 1. "
        "Build a full-bleed vertical 9:16 composition, no letterboxing, no black bars, no borders, no frame. "
        "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
        "can be overlaid. " + NEG
    ),
    # TK1.01#9 · TK5.01#2 — ho so: giay trong trang, khong in chu
    "tk06_dossier_gacy_case_06": (
        "Recompose the SAME scene of Picture 1 from a slightly tighter, more top-down camera angle: a "
        "cold detective's desk with a thick closed case file, a magnifying glass resting on it and a "
        "single pair of reading glasses, the open pages of the file completely blank and unmarked, "
        "a blank ruled sheet of paper, venetian blinds behind in shadow. "
        "Every page, sheet, cover and surface is plain and unmarked with no writing, no printing, "
        "no handwriting, no typed characters and no symbols of any kind. "
        "Keep the same ink linework, palette, chiaroscuro lighting and level of detail as Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the desk, the wall and the blinds upward "
        "and downward, no letterboxing, no black bars, no borders, no frame. "
        "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
        "can be overlaid. " + NEG
    ),
}


def prompt_for(name):
    return SCENE_NEW.get(name, PROMPT_KEEP)


def ref_path(ref):
    return os.path.join(REFS, ref)


def missing_refs():
    return [(n, r) for n, r in PAIRS if not os.path.exists(ref_path(r))]


if __name__ == "__main__":
    print("so nen can sinh AI that:", len(PAIRS))
    miss = missing_refs()
    print("thieu anh tham chieu:", miss if miss else "khong co")
    for n, r in PAIRS:
        print("  %-42s <- %-44s %s" % (n, r, "DOI CHU DE/GOC" if n in SCENE_NEW else "giu chu de"))
