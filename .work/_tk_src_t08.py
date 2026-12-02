# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 5 clip TikTok Tap 08 (bản 2 — 01/12/2026) + nguon 16:9 goc.

Nguon su that: 02_SAN_XUAT/TIKTOK/Tap08/KE_HOACH_CLIP_TAP08.md (bản 2, viết lại)
  50 shot · 27 nen duy nhat (ma t8_*) · dung chung cho ca 3 ngon ngu (VI/EN/JA).
  -> H22: 0 nen > 3 shot / 30 s trong MOT clip (moi clip la 1 video rieng).

AI-that: dung anh nen 16:9 goc cua Tap 08 (assets/bg/_raw/t8_*) lam ANH THAM CHIEU cho
MiniMax 9:16 (area 2K) -> giu dung chu de + bang mau + net muc cua tap
(dong phong cach graphic novel noir / game cinematic noir).

QUY TAC H21 (prompt 4 tang): Style Prefix + Boi canh + Mood tam ly hoc + Negative.
QUY TAC H26: anh nen SACH CHU 100% — cam chu, nhan, giay to, manh hinh phai trong.
QUY TAC H19: nen phai co NOI DUNG CANH khop loi — khong duoc la nen truu tuong.
QUY TAC H1/V5: nguoi that chi hien dang bong, mat chim hoan toan.

