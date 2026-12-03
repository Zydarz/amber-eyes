# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 09 + nguon 16:9 goc.

Nguon su that: 02_SAN_XUAT/TIKTOK/Tap09/KE_HOACH_CLIP_TAP09.md (+ _EN, + _JA)
  6 clip (TK1..TK6) · 51 cau thoai · 29 nen duy nhat (ma t9_*) · DUNG CHUNG ca 3 ngon ngu VI/EN/JA.
  29 nen = dung 29 nen 16:9 goc cua Tap 09 (assets/bg/_raw/t9_*).

AI-that: dung anh nen 16:9 goc cua Tap 09 (assets/bg/_raw/t9_*) lam ANH THAM CHIEU cho
MiniMax 9:16 (area 2K) -> giu dung chu de + bang mau + net muc cua tap
(dong phong cach graphic novel noir / game cinematic noir).

QUY TAC H21 (prompt 4 tang): Style Prefix + Boi canh + Mood tam ly hoc + Negative.
QUY TAC H26: anh nen SACH CHU 100% - cam chu, nhan, giay to, manh hinh phai trong.
QUY TAC H19: nen phai co NOI DUNG CANH khop loi - khong duoc la nen truu tuong.
QUY TAC H1/V5: nguoi that chi hien dang bong, mat chim hoan toan.
QUY TAC §6.1 (T11): MENH DE PHU DINH khong du - phai GOS thong tin chu khoi prompt +
  MO TA BE MAT TRONG ("completely blank and unmarked with no writing at all").

Xuat goc: .work/tk_img_raw_t09/tk09_<ten>.jpg -> assets/bg/tk09_<ten>.png (1080x1920)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"
RAW = os.path.join(ROOT, "assets", "bg", "_raw")

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten file nguon 16:9 trong assets/bg/_raw) — theo thu tu clip
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : dot nhap biet thu trieu do, khong lay mot dong ---
    ("tk09_intact_valuables_diorama", "t9_intact_valuables_diorama.jpg"),
    ("tk09_cielo_drive_estate_night", "t9_cielo_drive_estate_night.jpg"),
    ("tk09_cielo_drive_living_room_somber", "t9_cielo_drive_living_room_somber.jpg"),
    ("tk09_retro_radio_broadcast_table", "t9_retro_radio_broadcast_table.jpg"),
    ("tk09_withered_flower_on_asphalt", "t9_withered_flower_on_asphalt.png"),
    ("tk09_bloody_letters_forensic_wall", "t9_bloody_letters_forensic_wall.jpg"),
    ("tk09_invisible_puppet_master_shadow", "t9_invisible_puppet_master_shadow.jpg"),
    ("tk09_manson_shadow_campfire_desert", "t9_manson_shadow_campfire_desert.jpg"),
    ("tk09_amber_eyes_closing_dossier", "t9_amber_eyes_closing_dossier.jpg"),
    # --- TK2 : gia doc ma va bay Hiieu ung Hao quang ---
    ("tk09_spahn_ranch_dilapidated_porch", "t9_spahn_ranch_dilapidated_porch.jpg"),
    ("tk09_haight_ashbury_psychedelic_street", "t9_haight_ashbury_psychedelic_street.jpg"),
    ("tk09_two_faced_benevolent_mask", "t9_two_faced_benevolent_mask.jpg"),
    ("tk09_apocalyptic_desert_hideout", "t9_apocalyptic_desert_hideout.jpg"),
    # --- TK3 : tro choi Creepy Crawling ---
    ("tk09_confiscated_clocks_broken_mirror", "t9_confiscated_clocks_broken_mirror.jpg"),
    ("tk09_midnight_convoy_old_ford", "t9_midnight_convoy_old_ford.jpg"),
    ("tk09_unfreezing_love_bombing_circle", "t9_unfreezing_love_bombing_circle.jpg"),
    ("tk09_cielo_drive_road_sign_shadow", "t9_cielo_drive_road_sign_shadow.jpg"),
    # --- TK4 : thieu nu gia giao va co may tay nao 3 buoc ---
    ("tk09_yearbook_photos_shadow", "t9_yearbook_photos_shadow.jpg"),
    ("tk09_runaway_teenager_bus_stop", "t9_runaway_teenager_bus_stop.jpg"),
    ("tk09_kurt_lewin_three_stages_diagram", "t9_kurt_lewin_three_stages_diagram.jpg"),
    ("tk09_burning_id_cards_ashes", "t9_burning_id_cards_ashes.jpg"),
    ("tk09_vacant_eyes_doll_shadow", "t9_vacant_eyes_doll_shadow.jpg"),
    # --- TK5 : dem thuc tinh cua nguoi me tre Linda Kasabian ---
    ("tk09_cielo_drive_front_gate_fog", "t9_cielo_drive_front_gate_fog.jpg"),
    ("tk09_linda_kasabian_witness_dossier", "t9_linda_kasabian_witness_dossier.jpg"),
    ("tk09_kasabian_escape_night_highway", "t9_kasabian_escape_night_highway.jpg"),
    ("tk09_courtroom_gavel_bench", "t9_courtroom_gavel_bench.jpg"),
    ("tk09_prosecutor_desk_evidence_files", "t9_prosecutor_desk_evidence_files.jpg"),
    # --- TK6 : tay khong cham hung khi van nhan an cao nhat ---
    ("tk09_mastermind_conspiracy_law_book", "t9_mastermind_conspiracy_law_book.jpg"),
    ("tk09_corcoran_state_prison_watchtower", "t9_corcoran_state_prison_watchtower.jpg"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08 (dung san Tap 08 TikTok)
# "Picture 1" = anh nen 16:9 goc cua Tap 09 (anh tham chieu).
# --------------------------------------------------------------------------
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
    "no borders, no frame, no white margin. Place the main subject in the middle band of the frame and "
    "keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
    "can be overlaid. "
    "If a person is present, keep them a fully dark silhouette seen from behind or in profile, with no "
    "facial features visible, no visible eyes and no expression. "
)

