# -*- coding: utf-8 -*-
"""Danh sach 35 nen DOC 9:16 cho clip TikTok Tap 05 — ban 2 (kich ban moi 27/11/2026).

Nguon su that:
  - Ke hoach moi: 02_SAN_XUAT/TIKTOK/Tap05/KE_HOACH_CLIP_TAP05.md  (VN, 50 cau, 30 nen)
  - Ke hoach EN/JA (ban cu 20/11, 54 cau) van dung 4 nen redflag_* => giu lai de EN/JA khong thieu nen
  - +1 nen MOI: tk05_wichita_courtroom_verdict (TK5.01#2-#3: "toa an thành phố Wichita",
    "10 ban an tu chung than") — thay the nen sai nghhia shattered_mask / narcissistic_throne.

MOI nen duoc sinh bang MiniMax image-generation (mcode-tools connector__matrix__generate_image)
voi anh nen 16:9 goc cua Tap 05 (assets/bg/_raw/t5_*) lam ANH THAM CHIEU => giu dung chu de,
bang mau, net muc cua tap. Ratio 9:16 · area 2K.

QUY TAC H26 (khong chu trong anh nen): moi vat mang chu phai BI LOAI BO khoi khung hoac
mo ta la "mat phang trang trơn, khong dau, khong ky tu" — vi "no text" trong prompt khong du.
"""