Xuat goc: .work/tk_img_raw_t08/tk08_<ten>.jpg  ->  assets/bg/tk08_<ten>.png (1080x1920)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"
RAW = os.path.join(ROOT, "assets", "bg", "_raw")

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten file nguon 16:9 trong assets/bg/_raw)
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : toi pham khong cham tay + su that rong ---
    ("tk08_todai_red_gate_shadow", "t8_todai_red_gate_shadow.jpg"),
    ("tk08_asahara_shadow_profile", "t8_asahara_shadow_profile.jpg"),
    ("tk08_dossier_elite_scientists", "t8_dossier_elite_scientists.jpg"),
    ("tk08_cardiac_surgery_theatre", "t8_cardiac_surgery_theatre.jpg"),
    ("tk08_tokyo_stock_crash_1990", "t8_tokyo_stock_crash_1990.jpg"),
    ("tk08_moral_rationalization_books", "t8_moral_rationalization_books.jpg"),
    ("tk08_fragile_boundary_mirror", "t8_fragile_boundary_mirror.jpg"),
    ("tk08_intellectual_hubris_chess", "t8_intellectual_hubris_chess.jpg"),
    ("tk08_tokyo_dawn_restored_peace", "t8_tokyo_dawn_restored_peace.jpg"),
    # --- TK2 : cong nghe tay nao ---
    ("tk08_concrete_cell_isolation", "t8_concrete_cell_isolation.jpg"),
    ("tk08_frontal_lobe_brain_scan", "t8_frontal_lobe_brain_scan.jpg"),
    ("tk08_hidden_ceiling_hideout", "t8_hidden_ceiling_hideout.png"),
    ("tk08_psi_headgear_electrodes", "t8_psi_headgear_electrodes.png"),
    ("tk08_hallucinogen_ritual_hall", "t8_hallucinogen_ritual_hall.jpg"),
    # --- TK3 : bop meo khai niem Poa ---
    ("tk08_poa_twisted_doctrine", "t8_poa_twisted_doctrine.jpg"),
    ("tk08_buddhist_mandala_distortion", "t8_buddhist_mandala_distortion.jpg"),
    ("tk08_broken_hippocratic_oath", "t8_broken_hippocratic_oath.jpg"),
    ("tk08_apocalypse_prophecy_scroll", "t8_apocalypse_prophecy_scroll.jpg"),
    ("tk08_weapons_of_mass_destruction", "t8_weapons_of_mass_destruction.jpg"),
    ("tk08_devotion_altar_kneeling", "t8_devotion_altar_kneeling.jpg"),
    # --- TK4 : nuoc mat danh y + dang cuu the trong hoc tran ---
    ("tk08_dr_hayashi_umbrella_subway", "t8_dr_hayashi_umbrella_subway.jpg"),
    ("tk08_grand_courtroom_proceedings", "t8_grand_courtroom_proceedings.jpg"),
    ("tk08_tokyo_court_witness_stand", "t8_tokyo_court_witness_stand.jpg"),
    ("tk08_tokyo_court_gavel_strike", "t8_tokyo_court_gavel_strike.png"),
    # --- TK5 : sup do cua dang cuu the + 13 ban an tu hinh ---
    ("tk08_thirteen_death_verdicts", "t8_thirteen_death_verdicts.jpg"),
    ("tk08_iron_gate_closing", "t8_iron_gate_closing.jpg"),
    ("tk08_matsumoto_court_dossier", "t8_matsumoto_court_dossier.jpg"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk01..tk07 da xuat ban
# "Picture 1" = anh nen 16:9 goc cua Tap 08 (anh tham chieu).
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

# Mo ta trong tam canh (giup model giu dung chu de cua anh 16:9 goc)
SCENE = {
    "tk08_todai_red_gate_shadow": (
        "the imposing crimson wooden gate of a Japanese university standing under cold driving rain at "
        "twilight, aged red pillars and tiled eaves glistening with water, bare elm branches, wet black "
        "pavement reflecting the red gate, the lonely gate of an elite institution about to close its doors"
    ),
    "tk08_asahara_shadow_profile": (
        "a bearded man seated in full lotus meditation posture in an almost pitch-black room, his entire "
        "face swallowed by shadow, only the outline of his tangled hair and shoulders rimmed by a single "
        "dim amber candle, complete self-absorption in absolute darkness"
    ),
    "tk08_dossier_elite_scientists": (
        "a thick closed leather case file folder lying on a dark oak desk surrounded by stacked "
        "university yearbooks and chemistry research journals, a warm banker lamp casting a hard circle "
        "of light across the desk, the careers of a group of brilliant scientists about to be opened. "
        "Every visible surface is completely blank and unmarked with no writing at all: the folder "
        "cover and the book spines are plain bare material and no paper carries any marks, symbols or "
        "characters whatsoever"
    ),
    "tk08_cardiac_surgery_theatre": (
        "a state of the art cardiovascular operating theatre, huge overhead shadowless surgical lamps "
        "casting a brilliant circular pool of cold white light onto a pristine stainless steel operating "
        "table, heart lung bypass machine and monitoring equipment looming in the background, the noble "
        "vocation of a surgeon at its peak. The monitors show only plain blank glow with no numbers, "
        "no waveform labels and no interface of any kind"
    ),
    "tk08_tokyo_stock_crash_1990": (
        "the financial district of Tokyo at night, dark glass skyscrapers looming through cold rain, "
        "glowing red descending arrow shapes reflected in cracked sidewalk puddles, the collapse of the "
        "bubble economy and the disillusionment of a generation of young idealists. Every screen and "
        "sign in the scene is completely blank and unmarked with no writing, numbers or symbols at all"
    ),
    "tk08_moral_rationalization_books": (
        "a still life on a dark wooden desk lit by one melting wax candle: one heavy academic hardcover book "
        "lying completely FLAT with its plain front cover facing straight up, its spine turned away from view "
        "and hidden, beside two thick rolled occult scrolls and an open notebook with empty unmarked pages, a "
        "fountain pen, an inkwell and a pocket watch. The cold machinery of a mind learning to justify murder "
        "with logic. Every visible surface is completely blank and unmarked with no writing at all: the book "
        "cover is plain bare material with no title, no lettering, no emblem and no ornament, no book spine is "
        "visible anywhere, the scrolls are blank unmarked sheets, the notebook pages are entirely empty, and no "
        "paper, cover or object carries any marks, symbols or characters whatsoever"
    ),
    "tk08_fragile_boundary_mirror": (
        "a tall clean plate glass mirror reflecting a calm Tokyo skyline, the glass cracked straight "
        "across the middle by a sharp jagged diagonal fracture, darkness seeping through behind the "
        "broken surface, the fragile boundary between ordinary life and fanaticism"
    ),
    "tk08_intellectual_hubris_chess": (
        "a polished ivory chess king standing proud on a dark reflective marble chessboard, its elongated "
        "cast shadow stretching behind and warping into a monstrous distorted horned silhouette, "
        "intellectual pride turning into something inhuman"
    ),
    "tk08_tokyo_dawn_restored_peace": (
        "a wide panoramic sunrise over Tokyo, cold golden light sweeping across the skyscrapers and the "
        "calm river waterways, mist dissolving into clear morning air, the serene and hopeful light of a "
        "society that has finally recovered its reason after a long night"
    ),
    "tk08_concrete_cell_isolation": (
        "a tiny bare concrete isolation cell inside a cult compound, raw damp grey walls, a small high "
        "window crossed by heavy iron bars admitting a thin blade of pale moonlight, a single tattered "
        "blanket on the cold stone floor, absolute isolation and claustrophobia"
    ),
    "tk08_frontal_lobe_brain_scan": (
        "a neurological scan of a human brain displayed on a dark medical monitor, the frontal lobe "
        "region glowing cold and inactive indigo before fading into black, a clinical diagram of the "
        "executive function going dark and silent. The monitor shows only the brain image itself, "
        "with no interface, no numbers and no labels of any kind"
    ),
    "tk08_hidden_ceiling_hideout": (
        "a cramped dusty crawlspace between rough wooden ceiling joists and cracked plasterboard, a single "
        "hanging flashlight beam illuminating bundles of banknote currency stuffed into a canvas duffel "
        "bag beside gleaming gold bullion bars, the pathetic collapse of a false messiah hiding in the dark. "
        "The banknotes and bars show no printing, no numbers and no marks whatsoever"
    ),
    "tk08_psi_headgear_electrodes": (
        "a close forensic view of an electrode helmet device, a black skullcap bristling with multicoloured "
        "insulated electrical wires, metallic suction cup electrodes and small glowing red and blue "
        "indicator lights, mounted on a featureless dark mannequin head form, an eerie mind control machine"
    ),
    "tk08_hallucinogen_ritual_hall": (
        "a dark subterranean ritual hall of low stone arches drowned in disorienting violet and amber haze, "
        "plain glass vials and metal syringes lying on a ritual altar beside burning candles, distorted "
        "shadows thrown across the rough cavern walls, the manufacture of hallucination"
    ),
    "tk08_poa_twisted_doctrine": (
        "a pristine pure white lotus flower snapped at the stem, slowly drowning in an ominous pool of "
        "thick black ink spreading across the ground, high contrast black and white symbolism, the "
        "tragic loss of a spiritual teaching twisted into a licence to kill"
    ),
    "tk08_buddhist_mandala_distortion": (
        "an intricate traditional Buddhist sand mandala drawn on a dark stone floor lit by a single small "
        "oil lamp, its sacred circular geometry warping and fracturing into aggressive jagged black ink "
        "dagger shapes, the perversion of a spiritual doctrine"
    ),
    "tk08_broken_hippocratic_oath": (
        "a forensic still life on a dark wooden table, an ancient parchment scroll torn straight down the "
        "middle, a gleaming stainless steel surgical scalpel lying across the tear, scattered medical "
        "instruments at the edge of frame, harsh raking light casting razor sharp shadows, the betrayal "
        "of a sacred medical oath. The parchment is completely blank and unmarked with no writing at all, "
        "showing no marks, symbols or characters of any kind"
    ),
    "tk08_apocalypse_prophecy_scroll": (
        "an ancient rolled parchment scroll lying on a worn wooden desk in a shabby room, a brass "
        "navigational compass and a magnifying glass resting beside it, the grim obsession of a cult "
        "awaiting the end of the world. The parchment is completely blank and unmarked with no writing "
        "at all, showing no marks, symbols or characters of any kind, and the compass face is plain "
        "and featureless with no letters or numbers"
    ),
    "tk08_weapons_of_mass_destruction": (
        "a forensic still life on an evidence collection table under a single hanging lamp, heavy steel "
        "gas cylinders, glass culture tubes, military dispersal nozzles and thick leather bound doctrine "
        "books arranged in rows, cold clinical investigative light, the machinery of annihilation. Every "
        "visible surface is completely blank and unmarked with no writing at all: the book covers and "
        "spines are plain bare leather with no emblem and no ornament, the gauges and dials show no "
        "numbers or letters, the metal measuring rules and trays are blank, and no paper, tag or label "
        "carries any marks, symbols, characters or glyphs whatsoever"
    ),
    "tk08_devotion_altar_kneeling": (
        "a spacious ritual meditation hall drowned in deep shadow, long rows of kneeling silhouettes in "
        "plain white robes prostrating themselves before an elevated lotus platform, curling trails of "
        "incense smoke catching thin golden beams of light, the total surrender of independent thought. "
        "Every surface is completely blank and unmarked with no writing of any kind"
    ),
    "tk08_dr_hayashi_umbrella_subway": (
        "a lone man in a dark trench coat holding a long black umbrella standing motionless on a subway "
        "platform while blurred commuters stream past him on both sides, his head bowed, a heavy tragic "
        "shadow stretching across the platform tiles, a respected doctor about to commit a terrible act"
    ),
    "tk08_grand_courtroom_proceedings": (
        "a wide angle view of the monumental main courtroom of the Tokyo District Court, the elevated "
        "bench of three judges in dark wood paneling, a plain round carved emblem on the stone wall, long "
        "defence and prosecution tables below, shafts of cold light from high windows, the solemn majesty "
        "of justice. All wall surfaces are plain bare stone with no writing, plaques or lettering of any "
        "kind"
    ),
    "tk08_tokyo_court_witness_stand": (
        "the solitary wooden witness dock of the Tokyo District Court standing alone in the centre of the "
        "frame, a chrome gooseneck microphone poised on top, a single stark overhead beam of light "
        "falling on it, the dark gallery and rows of indistinct seated spectators swallowed by shadow, "
        "the weight of confession. All surfaces are plain bare wood and stone with no writing or marks"
    ),
    "tk08_tokyo_court_gavel_strike": (
        "a solid dark mahogany judicial gavel falling down onto a polished circular wooden sounding "
        "block, dramatic side lighting catching dust motes in the air, a dark empty courtroom behind, "
        "the finality of a verdict. Every surface is plain bare wood with no writing or marks"
    ),
    "tk08_thirteen_death_verdicts": (
        "thirteen identical black leather bound judicial verdict binders standing in a formal row on a "
        "dark polished oak table, each one marked with a small plain round red wax seal, cold stark side "
        "light, the solemn gravity of capital sentences closing a long case. The binder spines are "
        "completely blank and unmarked with no writing, numbers or labels of any kind, and the seals are "
        "plain featureless discs with no emblem"
    ),
    "tk08_iron_gate_closing": (
        "a heavy rusted iron gate of a remote mountain compound swinging shut, a thick industrial chain "
        "snapped into a brass padlock at its centre, coils of barbed wire along the top of the gate, misty "
        "pine woods beyond in the blue grey dusk, the psychological entrapment closing. The chain, the "
        "padlock and the gate carry no writing, numbers or marks of any kind"
    ),
    "tk08_matsumoto_court_dossier": (
        "a stack of tied legal case files with round plain court seals on aged manila folders resting on "
        "a dark walnut judge's bench under an emerald green banker's lamp, drifts of dust in the light "
        "beam, the complete judicial record of a long trial. Every visible surface is completely blank "
        "and unmarked with no writing at all: the folder covers are plain bare manila with no title, "
        "no label and no printing of any kind, and the seals are plain featureless discs"
    ),
}

PROMPT_KEEP = STYLE + FRAME + NEG

# --------------------------------------------------------------------------
# NEN SINH KHONG DUNG ANH THAM CHIEU (text-to-image thuan).
# LY DO: anh nguon 16:9 cua Tap 08 co CHU AI VEE sẵn (thuoc tinh nhac toi,
# ghi chu, chu kinh dich, yen co so) => MiniMax COPY chu do xuong nen 9:16
# => vi pham H26 (nen phai SACH CHU 100%).
# Theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md §6.1: GOS thong tin chu khoi prompt +
# MO TA BE MAT TRONG ("completely blank and unmarked with no writing at all").
# => voi cac nen nay bo anh tham chieu, chi mo ta day du canh + be mat trong.
# --------------------------------------------------------------------------
NO_REFERENCE = {
    "tk08_moral_rationalization_books",
    "tk08_apocalypse_prophecy_scroll",
    "tk08_buddhist_mandala_distortion",
    "tk08_matsumoto_court_dossier",
    # them 01/12/2026: bang keo co ky tu AI tren bia sach, thep do va thuoc tinh
    # -> MiniMax copy sang nen 9:16 (da xac nhan bang soi mat).
    "tk08_weapons_of_mass_destruction",
}

# --------------------------------------------------------------------------
# NEN PHAI SINH LAI (da co file nhung vi pham H26 hoac chua co).
# Script sinh: xoa file tho cu (vao .work/_cu/) roi sinh lai bang prompt da sua.
# --------------------------------------------------------------------------
REGEN = {
    # vong 3 (01/12/2026 18:5x): gáy 2 cuốn sách da có nét chữ giả (vụn ~25 px,
    # lộ rõ ở bản QC tăng sáng) -> đổi bố cục theo A11 #188 (sách nằm ngửa,
    # gáy quay đi / ẩn) rồi sinh lại.
    "tk08_moral_rationalization_books",
}


def prompt_for(name):
    scene = SCENE.get(name, "")
    if not scene:
        return PROMPT_KEEP
    return STYLE + "Scene content: " + scene + ". " + FRAME + NEG


def src_path(ref):
    return os.path.join(RAW, ref)


def ref_path(name):
    """Anh tham chieu DA CHUAN BI (cat vien den + vien trang) — .work/tk_img_ref_t08/."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "tk_img_ref_t08", name + ".jpg")


def missing_sources():
    return [(n, r) for n, r in PAIRS if not os.path.exists(src_path(r))]


if __name__ == "__main__":
    print("so nen can sinh:", len(PAIRS))
    miss = missing_sources()
    print("thieu nguon 16:9:", miss if miss else "khong co")
    for n, r in PAIRS:
        print("  %-44s <- %s" % (n, r))