NEG = (
    "Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, "
    "no 3D render, no CGI, no photorealism, no photographic look, "
    "strictly no text, no letters, no words, no numbers, no writing, no handwriting, no calligraphy, "
    "no signage, no labels, no logos, no watermark, no captions, no subtitles, no title, "
    "no glyphs, no ideograms, no runes, no engraved symbols or emblems, "
    "no border, no letterbox bars, no white margin, no frame, no collage, no split screen, "
    "no visible faces, no eyes, no facial features"
)

# Mo ta trong tam canh (giup model giu dung chu de cua anh 16:9 goc).
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
SCENE = {
    "tk09_intact_valuables_diorama": (
        "a forensic still life of an open velvet jewelry box on a dark mahogany dressing table, "
        "untouched pearls and one expensive wristwatch resting undisturbed inside, a raking spotlight "
        "highlighting the complete absence of theft, the proof of senseless cruelty, deep shadows. "
        "Every visible surface is completely blank and unmarked with no writing at all: the velvet lid, "
        "the watch dial and the case are plain bare material with no brand, no lettering and no emblem"
    ),
    "tk09_cielo_drive_estate_night": (
        "a low-angle nocturnal view of the secluded luxury ranch-style estate at the end of a private "
        "gravel cul-de-sac on a Beverly Hills hillside, tall towering dark pine trees looming on every "
        "side, midnight fog swirling across the driveway, pale moonlight cutting through the darkness, "
        "chilling quiet dread. The house carries no address plate and no lettering of any kind"
    ),
    "tk09_cielo_drive_living_room_somber": (
        "the atmospheric interior of a mid-century Hollywood luxury living room in deep night, a warm "
        "table lamp casting dramatic long shadows across exposed wooden ceiling beams, scattered vintage "
        "records and overturned furniture, solemn dignified forensic silence, strictly no blood and no "
        "gore. Every wall surface, record sleeve and paper object is completely blank and unmarked with "
        "no writing at all"
    ),
    "tk09_retro_radio_broadcast_table": (
        "a close-up of a vintage 1960s wooden transistor radio standing on a kitchen table beside an "
        "untouched ceramic coffee mug, morning light filtering through closed Venetian blinds, stark "
        "linear shadow patterns across the tabletop, tense news broadcast atmosphere. The radio dial, "
        "knobs and speaker grille are completely plain and unmarked with no numbers, no letters and no "
        "branding of any kind"
    ),
    "tk09_withered_flower_on_asphalt": (
        "a macro shot of a crushed wilted sunflower lying solitary on wet black cracked asphalt, "
        "faint tire tread marks nearby, cold pale morning light, a powerful metaphor for the death of "
        "innocence and the end of the Summer of Love, high contrast noir linework"
    ),
    "tk09_bloody_letters_forensic_wall": (
        "a forensic investigative view of an interior wall under a harsh circular flashlight beam, "
        "abstract geometric police evidence markers and empty chalk grid outlines on the plaster, dark "
        "chiaroscuro room, tense investigative documentary tone, no graphic violence. The wall, the "
        "markers and the chalk lines are completely plain and unmarked with no writing, no letters and "
        "no numbers of any kind"
    ),
    "tk09_invisible_puppet_master_shadow": (
        "an abstract psychological noir illustration of a towering silhouetted hand emerging from deep "
        "shadow above a row of dangling marionette strings receding into darkness, subtle atmospheric "
        "haze, a metaphor for fanatical invisible mental control and puppet manipulation"
    ),
    "tk09_manson_shadow_campfire_desert": (
        "a nighttime desert scene with a crackling campfire casting flickering amber light and long "
        "dancing ink shadows, the complete dark silhouette of a charismatic speaker standing and "
        "gesturing before a circle of enraptured silhouetted listeners seated on rocks, eerie cult aura, "
        "chiaroscuro noir"
    ),
    "tk09_amber_eyes_closing_dossier": (
        "an official closing case dossier folder lying neatly closed on a dark polished oak desk, a "
        "brass magnifying glass and a gold fountain pen resting beside it, warm amber ambient light, a "
        "dignified documentary finale. The folder cover and every paper object are completely blank and "
        "unmarked with no writing at all: the cover is plain bare material with no title, no lettering, "
        "no emblem and no ornament, and no paper carries any marks, symbols or characters whatsoever"
    ),
    "tk09_spahn_ranch_dilapidated_porch": (
        "a low-angle view of a creaky weathered wooden boardwalk porch, aged leather horse saddles hung "
        "on rough timber rails, a rusted 1950s pickup truck parked in the background heat shimmer, "
        "oppressive isolation, stark ink shadow line art. The saddles, the truck and the timber carry no "
        "writing, no plates and no marks of any kind"
    ),
    "tk09_haight_ashbury_psychedelic_street": (
        "a street corner in San Francisco shrouded in cold coastal fog, peeling blank paper sheets on "
        "brick walls, Victorian storefronts in silhouette, drifting young wanderers, a melancholy "
        "counterculture noir illustration. Every wall, poster and shopfront is completely blank and "
        "unmarked with no writing, no lettering and no signage of any kind"
    ),
    "tk09_two_faced_benevolent_mask": (
        "a conceptual surreal still life of a porcelain theatrical smiling mask cracked straight down "
        "the center, one side radiating warm comforting benevolence while the other side is swallowed in "
        "sinister obsidian shadows, a psychological warning of predatory charm"
    ),
    "tk09_apocalyptic_desert_hideout": (
        "a bleak barren vista of jagged rocky canyon walls in Death Valley at twilight, deep purple and "
        "charcoal storm clouds gathering above parched cracked earth, the dark entrance of a "
        "subterranean desert cavern hideout, an apocalyptic delusion metaphor, graphic novel noir"
    ),
    "tk09_confiscated_clocks_broken_mirror": (
        "a still-life symbolic shot of shattered mirror shards lying beside a pile of abandoned "
        "wristwatches and torn blank paper sheets in a dark barn corner, a raking beam of light "
        "revealing cracked glass reflections, the destruction of time and personal reflection. The watch "
        "dials and the torn paper are completely blank and unmarked with no numbers, no lettering and no "
        "writing at all"
    ),
    "tk09_midnight_convoy_old_ford": (
        "a weathered vintage 1959 sedan driving silently along a winding empty two-lane canyon road at "
        "midnight, dim yellow headlamps cutting through the darkness, the occupants inside reduced to "
        "dark silhouettes, heavy ink linework, a sinister nocturnal journey. The bodywork, the grille and "
        "the number plates are completely plain and unmarked with no writing, no letters and no numbers"
    ),
    "tk09_unfreezing_love_bombing_circle": (
        "an intimate circle of silhouetted youths huddled together in a cozy amber-lit room, arms around "
        "each other's shoulders in an overwhelming show of manufactured affection, long soft shadows "
        "extending outward into surrounding pitch-black darkness, an emotional entrapment metaphor"
    ),
    "tk09_cielo_drive_road_sign_shadow": (
        "a vintage green enamel street signpost standing at a dark roadside intersection under the sweep "
        "of car headlights, dark towering eucalyptus and palm tree branches swaying in the night wind, a "
        "chilling sense of impending doom, graphic novel noir style. The sign face is completely blank "
        "and unmarked with no lettering, no numbers and no street names of any kind"
    ),
    "tk09_yearbook_photos_shadow": (
        "a forensic display of four vintage 1960s high school yearbook portrait frames lined up on a "
        "dark oak desk, the faces completely veiled in deep cast shadow, neat graduation caps and church "
        "choir gowns visible in silhouette, a tragic contrast. Every page, frame and cover is completely "
        "blank and unmarked with no writing, no names and no lettering of any kind"
    ),
    "tk09_runaway_teenager_bus_stop": (
        "a solitary runaway youth in complete silhouette sitting alone on a wooden bench at a deserted "
        "rural bus stop at midnight, a beat-up canvas rucksack on the ground, a single sodium-vapour "
        "streetlamp casting a harsh yellow oval, vulnerability and identity crisis, graphic novel art. "
        "The bus stop sign and the bench carry no writing and no markings of any kind"
    ),
    "tk09_kurt_lewin_three_stages_diagram": (
        "a forensic conceptual blackboard illustration of a three-stage psychological change model, "
        "stylized geometric arrows and molecular breaking bonds drawn in crisp white chalk lines on a "
        "dark slate board, a dim overhead spotlight, academic noir analysis. The board is completely "
        "blank and unmarked with no writing, no words, no letters and no numbers whatsoever"
    ),
    "tk09_burning_id_cards_ashes": (
        "a macro still life of vintage blank paper cards, plain card stock and leather wallets burning "
        "down to grey curling ashes inside an old cast-iron skillet, glowing orange embers, thin wisps "
        "of smoke rising into darkness, a deliberate stripping of identity. Every card, page and wallet "
        "is completely blank and unmarked with no writing, no numbers, no photographs and no printing of "
        "any kind"
    ),
    "tk09_vacant_eyes_doll_shadow": (
        "a haunting psychological noir illustration of human silhouettes with vacant unseeing profiles, "
        "sharp moonlight outlining mechanical marionette-like postures, emotional detachment and the "
        "terrifying loss of personal soul, deep ink chiaroscuro"
    ),
    "tk09_cielo_drive_front_gate_fog": (
        "a view from the roadside looking toward the closed entrance gate of a secluded hillside estate "
        "at midnight, heavy coastal mist swirling through pine branches, distant blurred taillights, the "
        "tense breathless silence of a lookout witness. The gate, the pillar and the driveway carry no "
        "writing, no plates and no lettering of any kind"
    ),
    "tk09_linda_kasabian_witness_dossier": (
        "an official legal dossier folder resting on a wooden legal conference table, a fountain pen "
        "with dried blue ink beside blank legal transcript pages, dramatic banker lamp illumination, a "
        "high-stakes judicial turning point. The folder cover and every page are completely blank and "
        "unmarked with no writing at all: the cover is plain bare material with no stamp, no title and "
        "no lettering, and the pages are entirely empty"
    ),
    "tk09_kasabian_escape_night_highway": (
        "a view through a rainy car windshield driving down a dark empty California highway at night, "
        "wipers smearing streaks across the wet glass, distant glowing red taillights vanishing into "
        "the darkness, a desperate escape from psychological enslavement"
    ),
    "tk09_courtroom_gavel_bench": (
        "a dignified low-angle shot of an elevated judge's bench in a 1970 Los Angeles courtroom, dark "
        "wood grain, a solid wooden gavel resting beside a brass sound block, a high arched courtroom "
        "window casting authoritative beams of daylight. The bench panel, the wall and the woodwork are "
        "completely plain and unmarked with no plaques, no lettering and no numbers of any kind"
    ),
    "tk09_prosecutor_desk_evidence_files": (
        "a forensic close-up of a courtroom prosecutor's desk, towering stacks of plain trial binders "
        "and cardboard evidence boxes, blank yellow legal pads, warm incandescent reading light. Every "
        "binder, box, pad and folder is completely blank and unmarked with no writing at all: no "
        "handwritten notes, no labels, no case numbers, no titles and no printed marks whatsoever"
    ),
    "tk09_mastermind_conspiracy_law_book": (
        "an open leather-bound penal code volume resting under a brass table lamp, a fountain pen "
        "pointing toward the columns of the open pages, a profound historic judicial landmark. The book "
    ),
    "tk09_corcoran_state_prison_watchtower": (
        "the exterior perimeter of a desolate California state prison at sunset, a tall steel guard "
        "tower with searchlights silhouetted against an amber-orange horizon, multiple rows of razor "
        "wire fencing stretching into the distance, a solitary flight of a hawk"
    ),
}
# gan nốt phần mo ta bi cat ngoai do ta viet cho 2 nen cuoi (dinh dang chuan 1 khối)
SCENE["tk09_mastermind_conspiracy_law_book"] = (
    "an open leather-bound penal code volume resting under a brass table lamp, a fountain pen "
    "pointing toward the columns of the open pages, a profound historic judicial landmark. The open "
    "pages, the book cover and the spine are completely blank and unmarked with no writing at all: no "
    "printed words, no headings, no section numbers, no title and no lettering whatsoever"
)

