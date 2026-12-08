# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 11 + mo ta canh.

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap11/KE_HOACH_CLIP_TAP11.md   (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap11_EN/ , Tap11_JA/            (EN / JA - synced 1:1)
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap11/Danh_Sach_Anh_Tap11.md (mo ta canh 16:9 goc)
  => 6 clip (TK1..TK6) · 50 cau thoai · **36 nen duy nhat** (ma t11_*)
  => da doi chieu: 36 ma t11_* IDENTICAL trong SPEC_AUDIO_CLIP_TAP11.json cua VI/EN/JA.

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t11_*.png (bo nen 16:9 goc cua Tap 11) KHONG con tren dia
  (assets/bg/ chi con tk05_*, tk10_* ...; khong co t11_*; glob **/t11_* = 0 ket qua).
  => 36 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (tu 00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHop dung loi doc (ke hoach clip) + mo ta goc trong
        Danh_Sach_Anh_Tap11.md.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t11/tk11_<ten>.jpg -> assets/bg/tk11_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap11/QC_NEN_9x16/  (ban QC cho nguoi dung)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk11_" + ten 16:9 bo "t11_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : ngoi nha mau hong & bay hieu ung hao quang ---
    ("tk11_closed_pink_door_abyss", "t11_closed_pink_door_abyss"),
    ("tk11_pink_house_57_bayview", "t11_pink_house_57_bayview"),
    ("tk11_paul_bernardo_dashing_car", "t11_paul_bernardo_dashing_car"),
    ("tk11_karla_veterinary_clinic", "t11_karla_veterinary_clinic"),
    ("tk11_suburban_admiration_facade", "t11_suburban_admiration_facade"),
    ("tk11_expert_desk_lamp", "t11_expert_desk_lamp"),
    ("tk11_pink_house_winter_dusk", "t11_pink_house_winter_dusk"),
    ("tk11_amber_eyes_closing_dossier_bernardo", "t11_amber_eyes_closing_dossier_bernardo"),
    # --- TK2 : 4 nac thang leo thang toi ac ---
    ("tk11_investigation_board_four_stages", "t11_investigation_board_four_stages"),
    ("tk11_scarborough_night_street_lurking", "t11_scarborough_night_street_lurking"),
    ("tk11_silent_christmas_tragedy", "t11_silent_christmas_tragedy"),
    ("tk11_christmas_1990_halothane_bottle", "t11_christmas_1990_halothane_bottle"),
    ("tk11_bayview_basement_concrete", "t11_bayview_basement_concrete"),
    ("tk11_church_parking_lot_ambush", "t11_church_parking_lot_ambush"),
    ("tk11_church_parking_daytime_abduction", "t11_church_parking_daytime_abduction"),
    ("tk11_coupled_shadows_mirror", "t11_coupled_shadows_mirror"),
    # --- TK3 : hoi chung dien cuong doi & co che vat hoa ---
    ("tk11_folie_a_deux_resonance", "t11_folie_a_deux_resonance"),
    ("tk11_destructive_flame_alliance", "t11_destructive_flame_alliance"),
    ("tk11_obedient_accomplice_strings", "t11_obedient_accomplice_strings"),
    ("tk11_featureless_peg_dolls", "t11_featureless_peg_dolls"),
    ("tk11_covert_sociopath_profile", "t11_covert_sociopath_profile"),
    # --- TK4 : diem gan noi tai ---
    ("tk11_cracked_mirror_hallway", "t11_cracked_mirror_hallway"),
    ("tk11_flashlight_shattered_hallway", "t11_flashlight_shattered_hallway"),
    ("tk11_interrogation_bruised_facade", "t11_interrogation_bruised_facade"),
    ("tk11_escape_to_parents_porch", "t11_escape_to_parents_porch"),
    # --- TK5 : 6 cuon bang tren tran nha & thoa thuan voi quy du ---
    ("tk11_six_tapes_on_floor", "t11_six_tapes_on_floor"),
    ("tk11_deal_with_the_devil_contract", "t11_deal_with_the_devil_contract"),
    ("tk11_dark_screening_room_projector", "t11_dark_screening_room_projector"),
    ("tk11_investigator_nausea_monitor", "t11_investigator_nausea_monitor"),
    ("tk11_equal_partner_in_cruelty", "t11_equal_partner_in_cruelty"),
    ("tk11_mockery_of_justice_tears", "t11_mockery_of_justice_tears"),
    ("tk11_victim_playing_camouflage_mirror", "t11_victim_playing_camouflage_mirror"),
    # --- TK6 : nuoc mat ca sau & ban an cong ly ---
    ("tk11_weaponized_victim_playing", "t11_weaponized_victim_playing"),
    ("tk11_fragile_beauty_manipulation", "t11_fragile_beauty_manipulation"),
    ("tk11_courtroom_gavel_bench", "t11_courtroom_gavel_bench"),
    ("tk11_disguised_predator_scales", "t11_disguised_predator_scales"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09/tk10 de dong bo phong cach toan kenh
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
    "no visible faces, no eyes, no facial features"
)

# --------------------------------------------------------------------------
# MO TA TRONG TAM CANH — lay truc tiep tu Danh_Sach_Anh_Tap11.md (VI) va chuyen
# sang tieng Anh cho model. Moi nen co TICH TRUONG "completely blank and unmarked with
# no writing at all" cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    "tk11_closed_pink_door_abyss": (
        "a closed front door painted dusty faded rose pink, shut tight, a hairline crack running down "
        "its middle leaking an unnaturally deep pitch-black void behind it, cold street light raking "
        "across the paint, the stark contrast between the sugary sweet facade and the abyss of crime "
        "behind it, graphic novel noir. The door, the frame, the knob and the wall are completely blank "
        "and unmarked with no writing, no numbers, no house plate and no marks of any kind"
    ),
    "tk11_pink_house_57_bayview": (
        "a two-storey suburban house painted dusty faded rose pink standing on a quiet lakeside street "
        "in a small Ontario town in the early 1990s, clipped lawn, mature maples, gentle morning haze "
        "over the water, an ordinary dream home now seen with dread, graphic novel noir. The house walls, "
        "the shutters, the driveway, the porch and the mailbox are completely blank and unmarked with no "
        "writing, no numbers, no address plate and no marks of any kind"
    ),
    "tk11_paul_bernardo_dashing_car": (
        "the complete dark silhouette of a polished gentleman in a tailored business suit standing beside "
        "a gleaming convertible sports car on a suburban drive at night, cold street lamp light raking "
        "across the long hood, respectable suburbia with something predatory underneath, graphic novel "
        "noir. The figure is a complete dark silhouette with no facial features visible, and the car "
        "bodywork, the wheel and the licence plate are completely blank and unmarked with no writing, no "
        "letters and no numbers of any kind"
    ),
    "tk11_karla_veterinary_clinic": (
        "the complete dark silhouette of a young woman in a crisp white blouse standing in a small "
        "veterinary clinic room beside a large window flooded with warm morning light, a stainless steel "
        "examination table and glass cabinets behind her, angelic brightness hiding a monster, graphic "
        "novel noir. The figure is a complete dark silhouette with no facial features visible, and the "
        "cabinets, the instruments, the table and the walls are completely blank and unmarked with no "
        "writing, no labels and no marks of any kind"
    ),
    "tk11_suburban_admiration_facade": (
        "a peaceful middle-class lakeside suburb in Ontario in the early 1990s, long rows of maple trees "
        "casting striped shadows across an asphalt street, tidy houses with warm lit windows, the "
        "reverent admiring gaze of the neighbourhood, a whole community blinded by adoration, graphic "
        "novel noir. The houses, the mailboxes, the cars and the street signs are completely blank and "
        "unmarked with no writing, no numbers and no marks of any kind"
    ),
    "tk11_expert_desk_lamp": (
        "a sparse expert's desk in a dark consultation room lit only by a single conical desk lamp, a "
        "closed thick case file lying flat on the wood and a few chess pieces standing motionless beside "
        "it, the clinical calm of psychological analysis, graphic novel noir. The case file cover, the "
        "desk surface and the chess pieces are completely blank and unmarked with no writing, no titles "
        "and no numbers of any kind"
    ),
    "tk11_pink_house_winter_dusk": (
        "the same dusty rose pink suburban house seen in a bleak winter dusk, every window dark and "
        "shuttered, bare branches, the first flakes of snow beginning to fall, the cheerful facade "
        "turning into something cold and sealed, graphic novel noir. The house walls, the shutters, the "
        "porch and the fence are completely blank and unmarked with no writing, no numbers and no marks "
        "of any kind"
    ),
    "tk11_amber_eyes_closing_dossier_bernardo": (
        "a solemn closing still life of a closed dark investigative dossier on an antique oak desk, a "
        "brass magnifying glass and a gold fountain pen resting beside it, a small amber owl eye emblem "
        "glowing warmly in the lamplight, a dignified farewell frame, graphic novel noir. The cover, the "
        "spine and every paper object are completely blank and unmarked with no writing at all: the cover "
        "is plain bare leather with no title, no lettering and no printed marks"
    ),
    "tk11_investigation_board_four_stages": (
        "an investigation pinboard in a dim police records room, four dark photographic prints pinned in "
        "a row and joined by taut red string connecting four stages of an escalating crime, the four "
        "rungs of a ladder of evil made physical, graphic novel noir. The photographs, the cork board, "
        "the string and the push pins carry no writing, no captions, no case numbers and no labels of "
        "any kind"
    ),
    "tk11_scarborough_night_street_lurking": (
        "a quiet suburban street in Scarborough at night, a receding row of sodium street lamps glowing "
        "amber through cold mist, parked cars standing motionless and empty, the first rung of a long "
        "solitary predation, graphic novel noir. The road, the cars, the lamps and the fences carry no "
        "writing, no signage and no numbers of any kind"
    ),
    "tk11_silent_christmas_tragedy": (
        "a dim and silent Christmas Eve living room, a small decorated tree fading into the shadows at "
        "the edge of the frame, a half decorated table and abandoned wrapping paper on the carpet, the "
        "suffocating silence after a fifteen year old girl's tragedy, graphic novel noir. The ornaments, "
        "the wrapping paper, the tree and the room carry no writing, no greetings and no marks of any kind"
    ),
    "tk11_christmas_1990_halothane_bottle": (
        "a forensic still life on a dining table in a modest Ontario home on Christmas Eve 1990, a small "
        "brown medical bottle standing beside a half filled wine glass and a folded paper napkin, a "
        "stolen anaesthetic rendered as an innocent household object, graphic novel noir. The bottle, the "
        "glass, the napkin and the table are completely blank and unmarked with no writing, no letters "
        "and no marks of any kind"
    ),
    "tk11_bayview_basement_concrete": (
        "a bare concrete basement beneath a suburban house, a small high window admitting one thin blade "
        "of cold daylight, a single folding metal chair standing alone on the cement floor, a cold "
        "airless room waiting for what happens inside it, graphic novel noir. The walls, the floor, the "
        "chair and the window frame are completely blank and unmarked with no writing, no numbers and "
        "no marks of any kind"
    ),
    "tk11_church_parking_lot_ambush": (
        "an empty church parking lot in a Canadian cathedral town on an April afternoon under steady "
        "cold rain, wet asphalt reflecting a grey sky, a lone woman's handbag dropped at the kerb where "
        "it fell, the ambush at the church car park, graphic novel noir. The handbag, the cars, the kerb "
        "and the church building are completely blank and unmarked with no writing, no plates, no "
        "signage and no numbers of any kind"
    ),
    "tk11_church_parking_daytime_abduction": (
        "the same church parking lot in broad flat grey daylight, rows of parked cars standing in near "
        "silence, long shadows falling across the empty asphalt, the audacity of a power that no longer "
        "fears discovery, graphic novel noir. The cars, the lampposts, the kerb and the church walls "
        "are completely blank and unmarked with no writing, no plates, no signage and no numbers of any "
        "kind"
    ),
    "tk11_coupled_shadows_mirror": (
        "two empty chairs facing each other in a dim room beneath a large wall mirror, the dark "
        "silhouettes of a couple reflected again and again in the glass, the identity of a killer pair "
        "mirrored into something that multiplies, graphic novel noir. The chairs, the mirror frame and "
        "the walls are completely blank and unmarked with no writing and no marks of any kind"
    ),
    "tk11_folie_a_deux_resonance": (
        "two symmetrical dark silhouettes facing each other inside a spiralling resonant chamber of "
        "concentric shadow rings, the visual signature of shared madness, an echo chamber of crime, "
        "graphic novel noir. Both figures are complete dark silhouettes with no facial features visible, "
        "and the walls carry no writing, no symbols and no marks of any kind"
    ),
    "tk11_destructive_flame_alliance": (
        "a black flame burning where two twisted fuse branches merge into one, the destructive alliance "
        "of two personalities erasing every boundary of conscience, symbolic dark noir illustration with "
        "heavy ink linework and deep void shadows. The flame and the fuse surfaces are completely blank "
        "and unmarked with no writing, no symbols and no marks of any kind"
    ),
    "tk11_obedient_accomplice_strings": (
        "a wooden artist's marionette lying on a dark floorboard, its limbs bound by many thin strings "
        "coiled around its whole body, the obedient accomplice pulled by invisible strings, graphic "
        "novel noir. The puppet, the strings and the floor are completely blank and unmarked with no "
        "writing, no labels and no marks of any kind"
    ),
    "tk11_featureless_peg_dolls": (
        "a row of identical featureless wooden peg dolls standing on a dark storage shelf, smooth blank "
        "heads without a single facial feature, one bare overhead bulb casting a hard pool of light, the "
        "complete objectification of human beings into toys, graphic novel noir. The dolls, the shelf and "
        "the bulb fixture are completely blank and unmarked with no writing, no labels and no marks of "
        "any kind"
    ),
    "tk11_covert_sociopath_profile": (
        "a dim forensic psychology room, a slate board carrying a simplified anatomical diagram of a "
        "human head in clean chalk lines with one region drawn as an empty hollow shape, the hidden "
        "architecture of a sociopath, graphic novel noir. The board is completely blank and unmarked with "
        "no writing, no words, no letters and no numbers whatsoever"
    ),
    "tk11_cracked_mirror_hallway": (
        "a narrow dim hallway inside a suburban house, a tall cracked mirror mounted on the wall, cold "
        "light leaking in from an open door behind, the first visible fracture inside the pink house, "
        "graphic novel noir. The mirror, the door frame and the walls are completely blank and unmarked "
        "with no writing and no marks of any kind"
    ),
    "tk11_flashlight_shattered_hallway": (
        "a heavy metal flashlight dropped on the wooden hallway floor amid the shattered fragments of a "
        "toppled wooden cabinet, a cone of cold light still burning across the debris, the first "
        "fracture in the perfect couple, graphic novel noir. The flashlight, the debris, the cabinet and "
        "the walls are completely blank and unmarked with no writing, no labels and no marks of any kind"
    ),
    "tk11_interrogation_bruised_facade": (
        "the complete dark silhouette of a woman bowed forward in a lawyer's office chair with a damp "
        "cloth pressed to her face, cold window light behind her, the carefully staged picture of a "
        "pitiful victim, graphic novel noir. The figure is a complete dark silhouette with no facial "
        "features visible, and the desk, the folders and the walls are completely blank and unmarked "
        "with no writing, no labels and no marks of any kind"
    ),
    "tk11_escape_to_parents_porch": (
        "a modest parents' home in a bitter winter night, a small suitcase left hastily on the front "
        "steps before the door, bare branches and a faint porch light, the moment a frightened woman "
        "breaks the chain, graphic novel noir. The suitcase, the house walls, the porch and the door "
        "are completely blank and unmarked with no writing, no numbers and no marks of any kind"
    ),
    "tk11_six_tapes_on_floor": (
        "six old video cassettes laid out in a straight row on a bare wooden floor, grey daylight "
        "entering from a window, the tapes that had been hidden in the ceiling, graphic novel noir. The "
        "cassettes, their shells, their spines and the floor are completely blank and unmarked with no "
        "writing, no labels, no numbers and no marks of any kind"
    ),
    "tk11_deal_with_the_devil_contract": (
        "a forensic close-up of a single sheet of paper lying on a dark wooden table with a fountain pen "
        "resting on top of it and a pair of reading glasses beside it, a bargain sealed in the spring of "
        "1993 that traded twelve years of a life for testimony, stark high contrast chiaroscuro, the "
        "deal with the devil, graphic novel noir. The sheet, the pen and the glasses are completely "
        "blank and unmarked with no writing at all: the paper carries no printed words, no clauses, no "
        "lines of text and no signature whatsoever"
    ),
    "tk11_dark_screening_room_projector": (
        "a dark screening room, a hard beam from an 8mm film projector cutting across the room, the "
        "silhouettes of investigators sitting motionless in rows before a blank glowing screen, the "
        "silence of a room horror struck, graphic novel noir. The projector, the reel and the screen are "
        "completely blank and unmarked with no writing, no numbers and no marks of any kind"
    ),
    "tk11_investigator_nausea_monitor": (
        "a view from behind the shoulder of a shaking investigator staring at a glowing CRT monitor in a "
        "dark room at night, cold blue light washing over the desk, the naked truth of what the tape "
        "shows, graphic novel noir. The monitor screen, the desk equipment and the wall are completely "
        "blank and unmarked with no writing, no labels and no marks of any kind"
    ),
    "tk11_equal_partner_in_cruelty": (
        "two identical chairs placed side by side at the same height in an evidence viewing room, the "
        "complete dark silhouettes of a man and a woman seated in them with equal posture, the disturbing "
        "partnership in cruelty, graphic novel noir. Both figures are complete dark silhouettes with no "
        "facial features visible, and the chairs, the desk and the walls are completely blank and "
        "unmarked with no writing and no marks of any kind"
    ),
    "tk11_mockery_of_justice_tears": (
        "a theatrical porcelain mask shattered on the edge of a witness stand in a dim courtroom, cold "
        "light raking across the broken pieces, the mockery of justice hidden behind courtroom tears, "
        "graphic novel noir. The mask fragments, the bench and the walls are completely blank and "
        "unmarked with no writing, no labels and no marks of any kind"
    ),
    "tk11_victim_playing_camouflage_mirror": (
        "a two sided mirror standing in a dark room, one half of the surface catching a single delicate "
        "tear, the other half catching the sharp silhouette of a predatory talon hiding behind a "
        "delicate mask, the strategy of playing the victim, graphic novel noir. The mirror frame and "
        "the surrounding wall are completely blank and unmarked with no writing, no symbols and no marks "
        "of any kind"
    ),
    "tk11_weaponized_victim_playing": (
        "a brass balance scale on a dark courtroom table tipped violently out of true, its pans weighted "
        "down by scattered glittering droplets catching the light, justice bent by manufactured tears, "
        "the peak of the victim playing tactic, graphic novel noir. The scale, the droplets, the pans "
        "and the table are completely blank and unmarked with no writing, no engravings, no labels and "
        "no marks of any kind"
    ),
    "tk11_fragile_beauty_manipulation": (
        "an immaculate dusty rose outfit hanging on a plain wooden hanger in a bare backstage room under "
        "a single harsh bare bulb, the perfect fragile beauty used as a weapon, graphic novel noir. The "
        "garment, the hanger, the bulb and the walls are completely blank and unmarked with no writing, "
        "no labels, no brand marks and no numbers of any kind"
    ),
    "tk11_courtroom_gavel_bench": (
        "a dark judge's bench in a Canadian courtroom, a wooden gavel resting beside a heavy round sound "
        "block, cold overhead light falling on an empty high backed chair, the weight of a life sentence "
        "being pronounced, graphic novel noir. The bench, the gavel, the sound block and the walls are "
        "completely blank and unmarked with no writing, no lettering, no insignia and no marks of any kind"
    ),
    "tk11_disguised_predator_scales": (
        "a brass balance scale on a dark table with a small delicate silhouette on one pan and a much "
        "larger predatory silhouette wearing a delicate mask on the other, the pan heavy with the truth, "
        "a harsh moral reckoning, graphic novel noir. Both silhouettes are complete dark shapes with no "
        "facial features visible, and the scale, the pans and the table are completely blank and "
        "unmarked with no writing, no engravings and no marks of any kind"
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
    """Anh nen 16:9 goc Tap 11 — khong con tren dia => sinh thuan."""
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