# (ten nen doc 9:16, file nguon 16:9 trong assets/bg/_raw, mo ta canh + luat bo chu)
SCENES = [
    # ---------------- TK1 — "Van co dia mem" ----------------
    ("tk05_handwritten_note_floppy", "t5_handwritten_note_floppy.jpg",
     "a dark wooden desk at night under a single desk lamp, a sealed manila envelope and a purple "
     "3.5-inch floppy disk lying next to each other, an old brass reading glass, deep shadow "
     "everywhere else; the envelope surface is completely blank and unmarked, the floppy disk "
     "shutter is plain and unlabelled, there is NO paper with writing, no letter, no handwriting, "
     "no printed characters anywhere in the frame"),

    ("tk05_newspaper_classified_494", "t5_newspaper_classified_494.jpg",
     "a dim newspaper newsroom at night, tall stacks of folded newspapers piled on a wooden desk, "
     "an empty wooden chair, a single desk lamp, a dark window behind; the newspapers are folded "
     "closed and seen from a distance so NO print is visible, no headline, no classified ad, "
     "every paper surface is blank and unmarked"),

    ("tk05_purple_floppy_disk", "t5_purple_floppy_disk.png",
     "a close-up of a single purple 3.5-inch floppy disk lying on a dark wooden desk, hard side "
     "light, deep shadow around it, dust in the air; the disk label is completely blank and "
     "unmarked, no brand name, no handwriting, no printed characters anywhere"),

    ("tk05_digital_forensics_lab", "t5_digital_forensics_lab.png",
     "a cramped basement digital forensics laboratory, an old CRT computer on a wooden bench with "
     "a keyboard, a second small monitor, cables, a hanging work lamp; both screens show only "
     "abstract blurred green and grey shapes and waveforms with NO readable characters, no "
     "windows, no icons, every label blank and unmarked"),

    ("tk05_metadata_screen", "t5_metadata_screen.png",
     "a dark room lit only by the cold glow of a computer monitor seen from a steep side angle, a "
     "keyboard, a chair pushed back, a pair of glasses on the desk; the screen shows only soft "
     "horizontal bands of pale light with NO characters and no windows, nothing readable, no text "
     "anywhere in the frame"),

    ("tk05_church_website_search", "t5_church_website_search.png",
     "a dim home study at night; through an open window a small stone church with a steeple stands "
     "alone in the mist; on the desk a closed laptop is turned completely AWAY from the camera so "
     "only its plain back panel is visible, a small desk lamp, cold rain outside; NO screen is "
     "visible, no webpage, no readable text, no logo anywhere"),

    ("tk05_interrogation_confrontation", "t5_interrogation_confrontation.png",
     "a bare police interrogation room, two dark silhouetted men sitting across a bolted metal "
     "table, one wearing a cap, a single hanging lamp above, a one-way mirror in the wall, harsh "
     "overhead light, both faces completely hidden in shadow, no facial features, no expression"),

    ("tk05_amber_eyes_dossier_05", "t5_amber_eyes_dossier_05.png",
     "a closed dark evidence dossier folder lying on a steel table under a single warm amber shaft "
     "of light from a hole in the ceiling, dust motes drifting, everything else in deep black "
     "shadow; the folder cover is completely blank and unmarked, no label, no stamp, no text, no "
     "logo anywhere"),

    # ---------------- TK2 — "Nghi chay 13 nam im lang" ----------------
    ("tk05_fear_of_oblivion", "t5_fear_of_oblivion.png",
     "a long dark archive corridor with tall empty shelves of dusty files receding into blackness, "
     "a single small distant silhouette of a man walking away, one weak overhead lamp; every shelf "
     "label is a blank unmarked card, no readable text, no writing anywhere"),

    ("tk05_detective_war_room", "t5_detective_war_room.png",
     "a cramped investigators' back office at night, a plain bare wall, a wooden table covered with "
     "stacks of blank manila folders, a single lamp, a chair, a coat on a hook; the folders are "
     "completely blank and unmarked, there is no corkboard, no pinned cards, no writing, no text "
     "anywhere"),

    ("tk05_book_manuscript_desk", "t5_book_manuscript_desk.png",
     "a mourning still life on a dark desk: one closed leather book, a single wilting white flower "
     "lying beside it, a melted candle, cold window light; the book cover and pages are completely "
     "blank and unmarked, no title, no printed text, no handwriting anywhere"),

    ("tk05_narcissist_mirror_shadow", "t5_narcissist_mirror_shadow.png",
     "a dark figure in a heavy overcoat standing before a tall antique mirror in a dim room, the "
     "reflection in the glass is a solid pitch-black silhouette with NO facial features at all, a "
     "candle on a dresser, heavy drapes; no face, no eyes, no expression"),

    ("tk05_btk_signature_letter", "t5_btk_signature_letter.png",
     "a sealed manila envelope lying on a dark wooden table with a pen and a desk lamp casting a "
     "hard pool of light, a pair of reading glasses; the envelope face is completely blank and "
     "unmarked, no handwriting, no signature, no letter, no printed characters anywhere"),

    ("tk05_factor_x_shadow", "t5_factor_x_shadow.png",
     "a dim room where a single seated man's shadow is cast on a bare concrete wall by one desk "
     "lamp, and the shadow splits into two overlapping silhouettes of the same man, cold grey "
     "wall, an empty chair; the wall is completely blank with no writing, no chalkboard, no text "
     "anywhere"),

    ("tk05_projection_mask", "t5_projection_mask.png",
     "a blank white theatrical mask lying face down on a dusty concrete floor beside the toe of a "
     "man's shoe, a hard shaft of cold light, deep shadow; the mask surface is completely plain and "
     "unmarked, no lettering, no symbols, and no writing on the floor or the wall"),

    ("tk05_two_faces_silhouette", "t5_two_faces_silhouette.jpg",
     "two identical dark silhouettes of the same man standing face to face in a cold empty "
     "hallway, one in a fedora and coat seen from behind, one bare-headed seen from the front but "
     "with his face entirely in shadow, a shaft of light between them; no facial features, no eyes, "
     "no expression, NO frame, NO border, NO split screen, ONE continuous scene"),

    # ---------------- TK3 — "Nguoi hang xom hoan hao" ----------------
    ("tk05_rader_house_park_city", "t5_rader_house_park_city.png",
     "a modest suburban two-storey house in a quiet mountain town at blue dusk, a picket fence, a "
     "parked sedan in the driveway, bare trees, snow patches, one warm lit window with a figure's "
     "silhouette behind the curtain; no house numbers, no signs, no lettering, no text anywhere"),

    ("tk05_lutheran_church_exterior", "t5_lutheran_church_exterior.png",
     "a small stone church with a steeple in an empty mountain town at cold dusk, bare trees, mist "
     "between the buildings, a single street lamp, no people; the church facade and every board on "
     "it are completely blank and unmarked, no signboard, no lettering, no text anywhere"),

    ("tk05_scout_camp_campfire", "t5_scout_camp_campfire.png",
     "an abandoned scout camp in a cold forest clearing at night, a ring of stones with dead "
     "embers, an empty canvas tent, folding chairs, pine trees, fog; no badges, no flags with "
     "symbols, the tent is plain unmarked canvas, no text anywhere"),

    ("tk05_compliance_truck_street", "t5_compliance_truck_street.png",
     "a plain white municipal compliance truck parked on an empty suburban street at dusk, a "
     "uniformed city employee silhouette standing beside it holding a clipboard, wet asphalt, "
     "street lamp; the clipboard is completely blank with no marks, the truck has no lettering, no "
     "logos, no numbers, no plates, no text anywhere"),

    ("tk05_compliance_measuring_tape", "t5_compliance_measuring_tape.png",
     "a yellow tape measure lying on wet grass beside a concrete kerb, the blade turned away from "
     "the camera so that NO markings or numbers are visible on it, the reel case closed, damp "
     "lawn, cold daylight; no numbers, no scale markings, no text anywhere"),

    ("tk05_concrete_wall_divide", "t5_concrete_wall_divide.framefix.png",
     "a bare concrete wall dividing a warmly lit dining room on one side from a pitch-black field "
     "on the other, an empty wooden chair at the table, a hard shadow line down the middle, cold "
     "light; the wall is completely blank and unmarked, no writing, no graffiti, no text anywhere"),

    ("tk05_family_dinner_warmth", "t5_family_dinner_warmth.png",
     "a warm family dinner table in a modest kitchen, two candles, plain plates and bowls, one "
     "empty chair pulled out, steam rising from a pot, soft amber light; everything on the table "
     "is plain and unprinted, no newspaper, no letter, no labels, no text anywhere"),

    # ---------------- TK4 — "Cu soc ngay cuoi" ----------------
    ("tk05_kerri_rawson_tears", "t5_kerri_rawson_tears.png",
     "a child's bicycle leaning against a porch rail at dusk, a small pair of boots by the door, "
     "soft rain, cold blue light with one warm window behind; no lettering on the bicycle, no "
     "house numbers, no text anywhere"),

    ("tk05_highway_takedown_arrest", "t5_highway_takedown_arrest.png",
     "a roadside arrest at night on a wet highway, a police cruiser with its roof lights flashing, "
     "two officers in dark uniforms holding a man in a heavy coat, mist and headlights, high "
     "contrast noir; the cruiser is completely plain with no lettering, no badge, no numbers, no "
     "plates, no text anywhere"),

    ("tk05_shattered_mask_confession", "t5_shattered_mask_confession.jpg",
     "a cracked white theatrical mask lying in pieces on a dark wooden floor, shards catching a "
     "hard light, a pair of shoes standing beside it, deep shadow; the mask fragments are "
     "completely plain and unmarked, no lettering, no symbols, no text anywhere"),

    ("tk05_narcissistic_throne", "t5_narcissistic_throne.png",
     "an ornate empty high-backed throne in a cold dark hall, heavy drapes, a single shaft of "
     "light from a high window, dust in the air; the throne fabric and the walls are completely "
     "blank and unmarked, no crest, no emblem, no text anywhere"),

    ("tk05_darkened_house_exterior", "t5_darkened_house_exterior.jpg",
     "the same modest suburban house seen at night with every window dark and the streetlamp off, "
     "bare trees, a car under a tarp, mist, deep blue-black shadow; no house numbers, no signs, no "
     "lettering, no text anywhere"),

    # ---------------- TK5 — "Hinh phat dang so hon cai chet" ----------------
    ("tk05_solitary_confinement_cell", "t5_solitary_confinement_cell.png",
     "a narrow prison isolation cell seen from the corridor, a heavy steel door with a small barred "
     "window, a bare concrete bench, a tiny ceiling lamp, cold greenish light, long shadow; the "
     "door and the walls are completely blank and unmarked, no number, no nameplate, no writing, "
     "no text anywhere"),

    ("tk05_redflag_rule_control", "t5_redflag_rule_control.png",
     "a rigid empty corridor of identical closed doors and identical metal filing cabinets, perfect "
     "symmetry, one flickering fluorescent tube, cold green light, oppressive repetition; every "
     "door and cabinet is completely blank and unmarked, no labels, no numbers, no text anywhere"),

    ("tk05_redflag_shallow_affect", "t5_redflag_shallow_affect.png",
     "a bright smiling theatrical mask on a dark stage floor lit by a single harsh spotlight, the "
     "rest of the stage in blackness, dust in the beam; the mask surface is completely plain and "
     "unmarked, no lettering, no symbols, no text anywhere"),

    ("tk05_redflag_secret_trophies", "t5_redflag_secret_trophies.jpg",
     "a hidden cellar shelf of old keepsakes: a pocket watch, a stopped camera, a jewellery box, a "
     "jar of coins, all in deep shadow under one weak lamp; every object is plain and unmarked, no "
     "labels, no engravings, no writing, no text anywhere"),

    ("tk05_redflag_narcissistic_hubris", "t5_redflag_narcissistic_hubris.jpg",
     "a large round mirror in a dark hall cracked across the middle, a single ornate chair facing "
     "it, cold light, dust; the mirror frame and the walls are completely blank and unmarked, no "
     "crest, no lettering, no text anywhere"),

    ("tk05_closing_desk", "t5_closing_typewriter_rose.png",
     "an old typewriter on a dark wooden desk in an empty study at night, a single desk lamp, a "
     "blank sheet of paper in the roller, a cold window behind; the paper is completely blank and "
     "unmarked, no typing, no letters, no words, no text anywhere"),

    # ---------------- NEN MOI (kich ban moi TK5) ----------------
    ("tk05_wichita_courtroom_verdict", "t5_sedgwick_courtroom.png",
     "a severe American county courtroom seen from the back of the gallery, the judge's bench in "
     "shadow at the far end, a dark wooden bar rail, empty benches, a single high window with cold "
     "light, heavy grain; the bench, the walls and every surface are completely blank and "
     "unmarked, no seal, no plaque, no lettering, no text anywhere"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# Prompt 4 tang (H21): Style Prefix + Bối cảnh (clause) + Mood + Negative.
# "Picture 1" = anh nen 16:9 goc cua Tap 05 (anh tham chieu).
STYLE_PREFIX = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, "
    "deep pitch-black shadows, cold desaturated grey-blue palette, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
    "gloomy overcast suffocating atmosphere, cold mist, unsettling silence, "
    "creeping psychological dread, hidden crime scene atmosphere, "
)

FRAMING = (
    "Recompose the scene of Picture 1 as a full-bleed vertical 9:16 illustration for a mobile phone "
    "video. Keep exactly the same subject, mood, ink linework, palette, lighting direction and level "
    "of detail as Picture 1. Extend the scene upward and downward so it fills the vertical frame "
    "naturally: continue the wall, the floor, the ceiling and the background, no letterboxing, no "
    "black bars, no borders, no frame. Place the main subject in the middle band of the frame and "
    "keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
    "can be overlaid. If a person is present, keep them a fully dark silhouette seen from behind or in "
    "profile, with no facial features visible, no visible eyes and no expression. "
)

NEGATIVE = (
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "strictly no text, no letters, no words, no numbers, no signs, no labels, no logos, no watermark, "
    "no captions, no subtitles, no title, no border, no letterbox bars, no collage, no split screen"
)


def prompt_for(clause):
    return STYLE_PREFIX + clause + ", " + FRAMING + NEGATIVE


def names():
    return [s[0] for s in SCENES]


if __name__ == "__main__":
    print("so nen can sinh:", len(SCENES))
    for n, r, c in SCENES:
        print("  %-38s <- %-38s (%d tu)" % (n, r, len(c.split())))
