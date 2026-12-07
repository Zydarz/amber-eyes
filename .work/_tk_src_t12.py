# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 12 ("Tham kich Jonestown") + mo ta canh.

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap12/KE_HOACH_CLIP_TAP12.md        (VI - ban chinh, moi 01/12/2026)
  02_SAN_XUAT/TIKTOK/Tap12_EN/KE_HOACH_CLIP_TAP12_EN.md  (EN)
  02_SAN_XUAT/TIKTOK/Tap12_JA/KE_HOACH_CLIP_TAP12_JA.md  (JA)
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap12/Danh_Sach_Anh_Tap12.md (mo ta canh 16:9 goc, 152 nen)
  => 6 clip (TK1..TK6) · 49 cau thoai · **24 nen duy nhat** (ma t12_*)
  => 24 ma t12_* IDENTICAL trong SPEC_AUDIO_CLIP_TAP12.json cua VI / EN / JA.

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t12_*.png (bo nen 16:9 goc cua Tap 12) KHONG con tren dia
  (assets/bg/ chi con tk01_* ... tk11_*, tk54_*, tkjh_*; khong co t12_*).
  => 24 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (tu 00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHop dung loi doc (ke hoach clip) + mo ta goc trong
        Danh_Sach_Anh_Tap12.md.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t12/tk12_<ten>.jpg -> assets/bg/tk12_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/  (ban QC cho nguoi dung)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk12_" + ten 16:9 bo "t12_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : gia dinh Cau vong & diem mu chinh tri ---
    ("tk12_racial_harmony_facade", "t12_racial_harmony_facade"),
    ("tk12_charity_soup_kitchen_bread", "t12_charity_soup_kitchen_bread"),
    ("tk12_city_hall_political_alliances", "t12_city_hall_political_alliances"),
    ("tk12_san_francisco_temple_expansion", "t12_san_francisco_temple_expansion"),
    ("tk12_iron_fist_behind_velvet_curtain", "t12_iron_fist_behind_velvet_curtain"),
    ("tk12_amber_eyes_closing_dossier", "t12_amber_eyes_closing_dossier"),
    # --- TK2 : thien duong rung sau hoa trai giam khong loi thoat ---
    ("tk12_property_surrender_passbooks", "t12_property_surrender_passbooks"),
    ("tk12_catharsis_session_interrogation", "t12_catharsis_session_interrogation"),
    ("tk12_utopian_promise_mirage", "t12_utopian_promise_mirage"),
    ("tk12_confiscated_passports_trunk", "t12_confiscated_passports_trunk"),
    ("tk12_equatorial_forced_labor_fields", "t12_equatorial_forced_labor_fields"),
    ("tk12_inescapable_labor_camp_cage", "t12_inescapable_labor_camp_cage"),
    # --- TK3 : bay tam ly Milgram ---
    ("tk12_unanswered_question_diorama", "t12_unanswered_question_diorama"),
    ("tk12_milgram_experiment_shock_generator", "t12_milgram_experiment_shock_generator"),
    ("tk12_closed_circle_of_stools", "t12_closed_circle_of_stools"),
    ("tk12_staircase_into_blackness", "t12_staircase_into_blackness"),
    # --- TK4 : tu duy tap the (groupthink) ---
    ("tk12_groupthink_hostile_mob_shadows", "t12_groupthink_hostile_mob_shadows"),
    ("tk12_cognitive_dissonance_scales", "t12_cognitive_dissonance_scales"),
    ("tk12_old_radio_receiver_dark", "t12_old_radio_receiver_dark"),
    # --- TK5 : cuon bang tu than Q 042 ---
    ("tk12_knife_attack_scuffle_pavilion", "t12_knife_attack_scuffle_pavilion"),
    ("tk12_raised_fist_behind_microphone", "t12_raised_fist_behind_microphone"),
    ("tk12_empty_microphone_after_crowd", "t12_empty_microphone_after_crowd"),
    # --- TK6 : tieng noi luong tri ---
    ("tk12_miller_silhouette_at_microphone", "t12_miller_silhouette_at_microphone"),
    ("tk12_brass_compass_on_bare_table", "t12_brass_compass_on_bare_table"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09/tk10/tk11 de dong bo phong cach toan kenh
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
# MO TA TRONG TAM CANH — lay truc tiep tu Danh_Sach_Anh_Tap12.md (VI) va chuyen
# sang tieng Anh cho model. Moi nen co TICH TRUONG "completely blank and unmarked with
# no writing at all" cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    "tk12_racial_harmony_facade": (
        "a crowded temple hall where the complete dark silhouettes of many clasped hands of different "
        "skin tones are raised together above the crowd, the early symbol of social progress of Peoples "
        "Temple, graphic novel noir. The hands and every figure are complete dark silhouettes with no "
        "facial features visible, and the walls, the floor and every surface are completely blank and "
        "unmarked with no writing, no signage and no marks of any kind"
    ),
    "tk12_charity_soup_kitchen_bread": (
        "a warm charity still life on a worn wooden table: a steaming tray of soup, sliced bread and a "
        "folded handout for the poor under a soft warm lamp, the charitable facade of a cult leader, "
        "graphic novel noir. The handout, the tray, the bowl, the bread and the table are completely "
        "blank and unmarked with no writing, no letters and no marks of any kind"
    ),
    "tk12_city_hall_political_alliances": (
        "the broad stone steps of a city hall with the complete dark silhouettes of suited politicians "
        "shaking hands, a civic chairmanship bought by a quiet handshake, graphic novel noir. The figures "
        "are complete dark silhouettes with no facial features visible, and the steps, the doors, the railings "
        "and the walls are completely blank and unmarked with no writing, no signage and no marks of any kind"
    ),
    "tk12_san_francisco_temple_expansion": (
        "a modest urban temple headquarters in San Francisco in the early 1970s, a long queue of people "
        "waiting on the foggy pavement, the ordinary crowd that made an empire look respectable, graphic "
        "novel noir. Every figure is a complete dark silhouette with no facial features visible, and the "
        "building, the windows, the pavement and the walls are completely blank and unmarked with no "
        "writing, no signage and no marks of any kind"
    ),
    "tk12_iron_fist_behind_velvet_curtain": (
        "a heavy velvet curtain slightly pulled aside in a dim temple hall, revealing a length of heavy "
        "chain and the shadow of a leather whip in the dark corner behind it, a totalitarian empire hidden "
        "behind the charitable facade, graphic novel noir. The curtain, the chain, the walls and the floor "
        "are completely blank and unmarked with no writing, no signage and no marks of any kind"
    ),
    "tk12_amber_eyes_closing_dossier": (
        "a solemn closing still life of a closed dark investigative dossier on an antique oak desk, a brass "
        "magnifying glass and a gold fountain pen resting beside it, a small amber owl eye emblem glowing "
        "warmly in the lamplight, a dignified farewell frame, graphic novel noir. The cover, the spine and "
        "every paper object are completely blank and unmarked with no writing at all: the cover is plain "
        "bare leather with no title, no lettering and no printed marks"
    ),
    "tk12_property_surrender_passbooks": (
        "a stack of bank savings passbooks, a house deed and sealed social benefit envelopes confiscated "
        "onto a black wooden table, everything surrendered to the cult, graphic novel noir. The passbooks, "
        "the deed, the envelopes and the table are completely blank and unmarked with no writing, no "
        "numbers and no marks of any kind"
    ),
    "tk12_catharsis_session_interrogation": (
        "a suffocating catharsis session under a single bare hanging bulb, one complete dark silhouette "
        "kneeling in the middle of a tight ring of shadowed figures accusing and abusing, the collective "
        "breaking of a person, graphic novel noir. The kneeling figure and the surrounding figures are "
        "complete dark silhouettes with no facial features visible, and the walls, the floor and the bulb "
        "fixture are completely blank and unmarked with no writing and no marks of any kind"
    ),
    "tk12_utopian_promise_mirage": (
        "a hazy mirage of a promised land of bright green meadows and fruit trees, soft and unreal like a "
        "painted paradise standing in stark contrast to the dark jungle behind it, the promise that sold a "
        "whole world, graphic novel noir. The meadow, the trees, the flowers and the horizon are completely "
        "blank and unmarked with no writing and no marks of any kind"
    ),
    "tk12_confiscated_passports_trunk": (
        "an old metal trunk locked tight on a concrete floor, its lid cracked open just enough to show a "
        "heap of passports and small wallets taken from the followers at the gate, graphic novel noir. The "
        "passports, the wallets, the trunk and the floor are completely blank and unmarked with no writing, "
        "no letters and no numbers of any kind"
    ),
    "tk12_equatorial_forced_labor_fields": (
        "the complete dark silhouettes of workers bent double swinging hoes across a red laterite field "
        "under harsh equatorial sun, eleven hours of forced labour a day, graphic novel noir. The figures "
        "are complete dark silhouettes with no facial features visible, and the ground, the tools and the "
        "horizon carry no writing, no labels and no marks of any kind"
    ),
    "tk12_inescapable_labor_camp_cage": (
        "a muddy jungle footpath fenced in with tight coils of barbed wire and sharpened thorn branches on "
        "both sides, a cage for strangers with no way out, graphic novel noir. The wire, the branches, the "
        "path and the surrounding wall of vegetation are completely blank and unmarked with no writing and "
        "no marks of any kind"
    ),
    "tk12_unanswered_question_diorama": (
        "an abstract diorama of a black wall and a hundred small wooden figures with their strings cut "
        "through, the great unanswered question of humanity, graphic novel noir. The wooden figures, the "
        "strings and the wall are completely blank and unmarked with no writing, no letters and no marks of "
        "any kind"
    ),
    "tk12_milgram_experiment_shock_generator": (
        "a bare laboratory wall with a row of plain metal toggle switches and a heavy electrical control box "
        "mounted on it, the apparatus of an obedience experiment, an escalation of commitment machine, "
        "graphic novel noir. The control box, the switches, the panel and the wall are completely blank and "
        "unmarked with no writing, no numbers, no labels and no symbols of any kind"
    ),
    "tk12_closed_circle_of_stools": (
        "a closed circle of identical low wooden stools around a circle drawn in ash on a bare concrete "
        "floor, the outside world empty and cold, the seats of the obedient, graphic novel noir. The "
        "stools, the ash circle, the floor and the walls are completely blank and unmarked with no "
        "writing, no numbers and no marks of any kind"
    ),
    "tk12_staircase_into_blackness": (
        "a narrow wooden staircase spiralling down into absolute blackness beneath a jungle hut, one weak "
        "bulb burning at the very top, the descent of lost autonomy, graphic novel noir. The stairs, the "
        "railing, the hut walls and the bulb are completely blank and unmarked with no writing and no marks "
        "of any kind"
    ),
    "tk12_groupthink_hostile_mob_shadows": (
        "a hostile ring of complete dark silhouettes pressing inward with arms raised, shouting down the "
        "single voice of reason, the cruelty of groupthink, graphic novel noir. Every figure is a complete "
        "dark silhouette with no facial features visible, and the walls, the floor and every surface are "
        "completely blank and unmarked with no writing and no marks of any kind"
    ),
    "tk12_cognitive_dissonance_scales": (
        "a brass balance scale tipped violently out of true on a dark desk, one pan holding a cold fact "
        "and the other holding a heavy sunk cost, cognitive dissonance made physical, graphic novel noir. "
        "The scale, the pans and the desk are completely blank and unmarked with no writing, no engravings, "
        "no labels and no marks of any kind"
    ),
    "tk12_old_radio_receiver_dark": (
        "an old valve radio receiver sitting on a wooden table in a dark corridor, its dial face faintly "
        "glowing, a voice coming from the other side of a wall, graphic novel noir. The radio, the dial, "
        "the speaker grille, the table and the corridor walls are completely blank and unmarked with no "
        "writing, no numbers, no station names and no marks of any kind"
    ),
    "tk12_knife_attack_scuffle_pavilion": (
        "the complete dark silhouette of a man lunging forward with a knife being held back by the "
        "intertwined arms of lawyers and witnesses in the central pavilion, a struggle frozen at its "
        "turning point, graphic novel noir. All figures are complete dark silhouettes with no facial "
        "features visible and no blood, no injury and no weapon in contact with any body, and the "
        "pavilion, the floor and the walls are completely blank and unmarked with no writing and no marks "
        "of any kind"
    ),
    "tk12_raised_fist_behind_microphone": (
        "the shadow of a clenched fist raised high behind the leg of a microphone stand on a podium, a crowd "
        "of dark heads below, the raised command of a mass gathering, graphic novel noir. The fist, the "
        "microphone, the podium and the crowd are complete dark silhouettes with no facial features "
        "visible, and the podium, the walls and the floor are completely blank and unmarked with no "
        "writing and no marks of any kind"
    ),
    "tk12_empty_microphone_after_crowd": (
        "an empty microphone still standing on its tripod in a hall that has suddenly gone silent, one "
        "chair knocked over at an angle, cold light falling sideways, the silence that follows the crowd, "
        "graphic novel noir. The microphone, the chair, the stand and the walls are completely blank and "
        "unmarked with no writing, no numbers and no marks of any kind"
    ),
    "tk12_miller_silhouette_at_microphone": (
        "the complete dark silhouette of an older woman standing at a microphone on a raised platform among "
        "a dark crowd, backlit by a hard beam from behind, the lone voice of conscience, graphic novel "
        "noir. The figure is a complete dark silhouette with no facial features visible, and the "
        "microphone, the platform and the walls are completely blank and unmarked with no writing and no "
        "marks of any kind"
    ),
    "tk12_brass_compass_on_bare_table": (
        "an old brass compass lying open on a bare wooden table in a cold shaft of light, nothing around it "
        "but darkness, the compass of moral conscience, graphic novel noir. The compass, the dial, the table "
        "and the walls are completely blank and unmarked with no writing, no letters, no numbers and no "
        "engraved marks of any kind"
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
    """Anh nen 16:9 goc Tap 12 — khong con tren dia => sinh thuan."""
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
