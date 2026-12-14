# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 17 ("Turpin Family / 13 đứa trẻ trong ngục tù ngoại ô").

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap17/KE_HOACH_CLIP_TAP17.md        (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap17_EN/KE_HOACH_CLIP_TAP17_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap17_JA/KE_HOACH_CLIP_TAP17_JA.md (JA)
  02_SAN_XUAT/TIKTOK/Tap17/SPEC_AUDIO_CLIP_TAP17.json   (+ EN/JA) -> truong "bg"
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap17/Danh_Sach_Anh_Tap17.md (bo nen 16:9 goc, mo ta VI)
  .work/bg_jobs_tap17.json                               (80 mo ta/prompt EN)
  => 6 clip (TK1..TK6) · 51 cau thoai · **40 nen duy nhat** (ma t17_*)
  => 40 ma t17_* IDENTICAL trong KE_HOACH_CLIP_TAP17.md cua VI / EN / JA
     (da doi chieu bang may: 40/40/40, khac biet 0).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t17_*.png (bo nen 16:9 goc cua Tap 17) KHONG con tren dia
  (assets/bg/ khong co t17_*; assets/bg/_raw/ cung khong co).
  => 40 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Khung doc + Negative.
  H26 §6.1 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHOP dung loi doc (ke hoach clip) + mo ta goc trong
        .work/bg_jobs_tap17.json.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t17/tk17_<ten>.jpg -> assets/bg/tk17_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap17/QC_NEN_9x16/  (ban de nguoi dung tu QC)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk17_" + ten 16:9 bo "t17_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : Cuoc goi 911 rang sang tu "ngoi nha kinh hoang" ---
    ("tk17_window_escape_sill_shadow", "t17_window_escape_sill_shadow"),
    ("tk17_perris_suburban_mist_dawn", "t17_perris_suburban_mist_dawn"),
    ("tk17_dispatcher_headset_trembling_desk", "t17_dispatcher_headset_trembling_desk"),
    ("tk17_dispatcher_lifeline_monitor_night", "t17_dispatcher_lifeline_monitor_night"),
    ("tk17_deputy_campos_cruiser_fog_arrival", "t17_deputy_campos_cruiser_fog_arrival"),
    ("tk17_house_of_horrors_dark_hallway", "t17_house_of_horrors_dark_hallway"),
    ("tk17_stunted_adult_victims_tragedy", "t17_stunted_adult_victims_tragedy"),
    ("tk17_dark_house_twelve_siblings_void", "t17_dark_house_twelve_siblings_void"),
    ("tk17_amber_eyes_closing_dossier_turpin", "t17_amber_eyes_closing_dossier_turpin"),
    # --- TK2 : Vo boc "gia dinh kieu mau" & Hieu ung Hao quang ---
    ("tk17_disneyland_identical_shirts_facade", "t17_disneyland_identical_shirts_facade"),
    ("tk17_computer_engineer_desk_blueprints", "t17_computer_engineer_desk_blueprints"),
    ("tk17_financial_collapse_bankruptcy_notices", "t17_financial_collapse_bankruptcy_notices"),
    ("tk17_sandcastle_day_school_sign_closed", "t17_sandcastle_day_school_sign_closed"),
    ("tk17_las_vegas_vow_renewal_glitz_shadow", "t17_las_vegas_vow_renewal_glitz_shadow"),
    ("tk17_complete_social_blindspot_concept", "t17_complete_social_blindspot_concept"),
    ("tk17_suburban_facade_curtain_drawn", "t17_suburban_facade_curtain_drawn"),
    # --- TK3 : Lech pha thoi gian & nhung mon do choi chua tung boc ---
    ("tk17_hoarded_unopened_toys_boxes", "t17_hoarded_unopened_toys_boxes"),
    ("tk17_inverted_day_night_clock_blinds", "t17_inverted_day_night_clock_blinds"),
    ("tk17_escalation_ropes_to_iron_chains", "t17_escalation_ropes_to_iron_chains"),
    ("tk17_dehumanization_living_props_shelf", "t17_dehumanization_living_props_shelf"),
    ("tk17_coercive_control_matrix_diagram", "t17_coercive_control_matrix_diagram"),
    ("tk17_iron_chains_and_bedpost_shadows", "t17_iron_chains_and_bedpost_shadows"),
    # --- TK4 : Hoi chung Dien cuong doi & Su au tri hoa co chu dich ---
    ("tk17_infantilization_concept_baby_crib_shadow", "t17_infantilization_concept_baby_crib_shadow"),
    ("tk17_folie_a_deux_entwined_shadows", "t17_folie_a_deux_entwined_shadows"),
    ("tk17_compartmentalization_two_drawers_void", "t17_compartmentalization_two_drawers_void"),
    ("tk17_hospital_warm_meal_healing_bed", "t17_hospital_warm_meal_healing_bed"),
    ("tk17_child_dignity_open_park_swing", "t17_child_dignity_open_park_swing"),
    # --- TK5 : Ke hoach hai nam & Cu nhay sinh ton cua Jordan ---
    ("tk17_two_year_escape_plan_secret_corner", "t17_two_year_escape_plan_secret_corner"),
    ("tk17_clandestine_wifi_glow_wardrobe", "t17_clandestine_wifi_glow_wardrobe"),
    ("tk17_imminent_relocation_cardboard_threat", "t17_imminent_relocation_cardboard_threat"),
    ("tk17_deactivated_cellphone_clutched_hand", "t17_deactivated_cellphone_clutched_hand"),
    ("tk17_evidence_photos_polaroid_clutch", "t17_evidence_photos_polaroid_clutch"),
    ("tk17_gift_of_fear_protective_instinct", "t17_gift_of_fear_protective_instinct"),
    ("tk17_jordan_turpin_spark_of_survival", "t17_jordan_turpin_spark_of_survival"),
    # --- TK6 : Ban an chung than & Khep lai nguc tu ngoai o ---
    ("tk17_courthouse_steps_shadow_justice", "t17_courthouse_steps_shadow_justice"),
    ("tk17_fourteen_felony_guilty_plea_docs", "t17_fourteen_felony_guilty_plea_docs"),
    ("tk17_district_attorney_indictment_press", "t17_district_attorney_indictment_press"),
    ("tk17_forgiveness_as_liberation_concept", "t17_forgiveness_as_liberation_concept"),
    ("tk17_community_vigilance_neighborhood_dawn", "t17_community_vigilance_neighborhood_dawn"),
    ("tk17_broadcast_interview_studio_hope", "t17_broadcast_interview_studio_hope"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08..tk16 de dong bo phong cach toan kenh.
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
# BOI CANH (H19 - khop loi doc cua tung cau trong KE_HOACH_CLIP_TAP17.md).
# Moi mo ta ket thuc bang menh de "completely blank and unmarked with no writing
# at all" (H26 §6.1) va KHONG bao gio pho mo ta vat mang chu.
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk17_window_escape_sill_shadow": (
        "a first-floor window of a dark suburban house cracked open at freezing dawn, faint pale light "
        "leaking through the gap, frost riming the frame, the thin silhouette of a teenage girl stepping "
        "over the cold windowsill out into the night air, the moment of escape, graphic novel noir. The "
        "window, the frame, the glass and every surface are completely blank and unmarked with no writing "
        "at all"
    ),
    "tk17_perris_suburban_mist_dawn": (
        "a deserted suburban street in Perris California on a freezing winter dawn, thick cold grey mist "
        "creeping over damp asphalt, identical two-storey stucco houses with dark unlit windows, a distant "
        "streetlamp casting a dim yellow glow into murky fog, one house at the far end swallowed by "
        "shadow, graphic novel noir. The houses, the road, the pavement and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk17_dispatcher_headset_trembling_desk": (
        "a 911 dispatcher workstation at night: a half-empty ceramic coffee mug gone cold, a pen resting on "
        "a plain blank case sheet under a low halogen desk lamp, a telephone headset and microphone "
        "crowding the desk edge, stunned disbelief, graphic novel noir. The mug, the pen, the sheet, the "
        "headset, the desk and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_dispatcher_lifeline_monitor_night": (
        "a darkened dispatch centre at night, rows of computer terminals glowing with abstract unreadable "
        "shapes of light, one solitary operator seen only as a silhouette against towering screens, a thin "
        "lifeline of light linking the room to the caller, graphic novel noir. The screens, the terminals, "
        "the desk and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_deputy_campos_cruiser_fog_arrival": (
        "a sheriff patrol cruiser parked on the shoulder of a foggy suburban road at dawn, red and blue "
        "rooftop lights diffusing softly into heavy mist, wet asphalt, the long approach to a house on a "
        "dead-end street, graphic novel noir. The cruiser, the lights, the road and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_house_of_horrors_dark_hallway": (
        "the interior of a pitch-black suburban hallway, a narrow tactical flashlight beam piercing "
        "airborne dust, heaps of neglected clutter and refuse heaped along the floor, closed bedroom "
        "doors receding into darkness, claustrophobic crime scene, graphic novel noir. The doors, the "
        "clutter, the floor and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_stunted_adult_victims_tragedy": (
        "a stripped bare room with stained thin mattresses lying on the floor and no furniture at all, "
        "harsh raking light slicing through closed blinds onto cold peeling walls, the tragedy of bodies "
        "kept small and growth stolen, graphic novel noir. The mattresses, the blinds, the walls and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_dark_house_twelve_siblings_void": (
        "the closed two-storey suburban house seen from outside, heavy blackout curtains drawn tight "
        "across every window, a lifeless facade, deep suffocating shadows cloaking the front porch, an "
        "ordinary neighbourhood street hiding an entirely sealed-off interior, graphic novel noir. The "
        "curtains, the windows, the facade, the porch and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk17_amber_eyes_closing_dossier_turpin": (
        "a dark mahogany desk at night, a plain closed manila case folder with a bare unmarked cover, a "
        "sleek amber feather emblem resting on the leather desk pad, a small cup of steaming tea beside a "
        "warm desk lamp, the closing of a case file, contemplative outro, graphic novel noir. The folder, "
        "the emblem, the cup, the lamp, the desk and every surface are completely blank and unmarked with "
        "no writing at all"
    ),
    # ---------------- TK2 ----------------
    "tk17_disneyland_identical_shirts_facade": (
        "a long row of identical matching polo shirts hanging rigidly in a dim closet, the same colour "
        "and the same cut repeated without end, a stiff row of empty hangers, stark artificial uniformity "
        "masking domestic oppression, graphic novel noir. The shirts, the hangers, the rail, the closet "
        "and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_computer_engineer_desk_blueprints": (
        "a 1990s technical workstation: a drafting table covered in unlabelled circuit diagrams and bare "
        "engineering schematics, thick technical manuals and rolled blueprints, a green desk lamp casting "
        "sharp shadows, cold meticulous engineer precision, graphic novel noir. The diagrams, the "
        "manuals, the blueprints, the lamp, the desk and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk17_financial_collapse_bankruptcy_notices": (
        "mounting stacks of unopened envelopes and blank folded sheets of paper tied with red string on a "
        "dark wooden table, a dim overhead lamp, the weight of crushing credit card debt and two "
        "bankruptcies, financial doom, graphic novel noir. The envelopes, the sheets, the string, the "
        "table and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_sandcastle_day_school_sign_closed": (
        "official home-school registration paperwork resting on a wooden desk, blank forms bearing heavy "
        "abstract red rubber ink marks and a round administrative seal impression, severe formalism used "
        "as a legal veil for sinister isolation, graphic novel noir. The forms, the seals, the desk and "
        "every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_las_vegas_vow_renewal_glitz_shadow": (
        "blurred colourful chapel neon reflected on a wet dark windowpane, cold rain trickling down the "
        "glass, the glittering public performance against the grim private reality hidden behind it, "
        "graphic novel noir. The glass, the window, the frame and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk17_complete_social_blindspot_concept": (
        "basic everyday hygiene items, a plain toothbrush and an unlabelled medicine bottle, isolated in "
        "a single spotlight beam against a vast pitch-black background, the profound cognitive blindness "
        "of an entire community, graphic novel noir. The toothbrush, the bottle, the surface they rest on "
        "and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_suburban_facade_curtain_drawn": (
        "a neat manicured suburban lawn and clean pavement under an overcast stormy sky, one house among "
        "them standing with its curtains drawn and its porch in deep shadow, the ordinary surface that "
        "concealed everything, graphic novel noir. The curtains, the windows, the lawn, the pavement and "
        "every surface are completely blank and unmarked with no writing at all"
    ),
    # ---------------- TK3 ----------------
    "tk17_hoarded_unopened_toys_boxes": (
        "tall stacks of pristine unopened toy boxes, plain unprinted cardboard sealed in reflective "
        "plastic packaging, piled high in a dusty dark room, bright shapes against bleak suffocating "
        "isolation, graphic novel noir. The boxes, the packaging, the shelves, the floor and every surface "
        "are completely blank and unmarked with no writing at all"
    ),
    "tk17_inverted_day_night_clock_blinds": (
        "a vintage wall clock whose face is turned into deep shadow with no readable markings, a room "
        "with completely shuttered blackout blinds, faint slivers of daylight barred from entering, a "
        "circadian rhythm inverted, surreal unease, graphic novel noir. The clock, the blinds, the wall "
        "and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_escalation_ropes_to_iron_chains": (
        "on dark wooden floorboards, frayed coarse hemp rope lying beside heavy iron linked chains and "
        "tarnished brass padlocks, cold raking side light, punishment escalating step by step, graphic "
        "novel noir. The rope, the chains, the padlocks, the floor and every surface are completely blank "
        "and unmarked with no writing at all"
    ),
    "tk17_dehumanization_living_props_shelf": (
        "blank wooden artist mannequins standing motionless in a rigid row on a dark dusty shelf, "
        "dramatic low-key lighting, faceless wooden figures reduced to objects, chilling metaphor for "
        "dehumanization, graphic novel noir. The mannequins, the shelf, the wall and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_coercive_control_matrix_diagram": (
        "an intricate web of fine dark threads stretched across a bare wall, anchored to a padlock, a "
        "closed gate and a shuttered window, an abstract lattice of isolation, surveillance and "
        "punishment, austere graphic novel aesthetic. The threads, the padlock, the gate, the window and "
        "every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_iron_chains_and_bedpost_shadows": (
        "heavy iron chains and large padlocks wrapped tightly around a battered metal bedpost in an "
        "unlit filthy room, deep chiaroscuro light accentuating rust and grim texture, the cold hardware "
        "of captivity, graphic novel noir. The chains, the padlocks, the bedpost, the frame and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    # ---------------- TK4 ----------------
    "tk17_infantilization_concept_baby_crib_shadow": (
        "an empty vintage wooden child crib standing in a bare adult bedroom, casting an enormous "
        "distorted shadow across a high desolate wall, deliberate infantilisation of adult victims, "
        "surreal psychological chiaroscuro, graphic novel noir. The crib, the bedding, the wall and every "
        "surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_folie_a_deux_entwined_shadows": (
        "two adult silhouettes standing very close together, their distorted shadows merging into a "
        "single dark entity on a peeling wallpaper wall, a shared delusion binding two people, graphic "
        "novel noir. The figures, the wallpaper, the wall and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk17_compartmentalization_two_drawers_void": (
        "an antique wooden desk with two pulled-out drawers, one holding a bright family portrait, the "
        "other filled with cold rusted iron chains, a stark psychological dichotomy, symbolic still "
        "life, graphic novel noir. The drawers, the portrait, the chains, the desk and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_hospital_warm_meal_healing_bed": (
        "a clean hospital bedside table with a warm meal tray, a fresh glass of water and a neatly folded "
        "blanket, soft morning sunlight through sheer curtains, the first ordinary mercy of physical "
        "recovery, graphic novel noir. The tray, the glass, the blanket, the table and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_child_dignity_open_park_swing": (
        "an empty wooden swing swaying gently beneath a grand oak tree in a breezy public park, dappled "
        "light falling on grass, the dignity of a stolen childhood finally reclaimed, graphic novel noir. "
        "The swing, the seat, the chain, the tree and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    # ---------------- TK5 ----------------
    "tk17_two_year_escape_plan_secret_corner": (
        "the dark secret corner of a cramped bedroom, tucked beneath a bed frame and behind a wardrobe "
        "door, harsh shadows cutting across worn floorboards, a tiny stub of pencil beside a crumpled "
        "blank scrap of paper, undisturbed dust, clandestine defiance, graphic novel noir. The pencil, "
        "the scrap, the floorboards, the bed frame and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk17_clandestine_wifi_glow_wardrobe": (
        "inside a cramped dark closet, faint cold blue luminescence from a hidden phone screen illuminating "
        "hanging garments and drifting dust motes, a secret window onto the outside world, graphic novel "
        "noir. The phone, the screen, the garments, the closet and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk17_imminent_relocation_cardboard_threat": (
        "half-packed cardboard moving boxes and rolls of brown packing tape strewn across a barren living "
        "room floor, cold moonlight filtering through blinds, the ticking clock of a move that can no "
        "longer be waited out, foreboding, graphic novel noir. The boxes, the tape, the blinds, the floor "
        "and every surface are completely blank and unmarked with no writing at all"
    ),
    "tk17_deactivated_cellphone_clutched_hand": (
        "a close view of a frail teenage hand clutching a scuffed old mobile phone with a cracked screen, "
        "standing alone at the edge of a fog-bound suburban intersection, wet asphalt fading into foggy "
        "darkness, the disorientation of a girl who has never walked the street alone, graphic novel noir. "
        "The phone, the screen, the hand, the road and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk17_evidence_photos_polaroid_clutch": (
        "a lone small silhouette standing at a frosty street curb in dense morning fog, arms folded tight "
        "around a bundle of instant photographs held against the chest, distant flashing emergency lights "
        "smearing red and blue across wet pavement, a race against time, graphic novel noir. The "
        "photographs, the figure, the curb, the road and every surface are completely blank and unmarked "
        "with no writing at all"
    ),
    "tk17_gift_of_fear_protective_instinct": (
        "the silhouette of an older sibling's arm resting protectively around the frail silhouette of a "
        "younger sibling in a dim room, love standing against the terror of punishment, tender and tense "
        "chiaroscuro, graphic novel noir. The figures, the room and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk17_jordan_turpin_spark_of_survival": (
        "a single candle flame burning steadily at the centre of an immense pitch-black void, deep shadow "
        "gradients, one small unbreakable spark of human will against absolute tyranny, poetic "
        "chiaroscuro, graphic novel noir. The candle, the flame, the holder and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    # ---------------- TK6 ----------------
    "tk17_courthouse_steps_shadow_justice": (
        "massive stone courthouse pillars and grand granite steps under a heavy overcast sky, monumental "
        "low-angle architecture, the solemn dignity of the justice system about to deliver its verdict, "
        "graphic novel noir. The pillars, the steps, the stone and every surface are completely blank and "
        "unmarked with no writing at all"
    ),
    "tk17_fourteen_felony_guilty_plea_docs": (
        "a bound legal document with plain blank pages resting on a dark mahogany court table, an ink pen "
        "laid beside it, the hard shadow of a gavel falling across the sheet, an irreversible conviction, "
        "graphic novel noir. The document, the pages, the pen, the table and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk17_district_attorney_indictment_press": (
        "a press conference lectern packed with media microphones, a thick manila folder of blank "
        "documents lying in a sharp spotlight, a severe judicial atmosphere, investigative still life, "
        "graphic novel noir. The microphones, the folder, the documents, the lectern and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_forgiveness_as_liberation_concept": (
        "a severed iron chain link lying broken on polished courthouse marble, a dramatic vertical shaft "
        "of light cutting through the gloom, forgiveness as the end of the power to wound, symbolic still "
        "life, graphic novel noir. The chain link, the marble, the floor and every surface are completely "
        "blank and unmarked with no writing at all"
    ),
    "tk17_community_vigilance_neighborhood_dawn": (
        "a peaceful suburban neighbourhood street at sunrise, pale light on green lawns and sidewalks, "
        "quiet houses with warm windows, renewal and the watchfulness of neighbours, uplifting wide-angle "
        "view, graphic novel noir. The houses, the windows, the lawns, the road and every surface are "
        "completely blank and unmarked with no writing at all"
    ),
    "tk17_broadcast_interview_studio_hope": (
        "a broadcast television interview studio, professional studio spotlights illuminating an empty "
        "guest armchair and a microphone on a stand, inspiring public courage and resilience, graphic "
        "novel noir. The chair, the microphone, the stand, the studio and every surface are completely "
        "blank and unmarked with no writing at all"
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
    extra = [n for n in SCENE if n not in [p[0] for p in PAIRS]]
    if extra:
        print("MO TA THUA: %s" % ", ".join(extra))
    # H26 §6.1 - quet tu khoa "vat mang chu" CHI TRONG phan BOI CANH
    # (khong quet NEG/ STYLE/ FRAME vi chung da co "no text / no writing")
    # Dung \b de tranh false positive: "unlabelled" != "labelled", "threads" != "reads"
    import re as _re
    BAD = _re.compile(
        r"\b(titled|labeled|labelled|inscribed|newspaper|headline|placard|caption|"
        r"handwritten|written|sign|signage|words|lettering|reads|billboard|banner|"
        r"engraved|printed|typed|scrawled|etched)\b")
    n_bad = 0
    for n9, n16 in PAIRS:
        p = SCENE[n9].lower()
        hits = sorted(set(BAD.findall(p)))
        if hits:
            n_bad += 1
            print("%-52s  <-- CHECK %s" % (n9, hits))
        else:
            print("%-52s %5d ky tu  OK" % (n9, len(prompt_for(n9))))
    print("\n%d/40 co tu khoa nghi chu trong boi canh" % n_bad)
