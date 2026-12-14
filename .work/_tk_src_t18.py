# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 18 ("Cuong tin tan the & Thuyet Zombie").

NGUON SU THAT (da doi chieu bang may):
  02_SAN_XUAT/TIKTOK/Tap18/KE_HOACH_CLIP_TAP18.md        (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap18_EN/KE_HOACH_CLIP_TAP18_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap18_JA/KE_HOACH_CLIP_TAP18_JA.md (JA)
  02_SAN_XUAT/TIKTOK/Tap18/SPEC_AUDIO_CLIP_TAP18.json   (+ EN/JA) -> truong "bg"
  .work/bg_jobs_tap18.json (80) + .work/bg_jobs_tap18_new61.json (61)  -> mo ta EN
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap18/Danh_Sach_Anh_Tap18.md             -> mo ta VI
  => 6 clip (TK1..TK6) · **44 nen duy nhat** (ma t18_*)
  => SPEC VI/EN/JA IDENTICAL 44/44/44 (thu tu + tap); KE_HOACH md VI cung 44 (khop 44/44).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/ khong co t18_* (bo nen 16:9 goc cua Tap 18 khong con tren dia).
  => 44 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax, KHONG dung anh tham chieu
     (H26 §6.1: MiniMax se copy chu AI xuong nen 9:16 khi co anh tham chieu mang chu).

QUY TAC:
  H21 - prompt 4 tang: Style Prefix + Boi canh + Khung doc 9:16 + Negative.
  H26 §6.1 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt (titled/labeled/inscribed/
        newspaper/writing/labels/headline/placard/...), mo ta BE MAT TRONG thay cho vat
        mang chu, + them menh de "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHOP dung loi doc (ke hoach clip) + mo ta goc trong bg_jobs_tap18*.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan, khong lo mat, khong lo mat.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do TINH VAT /
        KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t18/tk18_<ten>.jpg -> assets/bg/tk18_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk18_" + ten 16:9 bo "t18_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : Dam cuoi Hawaii luc hai con mat tich ---
    ("tk18_kauai_beach_wedding_dusk_shadows", "t18_kauai_beach_wedding_dusk_shadows"),
    ("tk18_missing_children_flyers_wet_pole", "t18_missing_children_flyers_wet_pole"),
    ("tk18_empty_swing_and_family_house_shadow", "t18_empty_swing_and_family_house_shadow"),
    ("tk18_fbi_taskforce_map_multistate_flight", "t18_fbi_taskforce_map_multistate_flight"),
    ("tk18_rexburg_townhome_empty_lock_police_door", "t18_rexburg_townhome_empty_lock_police_door"),
    ("tk18_salem_rural_farm_gate_distant_ominous", "t18_salem_rural_farm_gate_distant_ominous"),
    ("tk18_b1_chalk_timeline_blackboard_dark", "t18_b1_chalk_timeline_blackboard_dark"),
    ("tk18_amber_eyes_closing_dossier_vallow", "t18_amber_eyes_closing_dossier_vallow"),
    # --- TK2 : Bi mat duoi manh dat trang trai Salem ---
    ("tk18_fbi_convoy_freemont_farmhouse_dawn", "t18_fbi_convoy_freemont_farmhouse_dawn"),
    ("tk18_pet_cemetery_excavation_trench", "t18_pet_cemetery_excavation_trench"),
    ("tk18_b2_forensic_evidence_boxes_stacked", "t18_b2_forensic_evidence_boxes_stacked"),
    ("tk18_springville_cemetery_tammy_exhumation", "t18_springville_cemetery_tammy_exhumation"),
    ("tk18_three_tiered_staircase_escalation_trap", "t18_three_tiered_staircase_escalation_trap"),
    ("tk18_b2_shattered_family_tree_sketch", "t18_b2_shattered_family_tree_sketch"),
    # --- TK3 : Co may cuong tin doi Folie a Deux ---
    ("tk18_shattered_maternal_identity_mirror", "t18_shattered_maternal_identity_mirror"),
    ("tk18_salt_lake_hotel_conference_podium", "t18_salt_lake_hotel_conference_podium"),
    ("tk18_folie_a_deux_entangled_threads", "t18_folie_a_deux_entangled_threads"),
    ("tk18_toxic_narcissistic_embrace_shadows", "t18_toxic_narcissistic_embrace_shadows"),
    ("tk18_light_dark_matrix_ledger_scales", "t18_light_dark_matrix_ledger_scales"),
    ("tk18_one_hundred_forty_four_thousand_scroll", "t18_one_hundred_forty_four_thousand_scroll"),
    ("tk18_b3_distorted_reflection_dark_mirror", "t18_b3_distorted_reflection_dark_mirror"),
    # --- TK4 : Thuyet Zombie & cai bay phi nhan tinh hoa ---
    ("tk18_zombie_doctrine_shattered_clay_mask", "t18_zombie_doctrine_shattered_clay_mask"),
    ("tk18_dehumanization_abyss_doll_in_dark", "t18_dehumanization_abyss_doll_in_dark"),
    ("tk18_b3_broken_clay_mask_fragments_floor", "t18_b3_broken_clay_mask_fragments_floor"),
    ("tk18_compartmentalized_mind_divided_cabinet", "t18_compartmentalized_mind_divided_cabinet"),
    ("tk18_life_insurance_policy_payout_checks", "t18_life_insurance_policy_payout_checks"),
    ("tk18_social_security_bank_statements_fraud", "t18_social_security_bank_statements_fraud"),
    ("tk18_wiretap_log_dual_motive_dossier", "t18_wiretap_log_dual_motive_dossier"),
    ("tk18_b3_unmarked_ledger_closed_vault", "t18_b3_unmarked_ledger_closed_vault"),
    # --- TK5 : Hai ban an lich su cho cap doi tan the ---
    ("tk18_boise_ada_county_courthouse_exterior", "t18_boise_ada_county_courthouse_exterior"),
    ("tk18_ada_courtroom_prosecution_evidence_stacks", "t18_ada_courtroom_prosecution_evidence_stacks"),
    ("tk18_judge_gavel_triple_life_verdict", "t18_judge_gavel_triple_life_verdict"),
    ("tk18_chad_daybell_trial_death_penalty_notice", "t18_chad_daybell_trial_death_penalty_notice"),
    ("tk18_death_row_order_fremont_seal", "t18_death_row_order_fremont_seal"),
    ("tk18_narcissistic_collapse_crumbling_statue", "t18_narcissistic_collapse_crumbling_statue"),
    ("tk18_podium_microphone_remorseless_statement", "t18_podium_microphone_remorseless_statement"),
    ("tk18_iron_prison_gates_closing_clang", "t18_iron_prison_gates_closing_clang"),
    # --- TK6 : Duc tin chan chinh hay ta thuyet huy diet ---
    ("tk18_rexburg_memorial_park_spring_blossom", "t18_rexburg_memorial_park_spring_blossom"),
    ("tk18_community_solidarity_lanterns_dusk", "t18_community_solidarity_lanterns_dusk"),
    ("tk18_idaho_state_capitol_dome_legislative_reform", "t18_idaho_state_capitol_dome_legislative_reform"),
    ("tk18_shield_of_critical_thinking_ancient_marble", "t18_shield_of_critical_thinking_ancient_marble"),
    ("tk18_b5_broken_golden_scepter_stone", "t18_b5_broken_golden_scepter_stone"),
    ("tk18_tylee_and_jj_memorial_bronze_plaque", "t18_tylee_and_jj_memorial_bronze_plaque"),
    ("tk18_golden_rule_child_safety_crest", "t18_golden_rule_child_safety_crest"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk16/tk17 de dong bo phong cach toan kenh.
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
# BOI CANH (H19 - khop loi doc cua tung cau trong KE_HOACH_CLIP_TAP18.md).
# Moi mo ta ket thuc bang menh de "completely blank and unmarked with no writing
# at all" (H26 §6.1) va KHONG bao gio pho mo ta vat mang chu.
# Voi moi vat mang chu (tờ giấy, tấm biển, quyển sổ, bia hộp, biển báo...):
#   gỡ chữ -> mo ta BỀ MẶT TRƯNG (plain blank unmarked ...).
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk18_kauai_beach_wedding_dusk_shadows": (
        "a desolate Hawaiian tropical beach on Kauai at cold overcast dusk, two dark silhouetted adult "
        "figures seen from behind standing near the water edge, heavy grey crashing waves, a fading "
        "gloomy horizon swallowed by mist, graphic novel noir. The sand, the water, the sky and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_missing_children_flyers_wet_pole": (
        "a dark utility pole at a desolate chilly autumn street corner, several crumpled rain-soaked "
        "blank paper sheets stapled to the wood, cold water droplets running down the wet fibre, torn "
        "edges flapping in the wind, a desperate search that has gone cold, graphic novel noir. The "
        "paper sheets, the pole, the street and every surface are completely blank and unmarked with no "
        "writing at all"
    ),
    "tk18_empty_swing_and_family_house_shadow": (
        "a lone wooden child swing swaying gently in chilling wind beside an unlit suburban porch, heavy "
        "drawn curtains behind dark windows, a large oppressive house looming behind, suffocating silence "
        "of missing innocence, graphic novel noir. The swing, the seat, the curtains, the house and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_fbi_taskforce_map_multistate_flight": (
        "an investigative command room table covered with large blank unmarked sheets of paper and plain "
        "rolled maps, thin red grease-pencil tracking lines and small dark pushpins drawn across them "
        "linking distant places, dim focused overhead lamplight, high-stakes manhunt tension, graphic novel "
        "noir. The maps, the paper sheets, the table and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk18_rexburg_townhome_empty_lock_police_door": (
        "the interior of a deserted rental townhome in Rexburg, the front door left slightly ajar, bare "
        "empty living room floorboards catching cold moonlight, scuffed dust marks of a hurried departure, "
        "eerie abandonment after a clandestine escape, graphic novel noir. The door, the lock, the "
        "floorboards and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_salem_rural_farm_gate_distant_ominous": (
        "a rusted iron farm gate standing open onto a lonely dirt road leading toward a secluded rural "
        "property in Salem Idaho, a distant farmhouse silhouette at the end of the track, bruised stormy "
        "overcast sky pressing down, graphic novel noir. The gate, the road, the farmhouse and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_b1_chalk_timeline_blackboard_dark": (
        "a dark slate chalkboard covered in abstract chalk flowchart lines connecting plain blank circular "
        "nodes, a wooden eraser resting on the rail, a cold police office corner in deep shadow, moody "
        "chiaroscuro lighting, graphic novel noir. The chalkboard, the chalk lines, the eraser and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_amber_eyes_closing_dossier_vallow": (
        "a dark mahogany desk at night, a plain closed manila case folder with a bare unmarked cover, a "
        "sleek amber feather emblem resting on the leather desk pad, a small cup of steaming tea beside a "
        "dim desk lamp, contemplative closing shot, graphic novel noir. The folder, the emblem, the cup, "
        "the lamp, the desk and every surface are completely blank and unmarked with no writing at all"
    ),
    # ---------------- TK2 ----------------
    "tk18_fbi_convoy_freemont_farmhouse_dawn": (
        "a grim wide view of plain white mobile forensic trucks and unmarked dark law enforcement vehicles "
        "cordoning off a remote rural farmhouse, white pop-up forensic tents pitched on dry Idaho soil, a "
        "tense cold dawn operation, graphic novel noir. The vehicles, the tents, the farmhouse, the soil "
        "and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_pet_cemetery_excavation_trench": (
        "a somber forensic excavation site in a quiet tree-lined backyard corner, a deep disturbed soil "
        "trench surrounded by small plain yellow evidence marker flags, solemn investigative atmosphere, "
        "heavy chiaroscuro shadows, graphic novel noir. The markers, the trench, the soil and every surface "
        "are completely blank and unmarked with no writing at all"
    ),
    "tk18_b2_forensic_evidence_boxes_stacked": (
        "stacks of plain brown cardboard evidence archive boxes on metal utility shelving in a dimly lit "
        "evidence room, sealed with plain clear tape, heavy dust, institutional chill, graphic novel noir. "
        "The boxes, the tape, the shelves and every surface are completely blank and unmarked with no "
        "writing at all"
    ),
    "tk18_springville_cemetery_tammy_exhumation": (
        "a solemn early morning exhumation scene in a misty historic hillside cemetery in Utah, plain "
        "fabric forensic privacy screens erected over a fresh grave plot, ancient marble headstones with "
        "blank weathered surfaces shrouded in cold fog, graphic novel noir. The screens, the headstones, "
        "the grass and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_three_tiered_staircase_escalation_trap": (
        "an austere cracked stone staircase descending into a pitch-black abyss, three distinct levels "
        "illuminated by harsh raking side light, cold stone steps worn smooth, a visual metaphor of "
        "escalating violence, graphic novel noir. The steps, the stone, the walls and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_b2_shattered_family_tree_sketch": (
        "a dark investigative table with an abstract charcoal sketch of branching genealogy lines, heavy "
        "black strokes crossing several branches out, deep chiaroscuro, psychological devastation, "
        "graphic novel noir. The sketch, the paper, the table and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    # ---------------- TK3 ----------------
    "tk18_shattered_maternal_identity_mirror": (
        "a heavily fractured wall mirror, jagged glass shards reflecting dark distorted empty voids, "
        "splinters catching a cold raking light, visceral collapse of maternal trust, graphic novel noir. "
        "The glass, the shards, the wall and every surface are completely blank and unmarked with no "
        "writing at all"
    ),
    "tk18_salt_lake_hotel_conference_podium": (
        "the interior of a dim hotel seminar hall, empty rows of upholstered chairs receding into shadow, a "
        "distant illuminated wooden speaker lectern under a single cold spotlight, a stage set for a toxic "
        "narcissistic fusion, graphic novel noir. The lectern, the chairs, the podium and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_folie_a_deux_entangled_threads": (
        "two thick black fibrous ropes twisting and tangling together into an inextricable knot against a "
        "dark textured parchment backdrop, cold raking light picking out the fibre, a visual metaphor of a "
        "shared delusion, graphic novel noir. The ropes, the parchment and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk18_toxic_narcissistic_embrace_shadows": (
        "two dark silhouetted figures seen from behind standing close together in an empty hotel corridor, "
        "exaggerated monstrous shadows cast across the textured wall, psychological dread, graphic novel "
        "noir. The figures, the corridor, the wall and every surface are completely blank and unmarked with "
        "no writing at all"
    ),
    "tk18_light_dark_matrix_ledger_scales": (
        "an open black leather journal lying open on a dark table, the facing pages holding only faint "
        "blank ruled columns of pale pencil marks and empty spaces, a small tarnished brass scale softly "
        "out of focus behind, disturbing arbitrary cult judgement, graphic novel noir. The journal, the "
        "pages, the pencil, the table and every surface are completely blank and unmarked with no writing "
        "at all"
    ),
    "tk18_one_hundred_forty_four_thousand_scroll": (
        "an aged blank parchment scroll unrolled across a dark table, its surface yellowed and creased but "
        "entirely empty, a flickering candle flame casting nervous shadows, delusional grandiosity, "
        "graphic novel noir. The scroll, the parchment, the table and every surface are completely blank "
        "and unmarked with no writing at all"
    ),
    "tk18_b3_distorted_reflection_dark_mirror": (
        "an antique tarnished bathroom mirror with peeling silver backing and heavy water stains, "
        "reflecting only an indistinct dark shape in dim moonlight, cold cracked tiles behind, "
        "psychological fragmentation, graphic novel noir. The mirror, the tiles and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    # ---------------- TK4 ----------------
    "tk18_zombie_doctrine_shattered_clay_mask": (
        "a cracked and shattered plain porcelain child theatrical mask lying on dark slate stones, no "
        "features and no eyes, cold raking chiaroscuro light, a symbol of dehumanising ideology, graphic "
        "novel noir. The mask, the shards, the stones and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk18_dehumanization_abyss_doll_in_dark": (
        "a solitary vintage fabric doll lying discarded in a deep dark shadowy corner, a sharp ray of cold "
        "moonlight falling across its blank cloth body, total destruction of maternal empathy, graphic "
        "novel noir. The doll, the floor, the wall and every surface are completely blank and unmarked with "
        "no writing at all"
    ),
    "tk18_b3_broken_clay_mask_fragments_floor": (
        "broken fragments of a plain featureless white ceramic face mask lying scattered on cold cracked "
        "concrete, a single overhead pool of harsh light, chilling metaphor of dehumanisation, graphic novel "
        "noir. The fragments, the concrete and every surface are completely blank and unmarked with no "
        "writing at all"
    ),
    "tk18_compartmentalized_mind_divided_cabinet": (
        "an antique wooden apothecary cabinet with two open drawers, the left holding a delicate folded "
        "baby knit sweater, the right holding heavy rusted iron chains and a cold padlock, a stark "
        "psychological dichotomy, graphic novel noir. The cabinet, the drawers, the chains and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_life_insurance_policy_payout_checks": (
        "a plain blank folded contract sheet with a heavy embossed seal impression lying on dark polished "
        "wood beside a plain untitled boarding pass and a sleek fountain pen, cold raking light, calculated "
        "sinister betrayal, graphic novel noir. The sheet, the pass, the seal, the pen and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_social_security_bank_statements_fraud": (
        "plain blank sheets of thin paper spread under a magnifying glass on a dark desk, faint abstract "
        "ruled grid lines and pale uninked blocks on the pages, cold investigative light, exposing dark "
        "material greed, graphic novel noir. The sheets, the glass, the desk and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk18_wiretap_log_dual_motive_dossier": (
        "an investigative desk with plain blank stacked case papers and a thin transcript pad, a capped pen "
        "and a small reel-to-reel recorder, all lit by a green desk visor lamp, deep surrounding shadow, "
        "graphic novel noir. The papers, the pad, the pen, the recorder and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk18_b3_unmarked_ledger_closed_vault": (
        "a thick closed leather ledger book with a plain black cover lying beside a heavy brass key on a "
        "dark mahogany table, a single spotlight from above, cold financial calculus, graphic novel noir. "
        "The ledger, the key, the table and every surface are completely blank and unmarked with no writing "
        "at all"
    ),
    # ---------------- TK5 ----------------
    "tk18_boise_ada_county_courthouse_exterior": (
        "an imposing courthouse exterior in Boise Idaho under a dramatic slate-grey sky, massive stone "
        "columns and wide concrete steps rising toward heavy wooden doors, solemn bastion of earthly "
        "justice, graphic novel noir. The stonework, the doors, the steps and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk18_ada_courtroom_prosecution_evidence_stacks": (
        "a courtroom prosecution desk piled high with thick legal binders whose spines are plain and "
        "unmarked, plain cardboard forensic evidence boxes and small sealed digital drives, dignified "
        "solemn atmosphere, graphic novel noir. The binders, the boxes, the desk and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_judge_gavel_triple_life_verdict": (
        "a heavy dark hardwood judicial gavel resting on its sounding block on the judge's bench, a plain "
        "blank sheet of paper beside it, cold overhead light, the finality of earthly law, graphic novel "
        "noir. The gavel, the block, the sheet and every surface are completely blank and unmarked with no "
        "writing at all"
    ),
    "tk18_chad_daybell_trial_death_penalty_notice": (
        "a plain folded legal filing sheet resting on a courtroom desk under harsh overhead fluorescent "
        "light, a cold hard shadow falling across the empty page, ultimate legal retribution, graphic novel "
        "noir. The sheet, the desk and every surface are completely blank and unmarked with no writing at "
        "all"
    ),
    "tk18_death_row_order_fremont_seal": (
        "an official court order sheet with a blank unmarked face bearing a deep embossed gold circular "
        "county seal impression and abstract ink strokes, held by a cold evidence tweezer on dark felt, "
        "judicial finality, graphic novel noir. The order, the seal, the tweezer and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_narcissistic_collapse_crumbling_statue": (
        "a proud classical plaster bust crumbling and cracking apart into dust from within, a hollow core "
        "revealed under stark side lighting, plaster fragments scattered on the pedestal, graphic novel "
        "noir. The bust, the fragments, the pedestal and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk18_podium_microphone_remorseless_statement": (
        "a lone gooseneck microphone at the courtroom sentencing lectern, dim mahogany background falling "
        "away into black, a cold light catching only the metal stem, chilling echo of unrepentant "
        "delusion, graphic novel noir. The microphone, the lectern and every surface are completely blank "
        "and unmarked with no writing at all"
    ),
    "tk18_iron_prison_gates_closing_clang": (
        "massive black iron prison security gates slamming shut, heavy steel sliding bolts and a reinforced "
        "padlock mechanism, deep high-contrast shadows, eternal incarceration, graphic novel noir. The "
        "gates, the bolts, the padlock and every surface are completely blank and unmarked with no writing "
        "at all"
    ),
    # ---------------- TK6 ----------------
    "tk18_rexburg_memorial_park_spring_blossom": (
        "a serene children's memorial park in Rexburg, bare blossoming branches against a pale cold "
        "overcast sky, a peaceful playground swing standing empty, soft muted light, a quiet victory of "
        "love over darkness, graphic novel noir. The swing, the branches, the path and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk18_community_solidarity_lanterns_dusk": (
        "a peaceful evening community vigil in twilight, a crowd of dark silhouetted townspeople seen "
        "from behind holding small warm glowing lanterns, cold blue dusk behind the amber points of "
        "light, collective healing, graphic novel noir. The lanterns, the figures, the ground and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk18_idaho_state_capitol_dome_legislative_reform": (
        "a majestic low-angle architectural view of the Idaho State Capitol dome in Boise, neoclassical "
        "marble columns rising against a pale cold morning sky, solemn institutional grandeur, graphic "
        "novel noir. The dome, the marble, the steps and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk18_shield_of_critical_thinking_ancient_marble": (
        "a carved plain stone shield with a smooth undecorated face resting on a pedestal beside an "
        "unlit iron torch, strong chiaroscuro light, intellectual defence against toxic dogma, graphic "
        "novel noir. The shield, the torch, the pedestal and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk18_b5_broken_golden_scepter_stone": (
        "an ornate gilded ceremonial scepter snapped cleanly in two halves lying on cracked dark "
        "flagstones, a single overhead spotlight catching the torn gold, shattered divine delusions, "
        "graphic novel noir. The scepter, the flagstones and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk18_tylee_and_jj_memorial_bronze_plaque": (
        "a weathered bronze memorial plaque with a smooth blank raised surface mounted on natural granite "
        "stone, soft wildflowers surrounding the base, gentle muted light, eternal remembrance, graphic "
        "novel noir. The plaque, the granite, the flowers and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk18_golden_rule_child_safety_crest": (
        "a polished bronze commemorative medallion with a smooth blank domed face resting on a dark "
        "walnut desk beside closed leather-bound legal volumes, one steady directional light, unwavering "
        "commitment, graphic novel noir. The medallion, the books, the desk and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
}


def prompt_for(name):
    """Prompt 4 tang cho 1 nen doc 9:16 (H21)."""
    if name not in SCENE:
        raise KeyError("khong co mo ta cho nen: %s" % name)
    return STYLE + SCENE[name] + FRAME + NEG


def all_names():
    return [n for n, _ in PAIRS]


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("so nen: %d" % len(PAIRS))
    miss = [n for n, _ in PAIRS if n not in SCENE]
    extra = [k for k in SCENE if k not in dict(PAIRS)]
    print("thieu mo ta: %s" % (miss or "khong co"))
    print("mo ta thua: %s" % (extra or "khong co"))
    print()
    print(prompt_for(PAIRS[0][0]))
