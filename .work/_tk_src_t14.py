# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 14 ("Betty Broderick / Gaslighting").

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap14/KE_HOACH_CLIP_TAP14.md       (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap14_EN/KE_HOACH_CLIP_TAP14_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap14_JA/KE_HOACH_CLIP_TAP14_JA.md (JA)
  .work/bg_jobs_tap14.json                               (mo ta canh goc 147 nen)
  => 6 clip (TK1..TK6) · 50 cau thoai · **36 nen duy nhat** (ma t14_*)
  => 36 ma t14_* IDENTICAL trong SPEC_AUDIO_CLIP_TAP14.json cua VI / EN / JA
     (da doi chieu bang may: 36/36/36, khac biet 0).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t14_*.png (bo nen 16:9 goc cua Tap 14) KHONG con tren dia
  (assets/bg/ khong co t14_*; assets/bg/_raw/ cung khong co).
  => 36 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHOP dung loi doc (ke hoach clip) + mo ta goc trong
        bg_jobs_tap14.json.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t14/tk14_<ten>.jpg -> assets/bg/tk14_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap14/QC_NEN_9x16/  (ban de nguoi dung tu QC)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk14_" + ten 16:9 bo "t14_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : 16 nam hy sinh nuoi chong & lau dai cat La Jolla ---
    ("tk14_c04_betty_teaching_kindergarten_classroom", "t14_c04_betty_teaching_kindergarten_classroom"),
    ("tk14_tupperware_avon_sales_struggle", "t14_tupperware_avon_sales_struggle"),
    ("tk14_early_struggles_sewing_machine", "t14_early_struggles_sewing_machine"),
    ("tk14_c03_young_dan_med_books_studying", "t14_c03_young_dan_med_books_studying"),
    ("tk14_cornell_harvard_diplomas", "t14_cornell_harvard_diplomas"),
    ("tk14_luxury_sedans_driveway", "t14_luxury_sedans_driveway"),
    ("tk14_bar_association_president_office", "t14_bar_association_president_office"),
    ("tk14_san_diego_bar_association_gala", "t14_san_diego_bar_association_gala"),
    ("tk14_b1_san_diego_coastal_fog_morning", "t14_b1_san_diego_coastal_fog_morning"),
    # --- TK2 : nghe thuat Gaslighting & mo neo nhan thuc bi be gay ---
    ("tk14_young_secretary_reception_desk", "t14_young_secretary_reception_desk"),
    ("tk14_gaslighting_accusations_living_room", "t14_gaslighting_accusations_living_room"),
    ("tk14_silent_dinner_table_suspicion", "t14_silent_dinner_table_suspicion"),
    ("tk14_gaslighting_whispers_corridor", "t14_gaslighting_whispers_corridor"),
    ("tk14_unanswered_rotary_phone", "t14_unanswered_rotary_phone"),
    ("tk14_coercive_control_invisible_cage", "t14_coercive_control_invisible_cage"),
    # --- TK3 : cuoc chien phap ly khong can bang & ngoi no tam ly ---
    ("tk14_temporary_rental_isolation", "t14_temporary_rental_isolation"),
    ("tk14_boiling_rage_darkened_room", "t14_boiling_rage_darkened_room"),
    ("tk14_crested_stationery_threatening_letters", "t14_crested_stationery_threatening_letters"),
    ("tk14_legal_brief_restraining_orders", "t14_legal_brief_restraining_orders"),
    ("tk14_fine_deduction_ledger", "t14_fine_deduction_ledger"),
    ("tk14_vulnerable_narcissist_mask", "t14_vulnerable_narcissist_mask"),
    ("tk14_b3_shattered_hourglass_flowing_sand", "t14_b3_shattered_hourglass_flowing_sand"),
    ("tk14_b2_cardboard_moving_boxes_empty_room", "t14_b2_cardboard_moving_boxes_empty_room"),
    # --- TK4 : rang sang 5/11/1989 & chiec chua khoa lay trom ---
    ("tk14_b4_police_station_lobby_glass_counter", "t14_b4_police_station_lobby_glass_counter"),
    ("tk14_lajolla_coastal_twilight", "t14_lajolla_coastal_twilight"),
    ("tk14_surrender_police_headquarters", "t14_surrender_police_headquarters"),
    ("tk14_b4_bank_of_tv_news_cameras_tripods", "t14_b4_bank_of_tv_news_cameras_tripods"),
    ("tk14_stolen_key_unlocked_door", "t14_stolen_key_unlocked_door"),
    # --- TK5 : loi khai cua con gai & phien toa chia re nuoc My ---
    ("tk14_b4_oak_witness_box_empty_microphone", "t14_b4_oak_witness_box_empty_microphone"),
    ("tk14_daughter_kim_witness_stand", "t14_daughter_kim_witness_stand"),
    ("tk14_b1_solitary_figure_coastal_cliff", "t14_b1_solitary_figure_coastal_cliff"),
    # --- TK6 : bay dong vai nan nhan & cai gia cua su tu thuong hai ---
    ("tk14_b4_handprint_fogged_prison_glass", "t14_b4_handprint_fogged_prison_glass"),
    ("tk14_eroding_confidence_mirror", "t14_eroding_confidence_mirror"),
    ("tk14_b5_leather_bound_journal_fountain_pen", "t14_b5_leather_bound_journal_fountain_pen"),
    ("tk14_toxic_ties_severed_chain", "t14_toxic_ties_severed_chain"),
    ("tk14_b5_stone_bench_blooming_cliff_garden", "t14_b5_stone_bench_blooming_cliff_garden"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09/tk10/tk11/tk12/tk13 de dong bo
# phong cach toan kenh. Khong dung "Picture 1" vi KHONG co anh tham chieu 16:9.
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
    "Compose the scene as a full-bleed vertical 9:16 illustration for a mobile phone video. "
    "Extend the scene upward and downward so it fills the vertical frame naturally: "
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
    "no visible faces, no eyes, no facial features, no blood, no gore, no wounds, no weapons pointed at "
    "anybody, no violence in progress"
)

# --------------------------------------------------------------------------
# MO TA TRONG TAM CANH — lay truc tiep tu bg_jobs_tap14.json (desc VI) + khop
# loi doc trong KE_HOACH_CLIP_TAP14.md (H19), chuyen sang tieng Anh cho model.
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk14_c04_betty_teaching_kindergarten_classroom": (
        "an empty kindergarten classroom at late afternoon: rows of tiny wooden chairs and low tables, "
        "a worn empty slate board on the back wall, a tin bin of wooden blocks and a stack of plain blank "
        "folded sheets on a small desk, a woman quietly counting a thin stack of coins to pay for someone "
        "else's future, graphic novel noir. The slate board, the paper sheets, the desk, the wall and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers and no "
        "marks of any kind"
    ),
    "tk14_tupperware_avon_sales_struggle": (
        "a cramped corner of a small living room packed with stacked plain plastic storage tubs and "
        "plain cardboard product cartons sealed with tape, a sales sample tray and a worn leather handbag "
        "on the floor, a woman who sold her body of work to keep a family fed, graphic novel noir. The "
        "cartons, the tubs, the tray, the bag, the wallpaper and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers, no labels, no logos and no marks of any kind"
    ),
    "tk14_early_struggles_sewing_machine": (
        "a narrow rented studio apartment at night: an old black cast-iron sewing machine on a small "
        "table beside a stack of plain blank folded paper sheets and a pencil, a single bare bulb "
        "overhead and a bare mattress in the corner, years of scraping together every cent, graphic "
        "novel noir. The machine, the table, the sheets, the pencil and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk14_c03_young_dan_med_books_studying": (
        "a cramped student study desk piled with thick anatomy books and law volumes, a closed plain "
        "notebook, a cold cup of coffee and a single desk lamp casting a narrow pool of light, a young "
        "man studying while someone else works beside him to pay for it, graphic novel noir. The book "
        "covers, the book spines, the notebook, the cup and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk14_cornell_harvard_diplomas": (
        "a dark study wall with two large framed display panels hung side by side in heavy rosewood "
        "frames, the panel faces plain and entirely empty, a thin shaft of cold light grazing the glass, "
        "the visible price of sixteen silent years, graphic novel noir. The framed panels, the frames, "
        "the glass, the wall and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no seals and no marks of any kind"
    ),
    "tk14_luxury_sedans_driveway": (
        "a wide suburban driveway in La Jolla at cold dusk with two long dark luxury sedans parked side by "
        "side in front of a large modern hillside house, wet asphalt reflecting dim streetlight, the "
        "first taste of a fortune, graphic novel noir. The car bodies, the plain front plates, the house, "
        "the driveway and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no logos and no marks of any kind"
    ),
    "tk14_bar_association_president_office": (
        "a handsome law-firm presidential office: a heavy walnut desk, a floor-to-ceiling wall of bound "
        "law volumes, a brass desk lamp and a leather chair behind the desk, a banker's lamp burning "
        "against deep shadow, power and money made visible, graphic novel noir. The desk, the chair, the "
        "lamp, the book spines and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no logos and no marks of any kind"
    ),
    "tk14_san_diego_bar_association_gala": (
        "a lavish bar association gala ballroom at night: chandeliers burning over round tables, a wall "
        "of dark suits and cocktail dresses raising glasses, the glitter of upper-class status, graphic "
        "novel noir. Every person is a complete dark silhouette with no facial features visible, and the "
        "glasses, the table settings, the walls, the carpet and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers, no logos and no marks of any kind"
    ),
    "tk14_b1_san_diego_coastal_fog_morning": (
        "a rocky San Diego coastline engulfed in dense cold morning fog, silhouetted distant cliffs and a "
        "slow dark oceanic swell rolling onto an empty sand beach, the story of La Jolla opening under "
        "oppressive grey light, graphic novel noir. The cliffs, the sand, the water and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    # ---------------- TK2 ----------------
    "tk14_young_secretary_reception_desk": (
        "a polished reception desk in a 1980s law office: a vase of fresh lilies, a beige electric "
        "typewriter with blank paper in its roller, a brass desk bell and a low waiting chair, where a "
        "very young private secretary began working, graphic novel noir. The paper, the typewriter, the "
        "bell, the vase, the wall and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no logos and no marks of any kind"
    ),
    "tk14_gaslighting_accusations_living_room": (
        "a dark expensive living room at night where a complete dark silhouette of a man stands "
        "aggressively close to a seated complete dark silhouette of a woman, a cold fireplace and a tall "
        "window behind them, confrontation disguised as concern, graphic novel noir. Both figures are "
        "complete dark silhouettes with no facial features visible, and the fireplace, the furniture, the "
        "windows and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk14_silent_dinner_table_suspicion": (
        "a long formal family dining table set for dinner with tall white candles burning down the "
        "centre, an ornate candelabra, empty chairs pulled out on one side and one place abandoned, the "
        "first cold doubt settling into a house, graphic novel noir. The tablecloth, the candles, the "
        "candelabra, the silverware and every surface are completely blank and unmarked with no writing, "
        "no letters, no numbers and no marks of any kind"
    ),
    "tk14_gaslighting_whispers_corridor": (
        "a long empty corridor of a wealthy house at night, two faint whispering silhouettes barely "
        "separated in the darkness at the far end, cold wall sconces and a tall vase of dried flowers, "
        "information isolation and the hostile glance of a closed society, graphic novel noir. The figures "
        "are complete dark silhouettes with no facial features visible, and the sconces, the vase, the "
        "floor and every surface are completely blank and unmarked with no writing, no letters, no numbers "
        "and no marks of any kind"
    ),
    "tk14_unanswered_rotary_phone": (
        "a vintage black rotary desk telephone on a dark wooden hall table, its bell ringing into an "
        "empty corridor at midnight with no one to lift the receiver, a single bare bulb throwing hard "
        "shadows along the wall, graphic novel noir. The telephone body, the dial, the receiver cord, the "
        "table and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk14_coercive_control_invisible_cage": (
        "a symbolic noir composition of a warm cozy suburban house at night completely encircled by an "
        "invisible cage of sharp barbed wire strung between bare dark poles, the cold geometry of "
        "coercive control enclosing a comfortable home, graphic novel noir. The house, the wire, the "
        "poles, the fence and every surface are completely blank and unmarked with no writing, no letters, "
        "no numbers and no marks of any kind"
    ),
    # ---------------- TK3 ----------------
    "tk14_temporary_rental_isolation": (
        "a modest lonely rental house on the edge of La Jolla seen at dusk: a plain stucco front, a "
        "narrow porch, a single lit window in an otherwise dark street and a chain-link fence around a "
        "bare yard, isolation and suppressed anger, graphic novel noir. The walls, the fence, the porch, "
        "the window frame and every surface are completely blank and unmarked with no writing, no letters, "
        "no numbers, no logos and no marks of any kind"
    ),
    "tk14_boiling_rage_darkened_room": (
        "a woman sitting alone in a dark living room at night, the cold blue flicker of a television "
        "washing over her face while the rest of the room falls to black, a fate decision crystallising, "
        "graphic novel noir. The figure is a complete dark silhouette with no facial features visible, "
        "and the television, the sofa, the walls and every surface are completely blank and unmarked with "
        "no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk14_crested_stationery_threatening_letters": (
        "a stack of heavy cream official envelopes and plain folded stationery sheets on a dark coffee "
        "table, one sheet carrying a simple gold foil band with an entirely empty face, beside a cold "
        "cup of coffee and a closed plain folder, legal paperwork weaponised into financial "
        "strangulation, graphic novel noir. The envelopes, the sheets, the foil bands, the folder, the "
        "coffee and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no crests, no seals and no marks of any kind"
    ),
    "tk14_legal_brief_restraining_orders": (
        "a thick stack of plain bound legal folders and folded blank papers piled on a dark coffee table "
        "beside a pair of reading glasses and a cold cup, an asymmetric legal war fought with paper and "
        "money, graphic novel noir. The folder covers, the paper stacks, the spines, the glasses and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers, no "
        "court crests and no marks of any kind"
    ),
    "tk14_fine_deduction_ledger": (
        "an open account book on a worn kitchen table with empty ruled columns, a stack of plain blank "
        "paper slips, a fountain pen and a coffee tin, money quietly deducted for every act of defiance, "
        "graphic novel noir. The book pages, the slips, the pen, the tin and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no figures and no marks of any kind"
    ),
    "tk14_vulnerable_narcissist_mask": (
        "a flawless white cracked plaster mask fallen face up on a black stone slab, the crack running "
        "clean through one eye and small fragments scattered around it, revealing the chaos of primitive "
        "rage beneath a perfect surface, graphic novel noir. The mask, the fragments, the stone slab and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers and no "
        "marks of any kind"
    ),
    "tk14_b3_shattered_hourglass_flowing_sand": (
        "a brass hourglass with its glass shattered on a cold marble table, dark sand spilled in a wide "
        "spreading pool across the stone with the clock's frame lying broken beside it, youth and time "
        "irrecoverably lost, graphic novel noir. The hourglass, the frame, the spilled sand, the marble "
        "and every surface are completely blank and unmarked with no writing, no letters, no numbers, no "
        "engravings and no marks of any kind"
    ),
    "tk14_b2_cardboard_moving_boxes_empty_room": (
        "a bare empty living room after a move: plain cardboard moving boxes stacked and half-open on a "
        "bare floor, a rolled rug and a lone framed picture turned face to the wall against the skirting "
        "board, the collapse of a family, graphic novel noir. The boxes, the rug, the picture frame, the "
        "walls and every surface are completely blank and unmarked with no writing, no letters, no numbers, "
        "no labels and no marks of any kind"
    ),
    # ---------------- TK4 ----------------
    "tk14_b4_police_station_lobby_glass_counter": (
        "a quiet police station lobby on a bright Sunday morning: a long glass service counter with a "
        "brass frame, an empty officer's chair behind it, a row of plastic waiting seats and a single "
        "figure standing at the counter, the moment of surrender, graphic novel noir. The figure is a "
        "complete dark silhouette with no facial features visible, and the counter, the glass panels, "
        "the wall panels, the chairs and every surface are completely blank and unmarked with no writing, "
        "no letters, no numbers, no logos and no marks of any kind"
    ),
    "tk14_lajolla_coastal_twilight": (
        "the La Jolla coastline at twilight with a sprawling hillside mansion above the bluff, long waves "
        "breaking in the blue dusk and the first cold mist rising off the water, the closing of a "
        "envied marriage, graphic novel noir. The house, the cliffs, the water and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no house numbers and no "
        "marks of any kind"
    ),
    "tk14_surrender_police_headquarters": (
        "a concrete civic police headquarters building at cold early morning under a pale sky, broad "
        "steps, a heavy plain facade of dark glass and an empty driveway in front, the place where "
        "somebody walks in to confess, graphic novel noir. The facade, the steps, the doors, the glass "
        "panels and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no logos and no marks of any kind"
    ),
    "tk14_b4_bank_of_tv_news_cameras_tripods": (
        "a bank of television news cameras on tripods crowded together on the courthouse steps, lens "
        "barrels aimed at the doors, coiled cables and a scorched flash bank on the cold stone, media "
        "fever seizing a case, graphic novel noir. The camera bodies, the lenses, the tripods, the steps "
        "and every surface are completely blank and unmarked with no writing, no letters, no numbers, no "
        "logos and no marks of any kind"
    ),
    "tk14_stolen_key_unlocked_door": (
        "a close night view of a hand inserting a ring of plain metal keys into the lock of a dark "
        "wooden door of a hillside house, long shadows raking across the panel, a stolen key opening a "
        "door in silence, graphic novel noir. The keys, the key ring, the lock, the door panel and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers, no house "
        "numbers and no marks of any kind"
    ),
    # ---------------- TK5 ----------------
    "tk14_b4_oak_witness_box_empty_microphone": (
        "an oak witness box in a courtroom with a single bare metal microphone mounted on its rail and an "
        "empty chair, cold courtroom light falling across the polished wood, the place where a daughter "
        "must look at her mother, graphic novel noir. The microphone, the chair, the rail, the paneling "
        "and every surface are completely blank and unmarked with no writing, no letters, no numbers and "
        "no marks of any kind"
    ),
    "tk14_daughter_kim_witness_stand": (
        "a heavy oak witness stand in a courtroom with a complete dark silhouette of a young woman "
        "standing at its rail facing a dark bench, a single overhead lamp and rows of empty benches "
        "beyond, a child testifying against her own parents, graphic novel noir. The figure is a complete "
        "dark silhouette with no facial features visible, and the woodwork, the rail, the bench and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers and no marks of "
        "any kind"
    ),
    "tk14_b1_solitary_figure_coastal_cliff": (
        "a complete dark silhouette of a lone woman standing on a windswept coastal cliff above the "
        "Pacific, hair and coat driven by the wind, black surf exploding far below, the most extreme "
        "feeling of being lost, graphic novel noir. The figure is a complete dark silhouette with no "
        "facial features visible, and the cliff, the rocks, the grass and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    # ---------------- TK6 ----------------
    "tk14_b4_handprint_fogged_prison_glass": (
        "a single smeared handprint pressed into condensation on the fogged glass of a prison visiting "
        "booth, a steel speaking handset hanging on its cord beside it and a scratched metal divider "
        "beyond, a family torn apart across glass, graphic novel noir. The glass, the handset, the cord, "
        "the divider and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk14_eroding_confidence_mirror": (
        "a woman sitting dazed in the dark before a dressing-table mirror, her complete dark silhouette "
        "barely reflected in the dusty glass beside a scattered row of small plain bottles, doubt "
        "eating at memory and self-knowledge, graphic novel noir. The figure and its reflection are "
        "complete dark silhouettes with no facial features visible, and the mirror, the bottles, the "
        "table and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk14_b5_leather_bound_journal_fountain_pen": (
        "a worn brown leather-bound notebook lying closed on a warm oak desk beside a fountain pen, a "
        "small brass lamp and a cup of tea, ready to write the next chapter of a life, graphic novel "
        "noir. The book cover, the spine, the pages, the pen and every surface are completely blank "
        "and unmarked with no writing, no letters, no numbers, no titles and no marks of any kind"
    ),
    "tk14_toxic_ties_severed_chain": (
        "a heavy iron chain severed clean into two halves lying on cold stone floor, the broken links "
        "scattered and slightly rusted, the courage to finally let go of a poisonous bond, graphic novel "
        "noir. The chain, the links, the floor and every surface are completely blank and unmarked with no "
        "writing, no letters, no numbers and no marks of any kind"
    ),
    "tk14_b5_stone_bench_blooming_cliff_garden": (
        "a stone bench on a wildflower garden at the edge of a La Jolla cliff at soft overcast dusk, "
        "tall grasses and pale blooms bending in the sea wind with the grey ocean far below, a quiet "
        "space to reflect and heal, graphic novel noir. The bench, the flowers, the grasses, the cliff "
        "and every surface are completely blank and unmarked with no writing, no letters, no numbers and "
        "no marks of any kind"
    ),
}

PROMPT_KEEP = STYLE + FRAME + NEG


def prompt_for(name):
    scene = SCENE.get(name, "")
    if not scene:
        return PROMPT_KEEP
    return STYLE + "Scene content: " + scene + ". " + FRAME + NEG


def src_path(ref):
    return os.path.join(ROOT, "assets", "bg", ref + ".png")


def missing_sources():
    """Anh nen 16:9 goc Tap 14 — khong con tren dia => sinh thuan."""
    return [(n, r) for n, r in PAIRS if not os.path.exists(src_path(r))]


if __name__ == "__main__":
    print("so nen can sinh:", len(PAIRS))
    names = [n for n, _ in PAIRS]
    dup = {n for n in names if names.count(n) > 1}
    print("trung ten:", dup if dup else "khong co")
    miss_scene = [n for n in names if not SCENE.get(n)]
    print("thieu mo ta canh:", miss_scene if miss_scene else "khong co")
    print("anh tham chieu 16:9 con tren dia:", len(PAIRS) - len(missing_sources()), "/", len(PAIRS),
          "(da bi xoa -> sinh thuan)")
    for n, r in PAIRS:
        print("  %-52s <- %s" % (n, r))
