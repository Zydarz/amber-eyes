# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 16 ("John List / Breeze Knoll").

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap16/KE_HOACH_CLIP_TAP16.md       (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap16_EN/KE_HOACH_CLIP_TAP16_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap16_JA/KE_HOACH_CLIP_TAP16_JA.md (JA)
  02_SAN_XUAT/TIKTOK/Tap16/SPEC_AUDIO_CLIP_TAP16.json   (+ EN/JA) -> truong "bg"
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap16/Danh_Sach_Anh_Tap16.md (147 anh 16:9, mo ta VI)
  .work/bg_jobs_tap16.json                               (83 mo ta canh goc 16:9, prompt EN)
  => 6 clip (TK1..TK6) · 51 cau thoai/ngon ngu · **44 nen duy nhat** (ma t16_*)
  => 44 ma t16_* IDENTICAL trong KE_HOACH_CLIP_TAP16.md cua VI / EN / JA
     (da doi chieu bang may: 44/44/44, khac biet 0).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t16_*.png (bo nen 16:9 goc cua Tap 16) KHONG con tren dia
  (assets/bg/ khong co t16_*; assets/bg/_raw/ cung khong co).
  => 44 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Khung doc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHOP dung loi doc (ke hoach clip) + mo ta goc trong
        Danh_Sach_Anh_Tap16.md / bg_jobs_tap16.json.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t16/tk16_<ten>.jpg -> assets/bg/tk16_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap16/QC_NEN_9x16/  (ban de nguoi dung tu QC)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk16_" + ten 16:9 bo "t16_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : Biet thu sang den suot 1 thang & tham kich Breeze Knoll ---
    ("tk16_a1_c01_breeze_knoll_victorian_facade", "t16_a1_c01_breeze_knoll_victorian_facade"),
    ("tk16_westfield_residential_avenue_spring", "t16_westfield_residential_avenue_spring"),
    ("tk16_a1_c07_snow_covered_porch_unread_mail", "t16_a1_c07_snow_covered_porch_unread_mail"),
    ("tk16_a1_c08_police_flashlight_entering_window", "t16_a1_c08_police_flashlight_entering_window"),
    ("tk16_a1_c09_freezing_corridor_silent_mansion", "t16_a1_c09_freezing_corridor_silent_mansion"),
    ("tk16_a1_c10_ballroom_sleeping_bags_tiffany_skylight", "t16_a1_c10_ballroom_sleeping_bags_tiffany_skylight"),
    ("tk16_breeze_knoll_grand_ballroom_empty", "t16_breeze_knoll_grand_ballroom_empty"),
    ("tk16_a1_c12_chevrolet_impala_abandoned_airport", "t16_a1_c12_chevrolet_impala_abandoned_airport"),
    ("tk16_amber_eyes_closing_dossier_list", "t16_amber_eyes_closing_dossier_list"),
    # --- TK2 : Chiec keo cat mat trong album anh & kich ban dao tau ---
    ("tk16_a2_c02_family_album_cutout_faces", "t16_a2_c02_family_album_cutout_faces"),
    ("tk16_a2_c01_detectives_dusting_empty_frames", "t16_a2_c01_detectives_dusting_empty_frames"),
    ("tk16_a2_c03_sharp_scissors_cut_photos_floor", "t16_a2_c03_sharp_scissors_cut_photos_floor"),
    ("tk16_carved_family_album_empty_silhouettes", "t16_carved_family_album_empty_silhouettes"),
    ("tk16_a2_c06_vintage_radio_humming_hymns", "t16_a2_c06_vintage_radio_humming_hymns"),
    ("tk16_a2_c07_thermostat_cranked_freezing_cold", "t16_a2_c07_thermostat_cranked_freezing_cold"),
    ("tk16_chevrolet_impala_airport_parking_snow", "t16_chevrolet_impala_airport_parking_snow"),
    # --- TK3 : Con ac mong tai chinh & buc thu thu toi 5 trang ---
    ("tk16_a1_c05_john_pretending_train_commute", "t16_a1_c05_john_pretending_train_commute"),
    ("tk16_a1_c04_unemployment_bank_deficit_letters", "t16_a1_c04_unemployment_bank_deficit_letters"),
    ("tk16_accountant_ledger_red_deficit_ink", "t16_accountant_ledger_red_deficit_ink"),
    ("tk16_a1_c06_patricia_theater_script_bedroom", "t16_a1_c06_patricia_theater_script_bedroom"),
    ("tk16_a1_c11_confession_letter_five_pages_pastor", "t16_a1_c11_confession_letter_five_pages_pastor"),
    ("tk16_lutheran_cross_austere_study_wall", "t16_lutheran_cross_austere_study_wall"),
    ("tk16_a3_c08_selfish_preservation_masked_piety", "t16_a3_c08_selfish_preservation_masked_piety"),
    # --- TK4 : Bay tam ly OCPD & nguyen bien dao duc ---
    ("tk16_a2_c13_cognitive_dissonance_moral_trap", "t16_a2_c13_cognitive_dissonance_moral_trap"),
    ("tk16_a2_c11_detectives_studying_ocpd_profile", "t16_a2_c11_detectives_studying_ocpd_profile"),
    ("tk16_a3_c02_ocpd_versus_ocd_distorted_mirror", "t16_a3_c02_ocpd_versus_ocd_distorted_mirror"),
    ("tk16_a3_c04_chasm_between_perfection_ruin", "t16_a3_c04_chasm_between_perfection_ruin"),
    ("tk16_a3_c07_moral_disengagement_scales_sin", "t16_a3_c07_moral_disengagement_scales_sin"),
    ("tk16_a3_c09_cognitive_compartmentalization_cabinet", "t16_a3_c09_cognitive_compartmentalization_cabinet"),
    ("tk16_a1_c02_john_list_conservative_suit_silhouette", "t16_a1_c02_john_list_conservative_suit_silhouette"),
    # --- TK5 : Buc tuong sap lao hoa 18 nam cua Frank Bender ---
    ("tk16_a4_c04_clay_bust_aging_features_glasses", "t16_a4_c04_clay_bust_aging_features_glasses"),
    ("tk16_a4_c01_yellowed_mugshot_challenge", "t16_a4_c01_yellowed_mugshot_challenge"),
    ("tk16_a4_c02_frank_bender_sculpting_studio", "t16_a4_c02_frank_bender_sculpting_studio"),
    ("tk16_frank_bender_sculpting_clay_tools", "t16_frank_bender_sculpting_clay_tools"),
    ("tk16_a4_c03_richard_walter_profiler_notes", "t16_a4_c03_richard_walter_profiler_notes"),
    ("tk16_vintage_crt_television_broadcast_amw", "t16_vintage_crt_television_broadcast_amw"),
    ("tk16_a4_c05_americas_most_wanted_broadcast_screen", "t16_a4_c05_americas_most_wanted_broadcast_screen"),
    # --- TK6 : Cuoc goi dinh menh tu hang xom & 5 an chung than ---
    ("tk16_a4_c06_wanda_flannery_watching_tv_shock", "t16_a4_c06_wanda_flannery_watching_tv_shock"),
    ("tk16_colorado_neighbor_whispering_telephone", "t16_colorado_neighbor_whispering_telephone"),
    ("tk16_a4_c09_telephone_call_hotline_tip", "t16_a4_c09_telephone_call_hotline_tip"),
    ("tk16_richmond_accounting_office_desk_arrest", "t16_richmond_accounting_office_desk_arrest"),
    ("tk16_a4_c11_fingerprint_card_matching_records", "t16_a4_c11_fingerprint_card_matching_records"),
    ("tk16_a5_c01_sentencing_five_life_terms", "t16_a5_c01_sentencing_five_life_terms"),
    ("tk16_a5_c03_trenton_prison_cemetery_tombstone", "t16_a5_c03_trenton_prison_cemetery_tombstone"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08..tk15 de dong bo phong cach toan kenh.
# Khong dung "Picture 1" vi KHONG co anh tham chieu 16:9.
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
# MO TA TRONG TAM CANH — lay tu Danh_Sach_Anh_Tap16.md (147 anh 16:9) va
# bg_jobs_tap16.json, CHINH cho khop loi doc trong KE_HOACH_CLIP_TAP16.md (H19),
# chuyen sang khung doc 9:16.
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk16_a1_c01_breeze_knoll_victorian_facade": (
        "the front facade of a nineteen-room Victorian mansion in heavy winter fog at night: tall dark "
        "stone and timber gables, a broad columned porch, every window glowing with warm yellow lamplight "
        "from inside, an untouched empty driveway coated with thin snow, nobody anywhere near the house, a "
        "home lit for a month with nobody stepping out, graphic novel noir. The house, the porch columns, "
        "the door, the windows, the driveway and every surface are completely blank and unmarked with no "
        "writing, no lettering, no numbers, no house numbers, no signs and no marks of any kind"
    ),
    "tk16_westfield_residential_avenue_spring": (
        "an affluent tree-lined suburban avenue in a quiet New Jersey town in late autumn dusk: bare oak "
        "branches arching over a stone sidewalk, unlit Victorian houses set back behind deep lawns, a long "
        "empty road disappearing into cold mist, one distant house glowing faintly among the trees, an "
        "unnatural stillness over the whole street, graphic novel noir. The road, the sidewalks, the lawns, "
        "the house walls, the street lamps and every surface are completely blank and unmarked with no "
        "writing, no lettering, no numbers, no signs, no logos and no marks of any kind"
    ),
    "tk16_a1_c07_snow_covered_porch_unread_mail": (
        "the covered front porch of a Victorian mansion in winter: deep snow falling, a thick stack of "
        "unopened newspapers and unopened envelopes piled on the snow-covered step beside a dead potted "
        "plant, a wall lantern burning above the door, mail accumulating untouched for a month, graphic "
        "novel noir. The envelope faces, the newspaper pages, the step, the door, the lantern and every "
        "surface are completely blank and unmarked with no writing, no lettering, no numbers, no addresses, "
        "no stamps, no postmarks, no logos and no marks of any kind"
    ),
    "tk16_a1_c08_police_flashlight_entering_window": (
        "the dark interior of a mansion basement seen from inside as a police flashlight beam cuts through "
        "the broken panes of a small window high in the frame: splintered glass on the stone sill, a shaft "
        "of cold white light raking across a frozen concrete floor, a corridor receding into blackness, "
        "graphic novel noir. The window, the glass, the sill, the beam, the floor and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers and no marks of any kind"
    ),
    "tk16_a1_c09_freezing_corridor_silent_mansion": (
        "a long frozen corridor inside a Victorian mansion at night: frost creeping along the panelled "
        "walls, a dead cast-iron radiator with its valve cranked wide open, breath hanging in the air, a "
        "single runner rug leading into pitch darkness, the heating system switched off for weeks, graphic "
        "novel noir. The radiator, the valve, the door frames, the panelling, the rug and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no dial markings and no "
        "marks of any kind"
    ),
    "tk16_a1_c10_ballroom_sleeping_bags_tiffany_skylight": (
        "an expansive Victorian grand ballroom beneath a jewelled Tiffany stained glass skylight: cold "
        "polished hardwood floor, tall draped windows, dust hanging in the shafts of light, and a neat row "
        "of sealed sleeping bags laid out on the floor far below the skylight, the hall completely empty "
        "with no one present, graphic novel noir. The sleeping bags, the skylight, the window frames, the "
        "floor, the curtains and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no tags, no labels and no marks of any kind"
    ),
    "tk16_breeze_knoll_grand_ballroom_empty": (
        "an empty Victorian grand ballroom inside an abandoned mansion: a vast vaulted ceiling with a "
        "jewelled Tiffany stained glass skylight, cold polished floorboards reflecting dull coloured light, "
        "a dark wooden staircase climbing into the shadows at the back of the hall, total silence, graphic "
        "novel noir. The skylight, the staircase, the railings, the floor, the walls and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers and no marks of any kind"
    ),
    "tk16_a1_c12_chevrolet_impala_abandoned_airport": (
        "a vintage dark 1960s American sedan abandoned in a deserted airport long-term parking lot at "
        "night: the car caked in snow and ice, a thin layer of fresh snow on its roof and bonnet, distant "
        "blurred runway lights glowing through freezing fog, an empty row of identical cars fading into "
        "the dark, graphic novel noir. The car, the wheels, the windows, the licence plate, the lights and "
        "every surface are completely blank and unmarked with no writing, no lettering, no numbers, no "
        "plates and no marks of any kind"
    ),
    "tk16_amber_eyes_closing_dossier_list": (
        "a solemn closing still life of a closed dark leather-bound investigative dossier on an antique "
        "mahogany desk, a brass magnifying glass and a gold fountain pen resting beside it, a small amber "
        "owl-eye brooch glowing warmly in the lamplight, a dignified farewell frame, graphic novel noir. "
        "The cover, the spine and every paper object are completely blank and unmarked with no writing at "
        "all: the cover is plain bare leather with no title, no lettering and no printed marks"
    ),
    # ---------------- TK2 ----------------
    "tk16_a2_c02_family_album_cutout_faces": (
        "an open vintage leather-bound family photo album on a dark mahogany table: several framed family "
        "portraits mounted on the page, every portrait with one face area cut out leaving a jagged black "
        "void, loose clipped scraps of photo paper scattered beside the album, graphic novel noir. The album "
        "pages, the photographs, the mounts, the clips and every surface are completely blank and unmarked "
        "with no writing, no lettering, no numbers, no captions and no marks of any kind"
    ),
    "tk16_a2_c01_detectives_dusting_empty_frames": (
        "a dark dining room being searched: a flashlight beam and a soft dusting brush sweeping over an "
        "empty wooden picture frame lying on a table, a stack of dust-covered frames piled beside it, a "
        "handheld lamp casting a hard pool of light, a complete dark silhouette of a crouching examiner "
        "seen from behind, graphic novel noir. The figure is a complete dark silhouette with no facial "
        "features visible, and the frames, the brush, the table, the lamp and every surface are completely "
        "blank and unmarked with no writing, no lettering, no numbers and no marks of any kind"
    ),
    "tk16_a2_c03_sharp_scissors_cut_photos_floor": (
        "a dusty hardwood floor littered with torn fragments of glossy photo paper, a pair of sharp steel "
        "scissors lying open on the floor beside them, torn white paper edges curling in cold light, a "
        "complete dark silhouette of a person standing just out of frame, graphic novel noir. The figure is "
        "a complete dark silhouette with no facial features visible, and the scissors, the photo fragments, "
        "the floor and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers and no marks of any kind"
    ),
    "tk16_carved_family_album_empty_silhouettes": (
        "an open vintage velvet family photo album on a dark mahogany table: several framed family "
        "portraits where the father's face has been meticulously cut out with scissors leaving jagged black "
        "voids, a pair of steel scissors resting beside the album, the deliberate obliteration of an "
        "identity, graphic novel noir. The album pages, the photographs, the mounts, the scissors and every "
        "surface are completely blank and unmarked with no writing, no lettering, no numbers, no captions "
        "and no marks of any kind"
    ),
    "tk16_a2_c06_vintage_radio_humming_hymns": (
        "a vintage wooden table radio in an empty room, its dial glowing amber in the dark, an abandoned "
        "armchair facing it, heavy curtains drawn against the night, a house already emptied, graphic novel "
        "noir. The radio, the dial, the tuning scale, the chair, the curtains and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no station names, no "
        "logos and no marks of any kind"
    ),
    "tk16_a2_c07_thermostat_cranked_freezing_cold": (
        "a close view of a cast-iron radiator wall thermostat twisted all the way down to its coldest "
        "setting, frost feathering the metal radiator behind it, a breath of cold vapour in the air, a "
        "frosted window in the background, graphic novel noir. The thermostat dial, the radiator, the "
        "pipes, the window and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no scale markings and no marks of any kind"
    ),
    "tk16_chevrolet_impala_airport_parking_snow": (
        "a vintage 1963 dark sedan parked and abandoned in a desolate snowy airport long-term parking lot "
        "at night: the windscreen caked in frozen sleet, the ignition key still in the lock, distant "
        "glowing runway lights blurred through freezing winter fog, graphic novel noir. The car, the "
        "windscreen, the tyres, the licence plate, the key and every surface are completely blank and "
        "unmarked with no writing, no lettering, no numbers, no plates, no badges and no marks of any kind"
    ),
    # ---------------- TK3 ----------------
    "tk16_a1_c05_john_pretending_train_commute": (
        "an empty commuter train platform in the cold early morning: a lone complete dark silhouette of a "
        "man in a conservative suit sitting on a wooden bench with a briefcase on his knees and a hat in "
        "his hands, long shadows across the tracks, a switched-off departure board, graphic novel noir. The "
        "figure is a complete dark silhouette seen from behind with no facial features visible, and the "
        "bench, the briefcase, the tracks, the board and every surface are completely blank and unmarked "
        "with no writing, no lettering, no numbers, no signage and no marks of any kind"
    ),
    "tk16_a1_c04_unemployment_bank_deficit_letters": (
        "a locked desk drawer in a study half pulled open: a bank dismissal envelope and a stack of debt "
        "notices lying face down on the wood, an inkwell and a sealed plain envelope beside them, a hard "
        "shaft of cold light from a window, graphic novel noir. The envelope faces, the notice sheets, the "
        "drawer, the inkwell and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no addresses, no logos and no marks of any kind"
    ),
    "tk16_accountant_ledger_red_deficit_ink": (
        "an open antique accounting ledger on a desk: neat ruled columns across the page with deep red ink "
        "streaks and long straight red deficit lines running down them, a vintage fountain pen placed in "
        "exact parallel alignment beside the book, rigid perfectionism, graphic novel noir. The ledger "
        "pages carry no legible content: the columns and the red ink strokes are completely blank and "
        "unmarked with no writing, no lettering, no characters and no readable numbers, and the pen, the "
        "desk and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers and no marks of any kind"
    ),
    "tk16_a1_c06_patricia_theater_script_bedroom": (
        "a teenager's bedroom in a suburban house: a bed with a rumpled blanket, a small portable radio, a "
        "stack of plain theatre script booklets on the desk, a window with rain on the glass, a chair "
        "pulled up to the desk, a private fear whispered to a friend, graphic novel noir. The script "
        "booklets, the radio, the desk, the bed, the window and every surface are completely blank and "
        "unmarked with no writing, no lettering, no numbers, no titles and no marks of any kind"
    ),
    "tk16_a1_c11_confession_letter_five_pages_pastor": (
        "a police evidence table in a bare room: a stack of several handwritten pages of a letter lying "
        "beside a sealed evidence bag and a folded pair of reading glasses, a hard cold light from above, "
        "a confession written to a pastor, graphic novel noir. The letter sheet, the envelope, the glasses, "
        "the bag, the table and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no text of any kind and no marks of any kind"
    ),
    "tk16_lutheran_cross_austere_study_wall": (
        "a simple unadorned wooden Lutheran cross hanging alone on a dark wood-panelled study wall, a "
        "sharp diagonal sliver of pale moonlight cutting across the wood while the rest of the room stays "
        "in pitch-black shadow, a desk barely visible below, graphic novel noir. The cross, the wall, the "
        "desk and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers and no marks of any kind"
    ),
    "tk16_a3_c08_selfish_preservation_masked_piety": (
        "a dark study corner: a complete dark silhouette of a man kneeling in prayer before a small altar "
        "table with a single candle, his head slightly turned toward a stack of plain paper notes and a "
        "folded travel ticket lying on the table beside the candle, graphic novel noir. The figure is a "
        "complete dark silhouette with no facial features visible, and the notes, the ticket, the altar, the "
        "candle and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers, no portraits and no marks of any kind"
    ),
    # ---------------- TK4 ----------------
    "tk16_a2_c13_cognitive_dissonance_moral_trap": (
        "an antique brass balance scale standing on a dark wooden desk: one pan holds a plain closed book "
        "with completely blank unmarked covers, the other pan holds a single old iron key resting on an "
        "empty open padlock, a thin cold beam of light across the desk, the moral trap, graphic novel "
        "noir. The scale, the pans, the book, the key, the padlock, the desk and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no engraved symbols and "
        "no marks of any kind"
    ),
    "tk16_a2_c11_detectives_studying_ocpd_profile": (
        "a dim police records room: two investigators, both complete dark silhouettes seen from behind, "
        "leaning over a table with a magnifying glass and a thick open case file of plain blank paper, a "
        "desk lamp pooling light, an occluded profile being studied, graphic novel noir. Both figures are "
        "complete dark silhouettes with no facial features visible, and the file, the papers, the "
        "magnifying glass, the lamp, the table and every surface are completely blank and unmarked with no "
        "writing, no lettering, no numbers and no marks of any kind"
    ),
    "tk16_a3_c02_ocpd_versus_ocd_distorted_mirror": (
        "a cracked bathroom mirror mounted on a tiled wall, the fracture running vertically down the glass "
        "splitting the reflection into two halves, one half cold and rigid, the other half panicked and "
        "smeared, a cold strip light above, graphic novel noir. The mirror reflects only blurred abstract "
        "light and shadow with no face and no figure. The mirror, the tiles, the light fixture and every "
        "surface are completely blank and unmarked with no writing, no lettering, no numbers and no marks "
        "of any kind"
    ),
    "tk16_a3_c04_chasm_between_perfection_ruin": (
        "a marble floor of an expensive home split by a deep jagged fissure running across it, one side of "
        "the crack lit and pristine, the other side fallen into dark rubble and shadow, the edge between "
        "reputation and collapse, graphic novel noir. The marble, the fissure, the rubble, the wall and "
        "every surface are completely blank and unmarked with no writing, no lettering, no numbers and no "
        "marks of any kind"
    ),
    "tk16_a3_c07_moral_disengagement_scales_sin": (
        "a set of old iron scales standing on cold stone: the beam tilted hard and out of balance, a weight "
        "of dark stones on the low pan and a single pale feather on the raised pan, a long shadow thrown "
        "across the stone floor, a crime dressed up as salvation, graphic novel noir. The scales, the "
        "weights, the feather, the stone, the floor and every surface are completely blank and unmarked "
        "with no writing, no lettering, no numbers, no engraved symbols and no marks of any kind"
    ),
    "tk16_a3_c09_cognitive_compartmentalization_cabinet": (
        "a tall dark wooden cabinet with many small locked drawers, one drawer standing slightly ajar in "
        "the middle of the column, a thin blade of light cutting through the gap onto the floor, a cold "
        "room of carefully separated compartments, graphic novel noir. The cabinet, the drawers, the keys, "
        "the handles, the floor and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no labels and no marks of any kind"
    ),
    "tk16_a1_c02_john_list_conservative_suit_silhouette": (
        "the doorway of a suburban house at dusk: a complete dark silhouette of a tall man in a "
        "conservative 1970s double-breasted suit and thick horn-rimmed glasses seen from behind on the "
        "threshold, a warm lit hallway behind him, neat hedges and a driveway in front, a respectable face "
        "nobody ever questioned, graphic novel noir. The figure is a complete dark silhouette seen from "
        "behind with no facial features visible, and the house, the door, the hedges, the suit and every "
        "surface are completely blank and unmarked with no writing, no lettering, no numbers and no marks "
        "of any kind"
    ),
    # ---------------- TK5 ----------------
    "tk16_a4_c04_clay_bust_aging_features_glasses": (
        "a forensic clay bust of an aging man on a sculptor's workbench: heavy modelled wrinkles, hollow "
        "sunken cheeks, a receding hairline worked into the clay, a pair of thick tortoiseshell glasses set "
        "on the nose, cold workbench light, an age reconstructed from a skull, graphic novel noir. The bust, "
        "the glasses, the workbench and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers and no marks of any kind"
    ),
    "tk16_a4_c01_yellowed_mugshot_challenge": (
        "a yellowed black-and-white archival photograph from the 1960s lying on a broadcast desk under a "
        "hard lamp, its edges curled and stained with age, the portrait itself faded almost to nothing in "
        "shadow, a deep archive box and a pair of reading glasses beside it, twenty years of dust on an "
        "old case, graphic novel noir. The photograph, the archive box, the glasses, the desk and every "
        "surface are completely blank and unmarked with no writing, no lettering, no numbers, no captions, "
        "no case numbers and no marks of any kind"
    ),
    "tk16_a4_c02_frank_bender_sculpting_studio": (
        "a forensic sculptor's studio: a cluttered workbench under a warm focused lamp with wet modelling "
        "clay, sculpting tools, calipers and a mallet, a plaster anatomical skull model on a shelf behind, "
        "shelves of clay jars, the workshop where a face would be remade, graphic novel noir. The jars, the "
        "tools, the calipers, the lamp, the bench, the skull model and every surface are completely blank "
        "and unmarked with no writing, no lettering, no numbers, no labels and no marks of any kind"
    ),
    "tk16_frank_bender_sculpting_clay_tools": (
        "a sculptor's cluttered studio workbench: wet sculpting clay, modelling tools, calipers, a pair of "
        "vintage 1970s horn-rimmed eyeglasses resting beside a clay armature on a wooden stand, a warm "
        "focused workbench lamp amidst dark shadows, obsessive forensic reconstruction, graphic novel noir. "
        "The clay, the tools, the calipers, the glasses, the lamp, the bench and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no labels and no marks of "
        "any kind"
    ),
    "tk16_a4_c03_richard_walter_profiler_notes": (
        "a dim office desk: a thick psychology profiler's report with plain blank pages fanned open, a "
        "pair of reading glasses laid across them, a cold cup of coffee, a desk lamp throwing a hard pool "
        "of light, predictions about how a man will age, graphic novel noir. The report pages, the "
        "glasses, the cup, the lamp, the desk and every surface are completely blank and unmarked with no "
        "writing, no lettering, no numbers, no headings and no marks of any kind"
    ),
    "tk16_vintage_crt_television_broadcast_amw": (
        "a 1989 living room at night lit only by the eerie cyan scanline glow of a wood-cabinet CRT "
        "television broadcasting a true-crime documentary, an empty armchair casting a deep silhouette, "
        "heavy curtains, a historic television night, graphic novel noir. The television, the screen, the "
        "armchair, the curtains and every surface are completely blank and unmarked with no writing, no "
        "lettering, no numbers, no graphics, no logos, no captions and no marks of any kind"
    ),
    "tk16_a4_c05_americas_most_wanted_broadcast_screen": (
        "a large CRT television screen in a dark room showing a grainy monochrome broadcast image of a pale "
        "sculpture on a plain studio backdrop, the features indistinct in the crawling static, the dark "
        "silhouettes of viewers in the foreground, graphic novel noir. The screen, the static, the backdrop, "
        "the tube and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers, no captions, no logos and no marks of any kind"
    ),
    # ---------------- TK6 ----------------
    "tk16_a4_c06_wanda_flannery_watching_tv_shock": (
        "a modest suburban living room in Colorado at night: a middle-aged woman seen only as a complete "
        "dark silhouette seated rigidly before a glowing television, her hands frozen near her mouth, a "
        "cold cup of tea on the side table, the shock of recognition, graphic novel noir. The figure is a "
        "complete dark silhouette with no facial features visible, and the television, the cup, the table, "
        "the curtains and every surface are completely blank and unmarked with no writing, no lettering, no "
        "numbers and no marks of any kind"
    ),
    "tk16_colorado_neighbor_whispering_telephone": (
        "a close view of a vintage beige rotary wall phone in a suburban kitchen at dusk: its cord twisting "
        "down the wall, a hand lifting the receiver, deep shadow play across the cabinets, the moment a "
        "citizen calls the hotline, graphic novel noir. The phone, the dial, the receiver, the cabinets and "
        "every surface are completely blank and unmarked with no writing, no lettering, no numbers, no "
        "labels and no marks of any kind"
    ),
    "tk16_a4_c09_telephone_call_hotline_tip": (
        "a dim office at night: a plain black desk telephone with its cord coiled across the desk, one "
        "hand resting on the receiver, a single hard lamp beam, an anonymous tip waiting to be traced, "
        "graphic novel noir. The telephone, the receiver, the coiled cord, the desk and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no labels and no marks of "
        "any kind"
    ),
    "tk16_richmond_accounting_office_desk_arrest": (
        "an ordinary corporate accounting office desk: a vintage adding machine with a paper tape, a plain "
        "coffee mug, an open briefcase and a pair of cold steel police handcuffs resting on the desktop, a "
        "cold window behind, the collapse of an eighteen-year false identity, graphic novel noir. The "
        "adding machine, the paper tape, the mug, the briefcase, the handcuffs, the desk and every surface "
        "are completely blank and unmarked with no writing, no lettering, no numbers, no logos and no marks "
        "of any kind"
    ),
    "tk16_a4_c11_fingerprint_card_matching_records": (
        "a forensic records desk: a plain inked fingerprint card beside a magnifying glass and a set of "
        "dark fingerprint impressions on a glass plate, a hard examination lamp, an identity finally "
        "matching, graphic novel noir. The card, the impressions, the magnifying glass, the lamp, the desk "
        "and every surface are completely blank and unmarked with no writing, no lettering, no numbers, no "
        "names and no marks of any kind"
    ),
    "tk16_a5_c01_sentencing_five_life_terms": (
        "a dark courtroom bench: a heavy wooden judge's gavel resting on its sounding block, deep shadow "
        "above, an empty witness stand, the weight of five consecutive life sentences, graphic novel noir. "
        "The gavel, the sounding block, the bench, the walls and every surface are completely blank and "
        "unmarked with no writing, no lettering, no numbers, no plaques and no marks of any kind"
    ),
    "tk16_a5_c03_trenton_prison_cemetery_tombstone": (
        "a bleak prison cemetery in cold drizzle: rows of plain low granite headstones in wet grass, bare "
        "thorn bushes, a chain-link fence and a grey cell block wall in the distance, no mourners, a cold "
        "end, graphic novel noir. The headstones, the grass, the fence, the wall and every surface are "
        "completely blank and unmarked with no writing, no lettering, no numbers, no names, no inscriptions "
        "and no marks of any kind"
    ),
}


def prompt_for(name):
    """Prompt 4 tang cua 1 nen doc 9:16 (H21)."""
    return STYLE + SCENE[name] + FRAME + NEG


def src16_for(name):
    """Ten nen 16:9 goc tuong ung."""
    for n9, n16 in PAIRS:
        if n9 == name:
            return n16
    return ""


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("so nen: %d" % len(PAIRS))
    miss = [n for n, _ in PAIRS if n not in SCENE]
    if miss:
        print("THIEU MO TA: %s" % ", ".join(miss))
    for n9, n16 in PAIRS:
        p = prompt_for(n9)
        print("%-58s <- %-58s %5d ky tu" % (n9, n16, len(p)))
