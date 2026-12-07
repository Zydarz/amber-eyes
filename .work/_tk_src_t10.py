# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 10 + mo ta canh.

Nguon su that: 02_SAN_XUAT/TIKTOK/Tap10/KE_HOACH_CLIP_TAP10.md (+ _EN, + _JA)
  6 clip (TK1..TK6) · 49 cau thoai · 28 nen duy nhat (ma t10_*) · DUNG CHUNG ca 3 ngon ngu VI/EN/JA.
  (Da doi chieu: 28 ma t10_* trong SPEC_AUDIO_CLIP_TAP10.json cua VI/EN/JA — 3 bo IDENTICAL.)

ANH THAM CHIEU 16:9: KHONG CO.
  Anh nen 16:9 goc cua Tap 10 (assets/bg/t10_*.png, 71 anh) DA BI XOA KHI O DIA
  (provenance.json van ghi 71 dong ngay 2026-11-14, nhung file khong con tren dia;
  `git ls-files` khong co; `assets/bg/` khong ton tai; 90_LUU_TRU/ khong co).
  => 28 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax, KHONG dung anh tham chieu.
  Van phai giu dung chu de + bang mau + net muc cua tap qua PROMPT 4 TANG (H21).

QUY TAC:
  H21 — prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 — nen SACH CHU 100%: cam chu, nhan, giay to, manh hinh phai trong.
         Theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §6.1: BO thong tin chu khoi prompt +
         MO TA BE MAT TRONG ("completely blank and unmarked with no writing at all").
  H19 — nen phai co NOI DUNG CANH khop loi — khong duoc la nen truu tuong.
  V5  — nguoi that chi hien dang bong, mat chim hoan toan.
  V9  — khong bạo lực/tinh duc; the hien qua goc do tinh vat + ky thuat hinh su.
         (TK2.01#1 "hộp đội đầu 9kg" và TK1.01#5 "dao" — mo ta tinh vat ky thuat,
          KHONG mô ta hành vi xâm hại.)

