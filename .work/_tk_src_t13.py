# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 13 ("Jennifer Pan / Vo boc 'Con nha nguoi ta'").

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap13/KE_HOACH_CLIP_TAP13.md      (VI - ban chinh, 01/12/2026)
  02_SAN_XUAT/TIKTOK/Tap13_EN/KE_HOACH_CLIP_TAP13_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap13_JA/KE_HOACH_CLIP_TAP13_JA.md (JA)
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap13/Danh_Sach_Anh_Tap13.md (117 nen 16:9 goc)
  => 6 clip (TK1..TK6) · 50 cau thoai · **44 nen duy nhat** (ma t13_*)
  => 44 ma t13_* IDENTICAL trong SPEC_AUDIO_CLIP_TAP13.json cua VI / EN / JA
     (da doi chieu bang may: 44/44/44, khac biet 0).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t13_*.png (bo nen 16:9 goc cua Tap 13) KHONG con tren dia
  (assets/bg/ khong co file t13_*; assets/bg/_raw/ cung khong co).
  => 44 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHop dung loi doc (ke hoach clip) + mo ta goc trong
        Danh_Sach_Anh_Tap13.md.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t13/tk13_<ten>.jpg -> assets/bg/tk13_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16/  (ban de nguoi dung tu QC)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk13_" + ten 16:9 bo "t13_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : vo boc "Con nha nguoi ta" & ky luat cha me ho ---
    ("tk13_perfect_daughter_facade", "t13_perfect_daughter_facade"),
    ("tk13_markham_suburb_residential_dusk", "t13_markham_suburb_residential_dusk"),
    ("tk13_golden_child_portrait_silhouette", "t13_golden_child_portrait_silhouette"),
    ("tk13_tiger_parent_looming_shadow", "t13_tiger_parent_looming_shadow"),
    ("tk13_rushing_home_school_curfew", "t13_rushing_home_school_curfew"),
    ("tk13_tiger_parenting_immigrant_anxiety", "t13_tiger_parenting_immigrant_anxiety"),
    ("tk13_locked_bedroom_desk_clock", "t13_locked_bedroom_desk_clock"),
    # --- TK2 : toa thap doi lua 10 nam & loi song hai mat ---
    ("tk13_forgery_scissors_glue_photocopy", "t13_forgery_scissors_glue_photocopy"),
    ("tk13_failing_calculus_exam_dread", "t13_failing_calculus_exam_dread"),
    ("tk13_house_of_cards_first_lie", "t13_house_of_cards_first_lie"),
    ("tk13_fake_university_acceptance_letter", "t13_fake_university_acceptance_letter"),
    ("tk13_public_library_reading_hours", "t13_public_library_reading_hours"),
    ("tk13_empty_hospital_roster_shock", "t13_empty_hospital_roster_shock"),
    ("tk13_twenty_years_pride_shattered", "t13_twenty_years_pride_shattered"),
    # --- TK3 : cuoc goi 911 ky la & hien truong day so ho ---
    ("tk13_tied_hands_phone_contradiction", "t13_tied_hands_phone_contradiction"),
    ("tk13_unlocked_front_door_night", "t13_unlocked_front_door_night"),
    ("tk13_three_intruders_stealth_entry", "t13_three_intruders_stealth_entry"),
    ("tk13_panicked_911_call_transcript", "t13_panicked_911_call_transcript"),
    ("tk13_unforced_entry_crime_scene_log", "t13_unforced_entry_crime_scene_log"),
    ("tk13_unlocked_front_door_anomaly", "t13_unlocked_front_door_anomaly"),
    ("tk13_theatrical_performance_unmasked", "t13_theatrical_performance_unmasked"),
    ("tk13_sole_survivor_paradox", "t13_sole_survivor_paradox"),
    # --- TK4 : loi khai cua nguoi cha & man dau tri phong tham van ---
    ("tk13_father_broken_voice_testimony", "t13_father_broken_voice_testimony"),
    ("tk13_hospital_icu_miraculous_awakening", "t13_hospital_icu_miraculous_awakening"),
    ("tk13_father_memory_unmasked_daughter", "t13_father_memory_unmasked_daughter"),
    ("tk13_unbound_hands_broken_heart", "t13_unbound_hands_broken_heart"),
    ("tk13_third_interrogation_november_22", "t13_third_interrogation_november_22"),
    ("tk13_forensic_cellphone_text_evidence", "t13_forensic_cellphone_text_evidence"),
    ("tk13_crumbling_mask_confession", "t13_crumbling_mask_confession"),
    ("tk13_handcuffs_iron_bars_closed", "t13_handcuffs_iron_bars_closed"),
    # --- TK5 : chia ngan nhan thuc & toi thieu hoa toi loi ---
    ("tk13_forgery_factory_blurring_reality", "t13_forgery_factory_blurring_reality"),
    ("tk13_mythomania_pathological_lying_trap", "t13_mythomania_pathological_lying_trap"),
    ("tk13_sunk_cost_psychological_quicksand", "t13_sunk_cost_psychological_quicksand"),
    ("tk13_deception_body_language_analysis", "t13_deception_body_language_analysis"),
    ("tk13_final_fabrication_suicide_excuse", "t13_final_fabrication_suicide_excuse"),
    ("tk13_unraveling_hitman_suicide_story", "t13_unraveling_hitman_suicide_story"),
    # --- TK6 : ban an chung than & loi canh tinh ve tinh yeu co dieu kien ---
    ("tk13_first_degree_murder_life_verdict", "t13_first_degree_murder_life_verdict"),
    ("tk13_supreme_court_ontario_verdict", "t13_supreme_court_ontario_verdict"),
    ("tk13_court_appeals_conscience_sentence", "t13_court_appeals_conscience_sentence"),
    ("tk13_irreparable_family_fracture", "t13_irreparable_family_fracture"),
    ("tk13_conditional_expectations_chasm", "t13_conditional_expectations_chasm"),
    ("tk13_unheard_plea_emotional_wall", "t13_unheard_plea_emotional_wall"),
    ("tk13_safe_haven_sanctuary_lost", "t13_safe_haven_sanctuary_lost"),
    # --- the ket (CTA) dung chung cho ca 6 clip ---
    ("tk13_amber_eyes_closing_dossier_jennifer", "t13_amber_eyes_closing_dossier_jennifer"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09/tk10/tk11/tk12 de dong bo phong cach toan kenh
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
# MO TA TRONG TAM CANH — lay truc tiep tu Danh_Sach_Anh_Tap13.md (VI) + khop loi doc
# trong KE_HOACH_CLIP_TAP13.md (H19), chuyen sang tieng Anh cho model.
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk13_perfect_daughter_facade": (
        "a flawless model-student facade: a neat row of framed blank academic certificates hanging on "
        "a dark study wall, a shelf of gleaming figure-skating medals catching a cold highlight, and the "
        "lid of a black grand piano standing slightly open behind them, a life of trophies hiding an "
        "invisible cage, graphic novel noir. The certificate frames, the medal ribbons, the piano lid and "
        "the wall are completely blank and unmarked with no writing, no letters, no numbers and no marks "
        "of any kind"
    ),
    "tk13_markham_suburb_residential_dusk": (
        "a quiet affluent suburban neighborhood in Markham, Ontario at winter dusk: two-story brick "
        "family houses with warm lit windows, a parked sedan at the curb, bare trees and cold fog over "
        "the empty street, the flawless respectable facade of a model immigrant family, graphic novel "
        "noir. The house facades, the car, the street signs and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_golden_child_portrait_silhouette": (
        "a forensic still life of an ornate gilded photo frame resting on a dark wooden fireplace "
        "mantel, holding a portrait of a young girl rendered only as a complete dark silhouette with no "
        "facial features visible, childhood excellence on display, graphic novel noir. The frame, the "
        "portrait backing, the mantel and the wall are completely blank and unmarked with no writing, no "
        "letters and no marks of any kind"
    ),
    "tk13_tiger_parent_looming_shadow": (
        "a dramatic interior where the huge shadow of a stern standing patriarch is cast across a "
        "polished hardwood floor and a pale wall, iron discipline looming over a child's room, a tiger "
        "parent reduced to a towering silhouette, graphic novel noir. The shadow, the floor, the wall and "
        "every surface are completely blank and unmarked with no writing, no letters and no marks of any "
        "kind"
    ),
    "tk13_rushing_home_school_curfew": (
        "a complete dark silhouette of a schoolgirl with a heavy backpack hurrying alone down a suburban "
        "sidewalk at cold blue dusk, glancing back over her shoulder toward a waiting car with its "
        "headlights on, the curfew of a strict household, graphic novel noir. The figure is a complete "
        "dark silhouette with no facial features visible, and the sidewalk, the car, the schoolbag and "
        "every surface are completely blank and unmarked with no writing, no letters and no marks of any "
        "kind"
    ),
    "tk13_tiger_parenting_immigrant_anxiety": (
        "a still life on a worn wooden kitchen table: a battered factory worker punch card with a blank "
        "punched surface, a dented thermos, and a stack of thin overtime log slips, the immigrant parent's "
        "anxiety and exhausted pride, graphic novel noir. The punch card, the log slips, the thermos and "
        "the table are completely blank and unmarked with no writing, no letters, no numbers and no marks "
        "of any kind"
    ),
    "tk13_locked_bedroom_desk_clock": (
        "a nocturnal teenage study desk lit only by a harsh brass desk lamp, a wind-up alarm clock "
        "frozen near midnight, a closed thick textbook and a shut wooden door at the back of the room, "
        "repression turning into the fear of judgment, graphic novel noir. The clock face, the book "
        "cover, the lamp, the door and every surface are completely blank and unmarked with no writing, "
        "no letters, no numbers and no marks of any kind"
    ),
    # ---------------- TK2 ----------------
    "tk13_forgery_scissors_glue_photocopy": (
        "a tense nighttime forensic still life on a desk under a single cold lamp: craft scissors with a "
        "glue stick, a razor blade, a stack of perfectly blank paper sheets and the warm glow of a "
        "photocopier lid in the background, a forged transcript taking shape, graphic novel noir. The "
        "paper sheets, the blades, the glue stick, the copier panel and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_failing_calculus_exam_dread": (
        "a grim macro still life of a crumpled high school mathematics examination paper lying on a dark "
        "desk, marked with a single large red failing score and torn corners, the dread of a failed "
        "final year, graphic novel noir. The paper, the marks, the desk and every surface are completely "
        "blank and unmarked with no writing, no letters, no formulas, no numbers and no marks of any kind"
    ),
    "tk13_house_of_cards_first_lie": (
        "a surreal symbolic noir visual of a precarious multi-tiered house of playing cards built on a "
        "bare wooden table in a dark room, the top card already tilting and falling, the first lie that "
        "will hold up a decade of deception, graphic novel noir. The cards, the table and every surface "
        "are completely blank and unmarked with no writing, no letters, no numbers, no suits and no marks "
        "of any kind"
    ),
    "tk13_fake_university_acceptance_letter": (
        "a forensic macro still life of a premium cream-coloured university acceptance letter on a dark "
        "desk, an embossed circular seal, a fountain pen resting beside it and a folded blank diploma "
        "envelope, a fabricated university admission, graphic novel noir. The letter, the envelope, the "
        "seal, the pen and every surface are completely blank and unmarked with no writing, no letters, "
        "no numbers and no marks of any kind"
    ),
    "tk13_public_library_reading_hours": (
        "a quiet cavernous interior of a downtown public library at midday, long oak tables under green "
        "shaded lamps and a wall of closed bound volumes, one complete dark silhouette of a young woman "
        "reading alone at the far end, hours spent reading novels instead of lectures, graphic novel "
        "noir. The figure is a complete dark silhouette with no facial features visible, and the book "
        "spines, the tables, the lamps and every surface are completely blank and unmarked with no "
        "writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_empty_hospital_roster_shock": (
        "a cold institutional shot of a sterile hospital reception atrium at night, an empty information "
        "desk with a blank wall-mounted staff directory board and a dead phone on the counter, a name "
        "that never existed on any roster, graphic novel noir. The directory board, the counter, the "
        "phone, the wall panels and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no logos and no marks of any kind"
    ),
    "tk13_twenty_years_pride_shattered": (
        "a dramatic close-up of a shattered glass photo frame lying face up on a polished hardwood "
        "floor, a dark blurred silhouette inside the broken glass and the proud family portrait "
        "destroyed, graphic novel noir. The frame, the glass, the portrait backing, the floor and every "
        "surface are completely blank and unmarked with no writing, no letters and no marks of any kind"
    ),
    # ---------------- TK3 ----------------
    "tk13_tied_hands_phone_contradiction": (
        "a forensic close-up illustrating a physical contradiction: a mobile phone lying within easy "
        "reach on a wooden stair banister next to a loose slack loop of white nylon cord, the cord never "
        "actually tight, the phone still perfectly reachable, graphic novel noir. The phone body, the "
        "screen, the cord, the banister and every surface are completely blank and unmarked with no "
        "writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_unlocked_front_door_night": (
        "a macro night shot of a heavy brass deadbolt on a dark residential front door slipping silently "
        "out of its strike plate, a warm porch lamp glowing far above, a door opened from the inside, "
        "graphic novel noir. The deadbolt, the door, the hardware, the lamp and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no house numbers and no "
        "marks of any kind"
    ),
    "tk13_three_intruders_stealth_entry": (
        "an ominous noir wide shot of three hooded intruder silhouettes stepping silently through a dark "
        "house entryway, bodies low and faces completely hidden in shadow, their passage undetected, "
        "graphic novel noir. The three figures are complete dark silhouettes with no facial features "
        "visible, and the door, the hallway, the coats and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_panicked_911_call_transcript": (
        "an emergency dispatch console at night lit only by the cold glow of several monitors and a bank "
        "of blank glowing indicator panels, a headset resting on the desk beside a keyboard, a panicked "
        "call being taken, graphic novel noir. The monitors, the panels, the headset, the keyboard and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers, no "
        "logos and no marks of any kind"
    ),
    "tk13_unforced_entry_crime_scene_log": (
        "a forensic case binder lying open on a steel desk under a cold lamp, blank pages holding only a "
        "simple pencil floor-plan sketch of a house, a magnifying glass and a plain evidence tag beside "
        "it, an entry that was never forced, graphic novel noir. The pages, the sketch, the tag, the "
        "binder cover and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk13_unlocked_front_door_anomaly": (
        "a pristine suburban front door lock mechanism in extreme macro, a polished brass cylinder and "
        "strike plate with absolutely zero scratches, dents or signs of tampering under a forensic lamp, "
        "the untouched lock that contradicts a break-in, graphic novel noir. The lock, the cylinder, the "
        "plate, the door and every surface are completely blank and unmarked with no writing, no letters, "
        "no numbers and no marks of any kind"
    ),
    "tk13_theatrical_performance_unmasked": (
        "a symbolic noir composition of a cracked white theatrical tragedy mask resting face up on a dark "
        "table beside a small reel-to-reel recorder with blank spools, a voice that sounded performed "
        "rather than felt, graphic novel noir. The mask, the recorder, the spools, the table and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers and no marks "
        "of any kind"
    ),
    "tk13_sole_survivor_paradox": (
        "a split forensic diagram on a dark steel table contrasting a row of plain folded yellow "
        "evidence marker tents with blank faces on one side and a single untouched elegant running shoe "
        "on the other, the only survivor of a staged attack, graphic novel noir. The marker tents, the "
        "shoe, the table and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no logos and no marks of any kind"
    ),
    # ---------------- TK4 ----------------
    "tk13_father_broken_voice_testimony": (
        "a dimly lit hospital room corner at night with a vintage medical oxygen cylinder, a monitor "
        "stand and an empty chair beside a made bed, the corner where a broken voice begins a "
        "testimony, graphic novel noir. The monitor, the cylinder, the bed, the chair and every surface "
        "are completely blank and unmarked with no writing, no letters, no numbers and no marks of any "
        "kind"
    ),
    "tk13_hospital_icu_miraculous_awakening": (
        "a hospital intensive care unit in subdued blue lighting, glowing bedside monitors with blank "
        "screens, ventilator tubing and the complete dark silhouette of an elderly man lying awake in a "
        "bed, a miraculous return to consciousness, graphic novel noir. The figure is a complete dark "
        "silhouette with no facial features visible, and the monitors, the screens, the equipment and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers and no "
        "marks of any kind"
    ),
    "tk13_father_memory_unmasked_daughter": (
        "an eerie sepia and dark-ink memory flash: the complete dark silhouette of a young woman "
        "standing calmly on a wooden stair landing in a dim hallway, both hands hanging loose and "
        "entirely free at her sides, a memory that destroys the whole staged story, graphic novel noir. "
        "The figure is a complete dark silhouette with no facial features visible, and the stairs, the "
        "railing, the walls and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers and no marks of any kind"
    ),
    "tk13_unbound_hands_broken_heart": (
        "a haunting vision of unrestrained bare hands gesturing freely and calmly through a dark "
        "household hallway, fingers relaxed and open, no rope or binding anywhere in sight, a frightened "
        "man's memory of his daughter's hands, graphic novel noir. The hands and the hallway and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers and no marks "
        "of any kind"
    ),
    "tk13_third_interrogation_november_22": (
        "a wide cinematic shot of a third interrogation room: a bare utilitarian grey table, two "
        "complete dark silhouettes facing each other, a single harsh overhead lamp and a one-way mirror "
        "on the wall, a decisive confrontation under interrogation, graphic novel noir. Both figures "
        "are complete dark silhouettes with no facial features visible, and the table, the mirror, the "
        "walls and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    "tk13_forensic_cellphone_text_evidence": (
        "a forensic close-up of a thick telecommunication audit report slapped onto a dark tablet on a "
        "steel desk, a stack of printed sheets and a phone in a sealed evidence bag beside it, thousands "
        "of messages laid bare, graphic novel noir. The report cover, the sheets, the tablet screen, the "
        "bag and every surface are completely blank and unmarked with no writing, no letters, no numbers "
        "and no marks of any kind"
    ),
    "tk13_crumbling_mask_confession": (
        "a high-contrast chiaroscuro scene of total emotional collapse: the complete dark silhouette of "
        "a woman slumped forward with her head in her hands at the end of an interrogation table, a "
        "white porcelain innocence mask cracking and falling apart beside her on the table, a mask "
        "shattering into a confession, graphic novel noir. The figure is a complete dark silhouette with "
        "no facial features visible, and the mask, the table and every surface are completely blank and "
        "unmarked with no writing, no letters and no marks of any kind"
    ),
    "tk13_handcuffs_iron_bars_closed": (
        "a definitive justice shot: heavy steel handcuffs clicked shut on a cold metal table, a heavy "
        "cell door of vertical iron bars receding into pitch black behind them, a decade of lies ending "
        "in an arrest, graphic novel noir. The cuffs, the bars, the table and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no logos and no marks of "
        "any kind"
    ),
    # ---------------- TK5 ----------------
    "tk13_forgery_factory_blurring_reality": (
        "an atmospheric workspace at night strewn with official stamp impressions, blank stacks of "
        "photocopied transcripts, an open duplicating machine and a desk lamp, a factory that manufactures "
        "a second reality, graphic novel noir. The papers, the stamps, the machine, the desk and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers, no seals "
        "with lettering and no marks of any kind"
    ),
    "tk13_mythomania_pathological_lying_trap": (
        "a psychological noir hall of mirrors where a complete dark silhouette of a woman stands among "
        "cracked, fractured, slightly shifted reflections of herself, a mind that maintains a flawless "
        "image by endless fabrication, graphic novel noir. The figure and every reflection are complete "
        "dark silhouettes with no facial features visible, and the mirror frames, the floor and every "
        "surface are completely blank and unmarked with no writing, no letters and no marks of any kind"
    ),
    "tk13_sunk_cost_psychological_quicksand": (
        "an hourglass with dark sand almost entirely run out resting on a dark reflective table, sand "
        "spilled into a fine pile around its base, a trap with no way back, graphic novel noir. The "
        "hourglass, the glass, the sand, the table and every surface are completely blank and unmarked "
        "with no writing, no letters, no numbers, no engravings and no marks of any kind"
    ),
    "tk13_deception_body_language_analysis": (
        "a split forensic analysis setup: a dark monitor showing only soft blank grey waveform shapes, "
        "a side-by-side playback screen of two indistinct seated silhouettes, a slim clipboard with blank "
        "sheets and a pen on a steel desk, the body language of someone still arguing even while "
        "arrested, graphic novel noir. The screens, the sheets, the clipboard and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no timestamps and no "
        "marks of any kind"
    ),
    "tk13_final_fabrication_suicide_excuse": (
        "a conceptual noir visual of a plain sheet of paper curling at the edges and turning into black "
        "ash, drifting above a bare table in a cold blue light, a final excuse that minimises a "
        "premeditated plot, graphic novel noir. The paper, the ash, the table and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_unraveling_hitman_suicide_story": (
        "a plain folded envelope lying on the floor beside an overturned wooden chair in a dim empty "
        "room, a torn corner and a cold shaft of window light across the boards, a clumsy story that "
        "cannot be made to hold, graphic novel noir. The envelope, the chair, the floor and every surface "
        "are completely blank and unmarked with no writing, no letters, no numbers, no postage and no "
        "marks of any kind"
    ),
    # ---------------- TK6 ----------------
    "tk13_first_degree_murder_life_verdict": (
        "a heavy wooden gavel resting on a dark courthouse sounding block beside a plain blank folder, "
        "cold light raking across the wood grain, a model daughter closing her youth with a life "
        "sentence, graphic novel noir. The gavel, the block, the folder and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no insignia and no marks of any kind"
    ),
    "tk13_supreme_court_ontario_verdict": (
        "a solemn interior of a provincial superior court in Newmarket: carved dark oak panelling, a "
        "high empty judicial bench, rows of empty wooden pews and a cold shaft of window light on the "
        "floor, the verdict of first-degree murder, graphic novel noir. The panelling, the bench, the "
        "pews, the brass plate and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no logos and no marks of any kind"
    ),
    "tk13_court_appeals_conscience_sentence": (
        "a still life of bound legal briefs stacked on a dark wooden table with plain unmarked spines, a "
        "ribbon binder and a pair of reading glasses beside them, an appeal and a sentence of conscience, "
        "graphic novel noir. The brief covers, the spines, the binder, the label and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no court crests and no "
        "marks of any kind"
    ),
    "tk13_irreparable_family_fracture": (
        "a cracked vintage ceramic vase standing on a dark hallway sideboard, a sharp fissure running "
        "through its glazed body and a thin crack of light along the fracture line, a family that can "
        "never be mended, graphic novel noir. The vase, the sideboard, the wall and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_conditional_expectations_chasm": (
        "a large empty family dining table split down the middle by a deep harsh shadow, four chairs "
        "pushed back and one small chair turned away, a home turned toxic by conditional expectations, "
        "graphic novel noir. The table, the chairs, the tablecloth and every surface are completely blank "
        "and unmarked with no writing, no letters, no numbers, no place settings and no marks of any kind"
    ),
    "tk13_unheard_plea_emotional_wall": (
        "a thick closed soundproof wooden door with a dark brass handle, casting a massive hard shadow "
        "across the corridor wall, a small child's coat hanging on a hook nearby, the door to dialogue "
        "slammed shut, graphic novel noir. The door, the handle, the coat, the wall and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk13_safe_haven_sanctuary_lost": (
        "a faint warm porch light glowing at the front of a two-story suburban house shrouded in cold "
        "night mist, an empty pair of shoes on the step and a dark garden beyond, a home that has stopped "
        "being a safe haven, graphic novel noir. The house, the porch, the light fitting, the shoes and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers, no "
        "house numbers and no marks of any kind"
    ),
    # ---------------- the ket (CTA) ----------------
    "tk13_amber_eyes_closing_dossier_jennifer": (
        "a solemn closing still life of a closed dark leather-bound investigative dossier on an antique "
        "oak desk, a brass magnifying glass and a gold fountain pen resting beside it, a small amber "
        "owl-eye brooch glowing warmly in the lamplight, a dignified farewell frame, graphic novel "
        "noir. The cover, the spine and every paper object are completely blank and unmarked with no "
        "writing at all: the cover is plain bare leather with no title, no lettering and no printed marks"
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
    """Anh nen 16:9 goc Tap 13 — khong con tren dia => sinh thuan."""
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
        print("  %-46s <- %s" % (n, r))
