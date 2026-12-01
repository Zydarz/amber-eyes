# -*- coding: utf-8 -*-
"""Nguon nen DOC 9:16 cho Tap 07 (kich ban v2 30/11/2026) — 12 nen CON THIEU.

Kich ban v2 (30/11) dung 26 nen doc (VI 25 / EN 26 / JA 26). 14 nen da co san
(assets/bg/tk07_*.png, sinh 24/11). 12 nen sau day THIEU file -> sinh moi.

QUY TAC CHONG CHU (H26 + memory "bo hanh co hoi ve chu" — 4 buoc):
  1. BO CHU KHOI PROMPT — mo ta san/canh co the co chu thi KHONG nhac
     "banner", "sign", "label", "poster", "timer", "timestamp", "confession text",
     "indictment text"... Bo hanh: doi GOC MAY de viet mong.
  2. MOTA BE MAT TRONG TRON — "plain unmarked desk", "bare plaster wall",
     "blank featureless screen glow", "smooth blank dark wood".
  3. CAU PHU DINH MANH — "completely blank and unmarked, with no writing, no
     lettering, no characters, no numbers, no symbols of any kind anywhere".
  4. DAY VAT MANG CHU RA KHOI KHUNG — man hinh phone/TV: doi goc (manhinh quay
     lui / goc rat nho) hoac "blank featureless glow, no interface"; ban co
     chu: bo bang khoi khung; bia: "plain unmarked cover, no embossing".

ANH THAM CHIEU: assets/bg/_raw/t7_*.png|jpg (nen 16:9 goc cua Tap 07) — giu dung
bang mau + net muc cua tap (dong phong cach graphic novel noir). Noi dung canh
do PROMPT tu mo ta (Scene content) — tham chieu chi lo net muc/bang mau.

Output raw : .work/tk_img_raw_t07_v2/tk07_<ten>.jpg
Output final: assets/bg/tk07_<ten>.png (1080x1920)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"
RAW = os.path.join(ROOT, "assets/bg/_raw")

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
    "Keep exactly the same ink linework, palette, lighting direction and level of detail as Picture 1, "
    "but follow the scene description above for the subject and the camera angle. "
    "Extend the scene upward and downward so it fills the vertical frame naturally: "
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
    "no screen content, no interface, no menus, no icons, no book or paper pages with print, "
    "no signage of any kind, no coordinate markings, no clock face markings, no printed chess coordinates. "
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "no border, no letterbox bars, no collage, no split screen"
)

# ---------------------------------------------- 12 nen can sinh (v2 script)
# (ten nen doc 9:16, ten file anh tham chieu 16:9 trong assets/bg/_raw)
PAIRS = [
    # --- TK3.01#8 · TK3.01#9 : vui dai trung tam / san bong ---
    ("tk07_baseball_field_charity_empty", "t7_baseball_field_charity_empty.png"),
    # --- TK3.01#5 : vỏ bọc con gai ngoan ---
    ("tk07_clinical_depression_shadow", "t7_clinical_depression_shadow.png"),
    # --- TK3.01#1 · TK3.01#6 : mat na san khau ---
    ("tk07_drama_masks_digital_glitch", "t7_drama_masks_digital_glitch.jpg"),
    # --- TK3.01#7 : nguoi bi bien thanh con tot ---
    ("tk07_psychological_coercion_chess", "t7_psychological_coercion_chess.jpg"),
    # --- TK4.01#1 · TK4.01#2 · TK4.01#6 : tin nhan tu thu ---
    ("tk07_confession_text_timestamp", "t7_confession_text_timestamp.png"),
    # --- TK4.01#3 : tay run ---
    ("tk07_witness_trembling_phone", "t7_witness_trembling_phone.png"),
    # --- TK4.01#4 · TK4.01#7 : cuoc goi keo dai ---
    ("tk07_incoming_call_timer_40min", "t7_incoming_call_timer_40min.jpg"),
    # --- TK4.01#5 · TK4.01#9 : hai man hinh doi chieu ---
    ("tk07_two_phone_screens_contrast", "t7_two_phone_screens_contrast.png"),
    # --- TK4.01#8 : ho so ---
    ("tk07_bristol_county_indictment_stamp", "t7_bristol_county_indictment_stamp.jpg"),
    # --- TK3.01#2 · TK3.01#4 : TV ---
    ("tk07_vintage_tv_glee_glow", "t7_vintage_tv_glee_glow.jpg"),
    # --- TK5.01#7 : bien phao ---
    ("tk07_digital_lighthouse_beacon_wide", "t7_digital_lighthouse_beacon.png"),
    # --- TK5.01#10 (EN) · TK3.01#10 (JA) : the ket — goc quay thu 2 ---
    ("tk07_closing_rose_closed_dossier", "t7_closing_dossier_white_rose.png"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT RIENG cho tung nen. Moi canh mo ta RO + quy tac bo co hoi ve chu
# da ap (doi goc man hinh, bo bang co chu, be mat trong tron).
# --------------------------------------------------------------------------
SCENE_NEW = {
    # TK3.01#8 · TK3.01#9 — vui dai trung tam / san bong: DOI GOC de khong co
    # bang/bieu trong khung. Camera thap tren san, huong ra san trong, khung
    # day treo nằm NGOAI khung.
    "tk07_baseball_field_charity_empty": (
        "Transform Picture 1 into a new scene: a deserted small-town baseball field at dusk seen from a "
        "LOW camera position standing on the grass of the infield, the worn dirt diamond and the empty "
        "pitcher's mound in the foreground, rows of vacant wooden bleachers fading into cold mist on "
        "one side, a single cold spotlight switched on over an empty raised stage platform beyond the "
        "outfield. The camera is aimed across the open field toward the distant unlit stage, so that the "
        "fence line behind it is completely out of view and nothing is hung on any fence or wall. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the sky, the grass and the ground "
        "upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the empty stage and the spotlight in the middle band of the frame and keep the upper "
        "third and the lower third as quiet, dark, low-contrast shadow areas where captions can be "
        "overlaid. No people in this image. " + NEG
    ),
    # TK3.01#5 — vỏ bọc con gai ngoan: phong khám, ban trong tron, moi hoa
    # ban DUOC ve no (nhưng hoa bi cam lai mat - phai trong tron).
    "tk07_clinical_depression_shadow": (
        "Transform Picture 1 into a new scene: a cold clinical office chair standing alone in a bare "
        "room, a teenage girl sitting very still and perfectly composed in it, seen as a fully dark "
        "silhouette in profile with no facial features visible, her posture rigid and rehearsed. The "
        "desk beside her is completely bare and unmarked: no papers, no folders, no books, no pens, "
        "no photographs, nothing lying on it at all. The wall behind is plain bare plaster with no "
        "posters, no frames, no pictures, no notices and no fixture other than the chair. "
        "Flat overcast light from an unseen window, cold and lifeless. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the wall and the floor upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the seated girl in the middle band of the frame and keep the upper third and the lower "
        "third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No facial features, no visible eyes, no expression. " + NEG
    ),
    # TK3.01#1 · TK3.01#6 — mat na san khau: giữ mat na, che man hinh sau
    # (man hinh la noi AI hay ve chu).
    "tk07_drama_masks_digital_glitch": (
        "Transform Picture 1 into a new scene: a single cracked theatrical tragedy mask lying on a "
        "dark table, a fracture running across the cheek, a cold rim of light along its edge, and "
        "around it a scatter of abstract digital glitch fragments rendered as pure blocks of light, "
        "scan lines and static noise. The glitch fragments must read as pure light and noise only, "
        "never as letters, digits, symbols or any recognisable character. "
        "The wall behind is plain cracked concrete with no posters, no frames, no notices and nothing "
        "mounted on it. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the table and the wall upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the mask in the middle band of the frame and keep the upper third and the lower third "
        "as quiet, dark, low-contrast shadow areas where captions can be overlaid. " + NEG
    ),
    # TK3.01#7 — nguoi bi bien thanh con tot: ban co, BO chu toan cuc
    # (toan bo chu nen go, bien mat khoi khung).
    "tk07_psychological_coercion_chess": (
        "Transform Picture 1 into a new scene: a chessboard seen from a low three-quarter angle on a "
        "bare dark wooden table, where the pieces are small human figures instead of carved chessmen, "
        "and a shadowed hand moves one of them. The board's edges are plain smooth dark wood with no "
        "coordinate markings, no letters and no numbers anywhere, and the squares are plain alternating "
        "black and pale ivory. No other object, no notebook, no clock, no papers on the table. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the table and the dark background "
        "upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the chessboard and the shadowed hand in the middle band of the frame and keep the upper "
        "third and the lower third as quiet, dark, low-contrast shadow areas where captions can be "
        "overlaid. The hand is a fully dark silhouette with no visible fingers detail, no jewellery. "
        + NEG
    ),
    # TK4.01#1 · TK4.01#2 · TK4.01#6 — tin nhan tu thu: DOI GOC — man hinh
    # QUAY LUI (chi thay canh vien + quang sang viet lan ra).
    "tk07_confession_text_timestamp": (
        "Transform Picture 1 into a new scene: two trembling hands holding a smartphone in a dark "
        "room, the phone turned so that its SCREEN FACES AWAY from the camera and is completely out of "
        "sight — the viewer sees only the plain dark blank back of the device and a cold rim of light "
        "escaping around its edges and spilling across the fingers. Nothing on the device's surface "
        "can be seen at all. The room behind is bare and empty, plain dark wall, no furniture, no "
        "frames, no notices. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the wall and the darkness upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the hands and the phone in the middle band of the frame and keep the upper third and "
        "the lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No faces, no facial features, no visible eyes. " + NEG
    ),
    # TK4.01#3 — tay run: man hinh quay lui nhu tren.
    "tk07_witness_trembling_phone": (
        "Transform Picture 1 into a new scene: a pair of hands visibly trembling while holding a "
        "smartphone in a dark empty room, the phone held so that its SCREEN FACES AWAY from the camera "
        "and cannot be seen at all — only the plain dark blank back of the device and a thin cold glow "
        "escaping around its edges onto the fingers. Beside the hands on the bare table stands a plain "
        "glass of water. Behind them, through a rain-flecked window, a blurred empty street with no "
        "shop fronts, no signs and no lettering of any kind. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the room and the window upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the trembling hands in the middle band of the frame and keep the upper third and the "
        "lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No faces, no facial features, no visible eyes. " + NEG
    ),
    # TK4.01#4 · TK4.01#7 — cuoc goi keo dai: man hinh o GOC RAT NHO + blank
    # glow (khong co interface, khong co so).
    "tk07_incoming_call_timer_40min": (
        "Transform Picture 1 into a new scene: a smartphone lying face-up on the wet hood of a parked "
        "car at night, seen from a very low grazing angle almost level with the hood, so the screen is "
        "seen only as a thin sliver of cold light with NO interface visible on it at all — the screen "
        "reads as a blank featureless glow with no graphics, no icons, no numbers and no symbols. The "
        "car is an unlit dark silhouette seen from the side, with no plate, no badge, no emblem and no "
        "door panel visible. Cold instrument light, wet asphalt, fog. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the hood and the dark street upward "
        "and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the phone and the hood in the middle band of the frame and keep the upper third and the "
        "lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. " + NEG
    ),
    # TK4.01#5 · TK4.01#9 — hai man hinh doi chieu: ca hai man hinh blank glow,
    # MOT MANH SANG MOT MANH DIM, khong noi dung.
    "tk07_two_phone_screens_contrast": (
        "Transform Picture 1 into a new scene: two smartphones lying face-up side by side on a wet dark "
        "surface at night, seen from a low three-quarter angle, one screen glaring with cold white light "
        "and the other much dimmer. Both screens are completely blank featureless glows with NO "
        "interface, NO content, NO graphics, NO icons and NO characters on them — only pure light. Cold "
        "mist curls across the surface, a blurred empty city skyline far behind with no signs and no "
        "lettering. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the surface and the skyline upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the two phones in the middle band of the frame and keep the upper third and the lower "
        "third as quiet, dark, low-contrast shadow areas where captions can be overlaid. " + NEG
    ),
    # TK4.01#8 — ho so: bia DONG, mat sap, con dau SMOOTH khong ky tu.
    "tk07_bristol_county_indictment_stamp": (
        "Transform Picture 1 into a new scene: a thick closed county case folder lying on a bare "
        "detective's desk under cold fluorescent light, photographed from a tight top-down angle so that "
        "only the CLOSED folder is in frame and no loose page is visible. The folder's cover is plain "
        "unmarked dark cardboard with no title, no label, no printing and no embossing of any kind. "
        "Beside it sits a heavy round crimson wax seal whose surface is completely smooth and blank — "
        "no impression, no emblem, no monogram and no lettering — together with a plain brass paper "
        "weight shaped like a simple block. Nothing else on the desk. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the desk and the background upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the folder and the seal in the middle band of the frame and keep the upper third and the "
        "lower third as quiet, dark, low-contrast shadow areas where captions can be overlaid. " + NEG
    ),
    # TK3.01#2 · TK3.01#4 — TV: man hinh chi la vet mau loe, TUONG (bo chu),
    # tuong phong trong tron (bo poster).
    "tk07_vintage_tv_glee_glow": (
        "Transform Picture 1 into a new scene: an old cathode television set glowing in a dark living "
        "room, seen from a low three-quarter angle, its screen emitting only a soft unfocused wash of "
        "cold colour light — the screen shows NO picture, NO figures, NO faces, NO graphics and NO "
        "characters of any kind, just an abstract blur of light. A girl's silhouette sits very close to "
        "the screen, seen from behind as a completely dark shape with no facial features visible. The "
        "wall behind is plain bare plaster with no posters, no pictures, no frames and no notices; the "
        "floor is empty. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the wall and the floor upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the television and the seated silhouette in the middle band of the frame and keep the "
        "upper third and the lower third as quiet, dark, low-contrast shadow areas where captions can "
        "be overlaid. " + NEG
    ),
    # TK5.01#7 — bien phao: GOC QUAY XA HON cung phong hai (H22 tach nên).
    "tk07_digital_lighthouse_beacon_wide": (
        "Transform Picture 1 into a new scene: the SAME lighthouse seen from a much wider and more "
        "distant camera angle, its rotating beam cutting across the night sky over a vast black ocean, "
        "a tiny cold phone glow barely visible far below in the foreground darkness, most of the frame "
        "given over to empty dark sky and sea. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the sky, the horizon and the sea "
        "upward and downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the lighthouse in the middle band of the frame and keep the upper third and the lower "
        "third as quiet, dark, low-contrast shadow areas where captions can be overlaid. "
        "No people in this image. " + NEG
    ),
    # TK5.01#10 (EN) · TK3.01#10 (JA) — the ket: GOC QUAY thu 2 (sat hon,
    # thap hon) cua the ho so + hoa hong trang.
    "tk07_closing_rose_closed_dossier": (
        "Transform Picture 1 into a new scene: the SAME closed case dossier with a single white rose "
        "resting on it, but seen from a CLOSER and LOWER camera angle than Picture 1 — the rose fills "
        "more of the middle of the frame, its petals pale against the dark cover, a black ribbon lying "
        "loose beside it, a shaft of cold light raking across the desk. The dossier's cover is plain "
        "unmarked dark leather with no title, no label, no printing, no embossing and no badge of any "
        "kind; the rose stem and the ribbon carry no writing either. "
        "Keep the exact ink linework, palette, chiaroscuro lighting and level of detail of Picture 1. "
        "Build a full-bleed vertical 9:16 composition, continue the desk and the darkness upward and "
        "downward, no letterboxing, no black bars, no borders, no frame. "
        "Place the rose and the dossier in the middle band of the frame and keep the upper third and "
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
        sz = os.path.getsize(p) // 1024 if os.path.exists(p) else 0
        print("  %-44s <- %-42s %6d KB" % (n, r, sz))