Xuat goc: .work/tk_img_raw_t10/tk10_<ten>.jpg -> assets/bg/tk10_<ten>.png (1080x1920)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk10_" + ten 16:9 bo "t10_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : cam bay xe van gia dinh ---
    ("tk10_blue_dodge_van_approaching", "t10_blue_dodge_van_approaching"),
    ("tk10_innocent_family_facade", "t10_innocent_family_facade"),
    ("tk10_stepping_into_abyss_trap", "t10_stepping_into_abyss_trap"),
    ("tk10_knife_shadow_ambush", "t10_knife_shadow_ambush"),
    ("tk10_isolated_red_bluff_cabin", "t10_isolated_red_bluff_cabin"),
    # --- TK2 : hop cach am 9kg & gầm giường ---
    ("tk10_soundproof_headbox_forensic", "t10_soundproof_headbox_forensic"),
    ("tk10_wooden_box_under_bed_shadow", "t10_wooden_box_under_bed_shadow"),
    ("tk10_coffin_box_claustrophobia", "t10_coffin_box_claustrophobia"),
    ("tk10_waterbed_crushing_weight", "t10_waterbed_crushing_weight"),
    # --- TK3 : bong ma 'The Company' & hop dong no le ---
    ("tk10_the_company_shadow_syndicate", "t10_the_company_shadow_syndicate"),
    ("tk10_family_home_under_surveillance", "t10_family_home_under_surveillance"),
    ("tk10_written_slave_contract_quill", "t10_written_slave_contract_quill"),
    ("tk10_darkness_as_false_shelter", "t10_darkness_as_false_shelter"),
    # --- TK4 : nghich ly canh cua mo toang & bat luc tap nhiem ---
    ("tk10_open_door_paradox_dilemma", "t10_open_door_paradox_dilemma"),
    ("tk10_packed_suitcase_return_car", "t10_packed_suitcase_return_car"),
    ("tk10_martin_seligman_learned_helplessness", "t10_martin_seligman_learned_helplessness"),
    ("tk10_open_cage_motionless_silhouette", "t10_open_cage_motionless_silhouette"),
    ("tk10_window_sniper_paranoia_shadow", "t10_window_sniper_paranoia_shadow"),
    ("tk10_trauma_bonding_bread_and_whip", "t10_trauma_bonding_bread_and_whip"),
    ("tk10_invisible_timber_prison_mind", "t10_invisible_timber_prison_mind"),
    # --- TK5 : bay nam lam dong pham & giot nuoc tran ly ---
    ("tk10_janice_hooker_moral_turmoil", "t10_janice_hooker_moral_turmoil"),
    ("tk10_second_victim_shadow_threat", "t10_second_victim_shadow_threat"),
    ("tk10_church_pastor_confession_shadow", "t10_church_pastor_confession_shadow"),
    ("tk10_seventh_year_toddler_toys_shadow", "t10_seventh_year_toddler_toys_shadow"),
    # --- TK6 : loi thu nhan pha tan xieng xich tam tri ---
    ("tk10_truth_revealed_shattered_phantom", "t10_truth_revealed_shattered_phantom"),
    ("tk10_breaking_invisible_chains_dawn", "t10_breaking_invisible_chains_dawn"),
    ("tk10_fbi_academy_profiling_archive", "t10_fbi_academy_profiling_archive"),
    ("tk10_amber_eyes_closing_dossier_colleen", "t10_amber_eyes_closing_dossier_colleen"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09 (dung san Tap 08/09 TikTok)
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
# MO TA TRONG TAM CANH.
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# Moi nen boi canh PHAI Khop noi dung cau thoai trong KE_HOACH_CLIP_TAP10.md (H19).
# --------------------------------------------------------------------------
SCENE = {
    "tk10_blue_dodge_van_approaching": (
        "the exterior of a vintage 1970s deep blue Dodge van easing onto the gravel shoulder of an empty "
        "rural highway at golden amber late afternoon, dust swirling in the low backlight, a long shadow "
        "stretching toward the viewer, a perfectly ordinary family vehicle that hides something sinister. "
        "The vehicle bodywork, the licence plate and the tailgate are completely blank and unmarked with "
        "no writing, no letters and no numbers of any kind"
    ),
    "tk10_innocent_family_facade": (
        "the view through the dusty windshield of the parked van into the passenger side, the complete "
        "dark silhouette of a young mother cradling a small bundled infant in her arms beside the "
        "silhouette of a driver in profile, the deceptive facade of pure domestic warmth covering a "
        "monster, heavy black ink contours and deep chiaroscuro. The windshield glass, the dashboard and "
        "the vanity mirror are completely blank and unmarked with no writing, no stickers and no numbers"
    ),
    "tk10_stepping_into_abyss_trap": (
        "a tense low-angle close-up of a traveler's sneaker stepping onto the running board of the open "
        "van sliding door, the deep pitch-black interior of the cabin yawning like an abyss, harsh "
        "sunlight cutting across the door frame, the instant of no return, dark graphic novel "
        "illustration. The shoe, the door frame and the van body carry no writing, no logos and no "
        "markings of any kind"
    ),
    "tk10_knife_shadow_ambush": (
        "a stark high-contrast chiaroscuro silhouette composition inside the cramped darkened cabin of "
        "the van, a cold glint along the edge of a hunting knife held by a complete black silhouetted "
        "hand, coils of rope on the seat, strictly no blood, no gore and no injury of any kind, pure "
        "psychological menace, graphic novel noir. The knife handle, the van dashboard and the seat fabric "
        "are completely blank and unmarked with no writing and no brand marks"
    ),
    "tk10_isolated_red_bluff_cabin": (
        "a nocturnal establishing view of a secluded single-storey timber cabin deep in the dense pine "
        "woods of Red Bluff California at three in the morning, a single faint yellow light glowing from "
        "a low crawlspace window, pale moonlight filtering through thick pine boughs, cold fog pooling on "
        "the ground, chilling quiet dread. The cabin walls, the window frame and the roof carry no "
        "writing, no signs and no address plate of any kind"
    ),
    "tk10_soundproof_headbox_forensic": (
        "a forensic still life of a handmade wooden headbox constructed from heavy reinforced plywood "
        "lined with dark acoustic foam, small precision ventilation holes drilled along one side, a heavy "
        "iron sliding latch on the front edge, resting on a bare evidence table under a harsh circular "
        "spotlight, graphic novel noir ink art. The plywood panels, the foam lining, the iron hardware and "
        "the table surface are completely blank and unmarked with no writing, no labels and no symbols"
    ),
    "tk10_wooden_box_under_bed_shadow": (
        "a dark chiaroscuro interior of a bedroom floor in deep shadow, the heavy frame of a large bulky "
        "waterbed looming overhead, beneath it a narrow coffin-like wooden box with a heavy iron sliding "
        "latch firmly shut, a pitch-black abyss of trapped space, poignant psychological horror. The box "
        "panels, the latch and the bed frame are completely blank and unmarked with no writing, no "
        "numbers and no markings of any kind"
    ),
    "tk10_coffin_box_claustrophobia": (
        "an intensely claustrophobic subjective view from inside the pitch-black wooden box measuring "
        "under two meters in length, absolute sensory darkness broken only by a microscopic hairline slit "
        "of cold light along the wooden seam, fine dust floating in the void, the loss of all sense of "
        "direction and of time, dark graphic noir. The inner plank surfaces are completely blank and "
        "unmarked with no writing, no knots and no marks of any kind"
    ),
    "tk10_waterbed_crushing_weight": (
        "a low-angle dramatic shot showing the oppressive massive wooden frame of a 1970s waterbed "
        "looming directly over the wooden box on the carpeted floor, the visual metaphor of an "
        "insurmountable crushing weight, deep ink black shadows and a somber palette. The bed frame, the "
        "box and the mattress fabric are completely blank and unmarked with no writing, no labels and no "
        "marks of any kind"
    ),
    "tk10_the_company_shadow_syndicate": (
        "an ominous cinematic noir visualization of a fabricated criminal syndicate, an eerie row of "
        "shadowy figures in trench coats and fedoras lurking under misty streetlights, faint overlapping "
        "arcs of invisible surveillance linking them into a web of paranoia, psychological dread. Every "
        "figure is a complete dark silhouette with no facial features visible, and the street, the "
        "lampposts and the pavement carry no writing, no signage and no numbers of any kind"
    ),
    "tk10_family_home_under_surveillance": (
        "a chilling nocturnal view of a peaceful suburban house seen through the soft circular vignette "
        "of a long surveillance lens, a parked car shadowed across the dark street, the fabricated threat "
        "of ruthless retaliation hanging in the fog. The house, the fence, the car and the street carry no "
        "writing, no house numbers, no plates and no signage of any kind"
    ),
    "tk10_written_slave_contract_quill": (
        "a forensic close-up of a single aged yellow sheet of paper lying on a dark wooden desk with a "
        "dark red wax seal pressed into one corner and an antique fountain pen resting beside it, a "
        "vintage typewriter blurred in the background, stark high-contrast chiaroscuro, the symbolic "
        "death of human rights. The sheet, the wax, the pen and the typewriter are completely blank and "
        "unmarked with no writing at all: the paper carries no printed words, no clauses, no lines of "
        "text and no signature whatsoever"
    ),
    "tk10_darkness_as_false_shelter": (
        "a deep psychological silhouette view looking out from inside the wooden box toward a cracked "
        "open door, the world beyond rendered as threatening shadowy forms, the twisted cognition in "
        "which captivity becomes false sanctuary for the family, noir art. The person inside is a "
        "complete dark silhouette with no facial features visible, and the box and the door frame carry "
        "no writing and no marks of any kind"
    ),
    "tk10_open_door_paradox_dilemma": (
        "a powerful philosophical metaphor, a heavy timber door standing wide open toward an expanse of "
        "sunlit golden fields, yet a solitary human silhouette remains immobilized just inside the dark "
        "threshold, questioning the psychological mechanism of confinement, stark noir ink linework. The "
        "silhouette is completely dark with no facial features visible, and the door, the wall and the "
        "handle carry no writing, no numbers and no marks of any kind"
    ),
    "tk10_packed_suitcase_return_car": (
        "a melancholic twilight street shot, a small leather suitcase being closed into the open trunk "
        "of a parked car, a lone figure stepping into the passenger seat to return to the captor's cabin, "
        "long headlights sweeping the empty asphalt, quiet tragic surrender. The suitcase, the car body "
        "and the licence plate are completely blank and unmarked with no writing, no letters and no "
        "numbers of any kind"
    ),
    "tk10_martin_seligman_learned_helplessness": (
        "an academic noir illustration of psychological research laboratory diagrams, a dark slate board "
        "carrying stylized geometric arrows and a descending stepped curve drawn in crisp white chalk "
        "lines, the mechanism of learned helplessness, a dim overhead spotlight, clean stark linework with "
        "faint amber chalk accents. The board is completely blank and unmarked with no writing, no words, "
        "no letters and no numbers whatsoever"
    ),
    "tk10_open_cage_motionless_silhouette": (
        "a poignant visual allegory of an ornate iron birdcage with its door swung wide open, inside a "
        "small bird silhouette sits motionless on its perch having unlearned the will to fly, a raking "
        "spotlight on the empty bars, dark graphic novel art. The cage bars, the door and the perch carry "
        "no writing, no numbers and no ornament of any kind"
    ),
    "tk10_window_sniper_paranoia_shadow": (
        "a psychological terror view through lace curtains toward dark nocturnal trees outside, faint "
        "phantom shadows of unseen watchers aiming at the house, invisible chains forged of protective "
        "love for the parents holding the captive captive, deep chiaroscuro noir. Every figure is a "
        "complete dark silhouette with no facial features visible, and the curtains, the window frame and "
        "the walls carry no writing and no marks of any kind"
    ),
    "tk10_trauma_bonding_bread_and_whip": (
        "a symbolic chiaroscuro still life of trauma bonding, one open hand offering a small crust of "
        "bread and a cup of water bathed in gentle amber light, placed directly beside cold iron shackles "
        "lying in deep shadow, the predatory arithmetic of intermittent reinforcement, graphic novel noir. "
        "The bread, the cup and the shackles are completely blank and unmarked with no writing, no labels "
        "and no marks of any kind, and the hand shows no face and no fingers in detail"
    ),
    "tk10_invisible_timber_prison_mind": (
        "an abstract psychological noir illustration of a human mind enclosed within towering "
        "metaphysical wooden planks and interlocking invisible iron chains, a tiny spark of distant "
        "starlight piercing the gloom from above, the question of redemption. The central figure is a "
        "complete dark silhouette with no facial features visible, and the planks and chains carry no "
        "writing, no runes and no marks of any kind"
    ),
    "tk10_janice_hooker_moral_turmoil": (
        "a haunting nocturnal kitchen interior, the complete dark silhouette of a woman standing by the "
        "window clutching her temples, through an open doorway two small sleeping children in cribs are "
        "visible, the crushing moral torment of an accomplice approaching her breaking point, noir ink "
        "style. Every figure is a complete dark silhouette with no facial features visible, and the "
        "kitchen surfaces carry no writing, no labels and no marks of any kind"
    ),
    "tk10_second_victim_shadow_threat": (
        "a foreboding hallway shot in high contrast, two empty wire coat hangers hanging against a "
        "cracked wooden wall, a single harsh bulb swinging slightly overhead, the visual metaphor for the "
        "horrifying demand to take a second victim, triggering a rebellion, graphic novel noir. The wall, "
        "the hangers and the door carry no writing, no lettering and no marks of any kind"
    ),
    "tk10_church_pastor_confession_shadow": (
        "a solemn interior of a modest rural wooden church, muted shafts of colored sunlight streaming "
        "through stained glass onto the silhouette of a woman kneeling in prayer before a compassionate "
        "standing pastor silhouette, moral awakening and the decision to end the suffering, warm dusty air "
        "and heavy ink linework. Both figures are complete dark silhouettes with no facial features "
        "visible, and the pews, the altar and the window carry no writing and no marks of any kind"
    ),
    "tk10_seventh_year_toddler_toys_shadow": (
        "the interior of the Red Bluff cabin living room in 1984, a vintage wooden rocking horse and "
        "scattered toddler toys lying on the rug, sunlight creeping under the heavy bedroom door, the "
        "first hairline cracks appearing in a seven-year domestic fortress, graphic novel noir. The "
        "toys, the rocking horse, the rug and the door carry no writing, no lettering and no marks of any "
        "kind"
    ),
    "tk10_truth_revealed_shattered_phantom": (
        "a powerful surreal visual of a cracked hand mirror shattering into pieces on a dark floor, a "
        "pale dissolving phantom of smoke and cold light where the name used to be, the realization of the "
        "grand lie and tears breaking through a captive's trance, graphic novel noir. The mirror shards "
        "and the floor carry no writing, no letters and no marks of any kind"
    ),
    "tk10_breaking_invisible_chains_dawn": (
        "a panoramic cinematic shot of silhouetted open hands releasing splintered wooden box planks into "
        "the wind, soaring across an immense golden sunrise sky over a distant horizon, absolute spiritual "
        "freedom, a high-contrast emotional climax, graphic novel noir. The hands are complete dark "
        "silhouettes with no facial features visible, and the planks carry no writing, no marks and no "
        "symbols of any kind"
    ),
    "tk10_fbi_academy_profiling_archive": (
        "an authoritative archive view of an FBI academy behavioral science library, rows of dark green "
        "file boxes on steel shelving, a thick study binder resting on a reading table beside a closed "
        "laptop, somber documentary noir. The boxes, the binder and the shelf labels are completely blank "
        "and unmarked with no writing at all: no titles, no case numbers, no labels and no printed marks "
        "whatsoever"
    ),
    "tk10_amber_eyes_closing_dossier_colleen": (
        "a close-up still life of a dark leather investigative dossier closing solemnly on an antique oak "
        "desk, a brass magnifying glass and a gold fountain pen resting beside it, a small amber owl eye "
        "emblem glowing warmly in the lamplight, a dignified closing frame, graphic novel noir perfection. "
        "The cover, the spine and every paper object are completely blank and unmarked with no writing at "
        "all: the cover is plain bare leather with no title, no lettering and no printed marks, and no "
        "paper carries any characters whatsoever"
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
    """Anh nen 16:9 goc Tap 10 — da bi xoa khoi dia (xem module docstring)."""
    return [(n, r) for n, r in PAIRS if not os.path.exists(src_path(r))]


if __name__ == "__main__":
    print("so nen can sinh:", len(PAIRS))
    names = [n for n, _ in PAIRS]
    dup = {n for n in names if names.count(n) > 1}
    print("trung ten:", dup if dup else "khong co")
    miss_scene = [n for n in names if not SCENE.get(n)]
    print("thieu mo ta canh:", miss_scene if miss_scene else "khong co")
    print("anh tham chieu 16:9 con tren dia:", 0, "/", len(PAIRS), "(da bi xoa -> sinh thuan)")
    for n, r in PAIRS:
        print("  %-46s <- %s" % (n, r))