PROMPT_KEEP = STYLE + FRAME + NEG

# --------------------------------------------------------------------------
# NEN SINH KHONG DUNG ANH THAM CHIEU (text-to-image thuan).
# LY DO: anh nguon 16:9 goc cua Tap 09 co CHU AI san (bi dan chu) => MiniMax COPY
# chu do xuong nen 9:16 => vi pham H26 (nen phai SACH CHU 100%).
# Theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §6.1: GOS thong tin chu khoi prompt +
# MO TA BE MAT TRONG ("completely blank and unmarked with no writing at all").
# --------------------------------------------------------------------------
NO_REFERENCE = {
    "tk09_amber_eyes_closing_dossier",
    "tk09_bloody_letters_forensic_wall",
    "tk09_burning_id_cards_ashes",
    "tk09_cielo_drive_road_sign_shadow",
    "tk09_confiscated_clocks_broken_mirror",
    "tk09_haight_ashbury_psychedelic_street",
    "tk09_mastermind_conspiracy_law_book",
    "tk09_midnight_convoy_old_ford",
    "tk09_prosecutor_desk_evidence_files",
    "tk09_retro_radio_broadcast_table",
    "tk09_spahn_ranch_dilapidated_porch",
    "tk09_yearbook_photos_shadow",
}

# --------------------------------------------------------------------------
# NEN PHAI SINH LAI — DANH SACH RONG, USER QUYET DINH.
# --------------------------------------------------------------------------
# 02/12/2026: tk09_amber_eyes_closing_dossier ban v1 co dong hong treo tuong
# co so (12,1,2...11). USER la nguoi QC -> KHONG duoc tu ket luan "vi pham H26"
# va tu xoa + sinh lai. Ban v1 duoc tra ve nguyen trang cho user danh gia.
# Ban v2 (bo dong ho) luu tai:
#   .work/_cu/tk09_regen_02/tk09_amber_eyes_closing_dossier_v2_noclock.jpg
# -> user quyet dinh co sinh lai hay khong.
REGEN = set()


def prompt_for(name):
    scene = SCENE.get(name, "")
    if not scene:
        return PROMPT_KEEP
    return STYLE + "Scene content: " + scene + ". " + FRAME + NEG


def src_path(ref):
    return os.path.join(RAW, ref)


def ref_path(name):
    """Anh tham chieu DA CHUAN BI (cat vien den + vien trang) — .work/tk_img_ref_t09/."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "tk_img_ref_t09", name + ".jpg")


def missing_sources():
    return [(n, r) for n, r in PAIRS if not os.path.exists(src_path(r))]


if __name__ == "__main__":
    print("so nen can sinh:", len(PAIRS))
    print("trong do sinh thuan (no reference):", len(NO_REFERENCE))
    miss = missing_sources()
    print("thieu nguon 16:9:", miss if miss else "khong co")
    names = [n for n, _ in PAIRS]
    dup = {n for n in names if names.count(n) > 1}
    print("trung ten:", dup if dup else "khong co")
    for n, r in PAIRS:
        print("  %-44s <- %-46s %s" % (n, r, "[text-to-image]" if n in NO_REFERENCE else ""))
