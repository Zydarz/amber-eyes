# -*- coding: utf-8 -*-
"""Danh sach nen DOC 9:16 cho 6 clip TikTok Tap 15 ("Jodi Arias / BPD & Jealous Rage").

Nguon su that:
  02_SAN_XUAT/TIKTOK/Tap15/KE_HOACH_CLIP_TAP15.md       (VI - ban chinh)
  02_SAN_XUAT/TIKTOK/Tap15_EN/KE_HOACH_CLIP_TAP15_EN.md (EN)
  02_SAN_XUAT/TIKTOK/Tap15_JA/KE_HOACH_CLIP_TAP15_JA.md (JA)
  02_SAN_XUAT/TIKTOK/Tap15/SPEC_AUDIO_CLIP_TAP15.json   (+ EN/JA)  -> truong "bg"
  .work/bg_jobs_tap15.json                               (150 mo ta canh goc 16:9, prompt EN)
  => 6 clip (TK1..TK6) · 51 cau thoai/ngon ngu · **36 nen duy nhat** (ma t15_*)
  => 36 ma t15_* IDENTICAL trong SPEC_AUDIO_CLIP_TAP15.json cua VI / EN / JA
     (da doi chieu bang may: 36/36/36, khac biet 0).

ANH THAM CHIEU 16:9: KHONG CO.
  assets/bg/t15_*.png (bo nen 16:9 goc cua Tap 15) KHONG con tren dia
  (assets/bg/ khong co t15_*; assets/bg/_raw/ cung khong co).
  => 36 nen 9:16 nay SINH THUAN (text-to-image) bang MiniMax.
  Khong dung anh tham chieu de tranh H26: MiniMax se copy chu AI xuong nen 9:16.

QUY TAC (00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md + AGENTS.md):
  H21 - prompt 4 tang: Style Prefix + Boi canh + Mood tam ly hoc + Negative.
  H26 - nen SACH CHU 100%: bo moi thong tin chu khoi prompt, mo ta BE MAT TRONG
        + them "completely blank and unmarked with no writing at all".
  H19 - noi dung canh KHOP dung loi doc (ke hoach clip) + mo ta goc trong
        bg_jobs_tap15.json.
  V5  - nguoi that chi hien dang BONG LUNG, mat chim hoan toan.
  V9  - khong mau me, khong thuong tich, khong thiet; the hien qua goc do
        TINH VAT / KY THUAT HINH SU.

Xuat goc: .work/tk_img_raw_t15/tk15_<ten>.jpg -> assets/bg/tk15_<ten>.png (1080x1920)
           -> 02_SAN_XUAT/TIKTOK/Tap15/QC_NEN_9x16/  (ban de nguoi dung tu QC)
"""
import os

ROOT = r"D:/TEST/Gax/amber-eyes"

# --------------------------------------------------------------------------
# (ten nen doc 9:16, ten nen 16:9 goc trong ke hoach) — theo thu tu clip TK1..TK6
# Ten nen 9:16 = "tk15_" + ten 16:9 bo "t15_"
# --------------------------------------------------------------------------
PAIRS = [
    # --- TK1 : Bi an chiec may giat & du lieu ky thuat so ---
    ("tk15_b03_washing_machine_running_dark", "t15_b03_washing_machine_running_dark"),
    ("tk15_jodi_arias_a1_08_mesa", "t15_jodi_arias_a1_08_mesa"),
    ("tk15_jodi_arias_a2_03_mirror", "t15_jodi_arias_a2_03_mirror"),
    ("tk15_jodi_arias_a2_04_interrogation", "t15_jodi_arias_a2_04_interrogation"),
    ("tk15_jodi_arias_a2_05_mesa", "t15_jodi_arias_a2_05_mesa"),
    ("tk15_jodi_arias_a2_07_desert", "t15_jodi_arias_a2_07_desert"),
    ("tk15_b54_jodi_arias_a5_08_arizona", "t15_b54_jodi_arias_a5_08_arizona"),
    # --- TK2 : Ba can xang xuyen sa mac & bay ngoai pham ---
    ("tk15_interstate_highway_gas_stop_midnight", "t15_interstate_highway_gas_stop_midnight"),
    ("tk15_darryl_brewer_garage_gas_cans", "t15_darryl_brewer_garage_gas_cans"),
    ("tk15_jodi_arias_a2_10_bpd", "t15_jodi_arias_a2_10_bpd"),
    ("tk15_jodi_arias_a2_11_abandonment", "t15_jodi_arias_a2_11_abandonment"),
    ("tk15_b25_darryl_brewer_garage_gas_can", "t15_b25_darryl_brewer_garage_gas_can"),
    ("tk15_b62_jodi_arias_a2_02_photographs", "t15_b62_jodi_arias_a2_02_photographs"),
    # --- TK3 : Hieu ung Hao quang & Bystander Guilt ---
    ("tk15_jodi_arias_a1_07_interrogation", "t15_jodi_arias_a1_07_interrogation"),
    ("tk15_jodi_arias_a1_09_arizona", "t15_jodi_arias_a1_09_arizona"),
    ("tk15_jodi_arias_a1_11_camera", "t15_jodi_arias_a1_11_camera"),
    ("tk15_cancun_plane_tickets_unopened_mail", "t15_cancun_plane_tickets_unopened_mail"),
    ("tk15_slashed_car_tires_curbside", "t15_slashed_car_tires_curbside"),
    ("tk15_bystander_guilt_whispers_livingroom", "t15_bystander_guilt_whispers_livingroom"),
    ("tk15_b66_slashed_car_tires_curbside", "t15_b66_slashed_car_tires_curbside"),
    # --- TK4 : Roi loan ranh gioi (BPD) & con cuong noi bi ruong bo ---
    ("tk15_jodi_arias_a3_03_arizona", "t15_jodi_arias_a3_03_arizona"),
    ("tk15_jodi_arias_a3_04_desert", "t15_jodi_arias_a3_04_desert"),
    ("tk15_jodi_arias_a3_06_gascan", "t15_jodi_arias_a3_06_gascan"),
    ("tk15_jodi_arias_a3_07_bpd", "t15_jodi_arias_a3_07_bpd"),
    ("tk15_jodi_arias_a3_08_abandonment", "t15_jodi_arias_a3_08_abandonment"),
    ("tk15_b67_borderline_splitting_black_w", "t15_b67_borderline_splitting_black_w"),
    ("tk15_trauma_bonding_push_pull_tangle", "t15_trauma_bonding_push_pull_tangle"),
    # --- TK5 : Ba lan doi loi khai & tro ao thuat phong tham van ---
    ("tk15_b41_jodi_arias_a2_11_abandonment", "t15_b41_jodi_arias_a2_11_abandonment"),
    ("tk15_b26_darryl_brewer_garage_gas_can", "t15_b26_darryl_brewer_garage_gas_can"),
    ("tk15_b17_interstate_highway_gas_stop_", "t15_b17_interstate_highway_gas_stop_"),
    ("tk15_b18_jodi_arias_a4_09_interrogati", "t15_b18_jodi_arias_a4_09_interrogati"),
    ("tk15_jodi_arias_a4_10_mesa", "t15_jodi_arias_a4_10_mesa"),
    ("tk15_jodi_arias_a4_12_desert", "t15_jodi_arias_a4_12_desert"),
    ("tk15_b30_jodi_arias_a4_09_interrogati", "t15_b30_jodi_arias_a4_09_interrogati"),
    # --- TK6 : Mat na sup do & tu thuong hai benh ly ---
    ("tk15_b63_cognitive_dissonance_scriptu", "t15_b63_cognitive_dissonance_scriptu"),
    ("tk15_b10_two_guilt_polarities_scales", "t15_b10_two_guilt_polarities_scales"),
]

MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}

# --------------------------------------------------------------------------
# PROMPT 4 TANG (H21) — giong bo tk08/tk09/tk10/tk11/tk12/tk13/tk14 de dong bo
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
# MO TA TRONG TAM CANH — lay truc tiep tu bg_jobs_tap15.json (prompt EN 16:9) + khop
# loi doc trong KE_HOACH_CLIP_TAP15.md (H19), chuyen sang khung dọc 9:16.
# Moi nen co TICH TRUONG "completely blank and unmarked with no writing at all"
# cho moi be mat co the mang chu (theo QUY_TAC §6.1).
# --------------------------------------------------------------------------
SCENE = {
    # ---------------- TK1 ----------------
    "tk15_b03_washing_machine_running_dark": (
        "a dark utility laundry room: a front-loading washing machine running in dim ambient light with a "
        "faint glow reflecting on its metallic drum, the round glass door shut, a heap of wet clothes and a "
        "damp bedsheet tumbling inside the drum and a small plain dark compact camera half submerged among "
        "the wet laundry, the evidence buried in water, graphic novel noir. The machine, the drum, the door, "
        "the camera body, the laundry and every surface are completely blank and unmarked with no writing, "
        "no letters, no numbers, no brand marks and no marks of any kind"
    ),
    "tk15_jodi_arias_a1_08_mesa": (
        "a suburban desert street in Mesa Arizona at dusk: a solitary parked car under a flickering street "
        "lamp, dry desert scrub and low stucco houses with unlit windows, a looming sense of surveillance, "
        "graphic novel noir. The street lamp, the car, the house walls, the pavement and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no signs, no logos and no "
        "marks of any kind"
    ),
    "tk15_jodi_arias_a2_03_mirror": (
        "a dim forensic laboratory bench: a plain unmarked evidence sleeve and a strip of developed film "
        "lying on the cold metal table under a focused examination lamp, a bathroom vanity mirror behind it "
        "reflecting fragmented blurred ceiling tiles and running shower water, deleted photographs recovered "
        "one by one, graphic novel noir. The evidence sleeve, the film strip, the table, the mirror, the "
        "ceiling tiles and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no timestamps and no marks of any kind"
    ),
    "tk15_jodi_arias_a2_04_interrogation": (
        "the hallway wall of a suburban house under forensic examination: a faint glow of fluorescent powder "
        "revealed by an alternate light source wand held low against the paint, a complete dark silhouette of "
        "an examiner kneeling at the skirting board, photographs of that afternoon showing two people in this "
        "house, graphic novel noir. The figure is a complete dark silhouette with no facial features visible, "
        "and the wand, the wall, the powder, the floor and every surface are completely blank and unmarked with "
        "no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_jodi_arias_a2_05_mesa": (
        "a night interstate highway winding through dark desert between Arizona and Nevada, the headlights of "
        "a solitary white rental car slicing through pitch black night, far off a single house window flaring "
        "once with a camera flash, the last photograph taken while the victim was still alive, graphic novel "
        "noir. The car, the window, the road, the guardrail and every surface are completely blank and unmarked "
        "with no writing, no letters, no numbers, no plates, no logos and no marks of any kind"
    ),
    "tk15_jodi_arias_a2_07_desert": (
        "an empty suburban driveway at cold dawn: a parked sedan outside a quiet residential home with the "
        "driver door standing open, cool blue morning mist hanging low over the lawn, the street utterly "
        "empty with no third party present, graphic novel noir. The sedan, the open door, the house walls, "
        "the lawn and every surface are completely blank and unmarked with no writing, no letters, no numbers, "
        "no plates and no marks of any kind"
    ),
    "tk15_b54_jodi_arias_a5_08_arizona": (
        "a long straight empty desert highway receding toward a pale dawn glow on the far horizon, distant "
        "mesas in silhouette, cold asphalt and dry scrub in the foreground, the truth waiting at the end of "
        "the road, graphic novel noir. The road, the asphalt, the mesas and every surface are completely blank "
        "and unmarked with no writing, no letters, no numbers, no road signs and no marks of any kind"
    ),
    # ---------------- TK2 ----------------
    "tk15_interstate_highway_gas_stop_midnight": (
        "an empty desert interstate highway stretching towards distant rocky mountains under a starless "
        "midnight sky, three plain metal fuel cans standing together on the gravel shoulder of a car with its "
        "lights off, faint red taillights vanishing in the distance, a journey with no transaction and no "
        "tracking, graphic novel noir. The cans, the car, the road, the mountains and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no labels, no logos and no "
        "marks of any kind"
    ),
    "tk15_darryl_brewer_garage_gas_cans": (
        "a cluttered suburban garage interior: red metal fuel cans arranged on the concrete floor beside tool "
        "shelves and a bare workbench, dramatic dust motes floating in a diagonal shaft of cold window light, "
        "a rented car waiting outside, graphic novel noir. The cans, the tool shelves, the workbench, the "
        "window and every surface are completely blank and unmarked with no writing, no letters, no numbers, "
        "no labels, no logos and no marks of any kind"
    ),
    "tk15_jodi_arias_a2_10_bpd": (
        "a police conference room at night: a bare cork investigation board strung with plain red thread "
        "between blank unmarked cards and plain blank map sheets, a hard pool of light from a desk lamp, three "
        "metal fuel cans standing on the table beside the board, a plan assembled step by step, graphic novel "
        "noir. The cards, the map sheets, the cans, the table, the board and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no place names, no logos and no marks of "
        "any kind"
    ),
    "tk15_jodi_arias_a2_11_abandonment": (
        "a dark squad room with a large wall map of desert highway routes drawn as plain unmarked lines with "
        "no place names, lit by a warm overhead desk lamp, an empty stretch of desert road traced across it, "
        "thousands of miles without leaving a single trace, graphic novel noir. The map, the desk, the lamp, "
        "the walls and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no labels and no marks of any kind"
    ),
    "tk15_b25_darryl_brewer_garage_gas_can": (
        "a cluttered suburban garage at night: a single metal fuel can standing alone on the concrete floor, a "
        "mobile phone lying face down on the workbench with a dark blank screen, a plain unmarked bottle of "
        "hair dye beside it, diagonal cold light from the open garage door, a new identity before the trip, "
        "graphic novel noir. The can, the phone, the bottle, the workbench and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no labels, no logos and no marks of any "
        "kind"
    ),
    "tk15_b62_jodi_arias_a2_02_photographs": (
        "a digital camera memory card lying on a high-tech forensic examination table under ultraviolet light, "
        "a mobile phone resting face up beside it with a blank dark screen, a detailed forensic analysis "
        "atmosphere, a fabricated alibi recorded on a dead device, graphic novel noir. The memory card, the "
        "phone, the table and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no file names, no logos and no marks of any kind"
    ),
    "tk15_jodi_arias_a2_05_mesa": (
        "a cold desert highway at midnight seen from the shoulder: a solitary white rental car with its "
        "headlights cutting the dark, a plain folded sheet of paper resting on the roof of the car, faint red "
        "taillights far behind, a cover story calculated step by step, graphic novel noir. The car, the sheet, "
        "the road and every surface are completely blank and unmarked with no writing, no letters, no numbers, "
        "no plates and no marks of any kind"
    ),
    # ---------------- TK3 ----------------
    "tk15_jodi_arias_a1_07_interrogation": (
        "a suburban living room interior at night: a coffee cup on a dark wood table beside a switched off "
        "tape recorder and a mobile phone lying face down with a blank screen, two indistinct shadowy figures "
        "of friends talking in sorrowful muted light, a polite surface hiding a controlling mind, graphic "
        "novel noir. Both figures are complete dark silhouettes with no facial features visible, and the cup, "
        "the recorder, the phone, the table and every surface are completely blank and unmarked with no "
        "writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_jodi_arias_a1_09_arizona": (
        "a hotel room in Las Vegas at night where a complete dark silhouette of a woman stands across a low "
        "table from a complete dark silhouette of a man, cold neon glow through the window, a flawless first "
        "impression, graphic novel noir. Both figures are complete dark silhouettes with no facial features "
        "visible, and the table, the window, the curtains and every surface are completely blank and unmarked "
        "with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_jodi_arias_a1_11_camera": (
        "a suburban living room gathering where a complete dark silhouette of a woman sits comfortably among "
        "a small circle of friends on a sofa, a small compact camera resting in her hand, warm lamplight, an "
        "ordinary scene of perfect belonging, graphic novel noir. Every figure is a complete dark silhouette "
        "with no facial features visible, and the camera body, the sofa, the lamp and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no brand marks and no marks of "
        "any kind"
    ),
    "tk15_cancun_plane_tickets_unopened_mail": (
        "a pristine suburban kitchen marble counter in eerie cold morning light: plain sealed travel envelopes "
        "and folded blank sheets stacked by the fruit bowl, a mobile phone lying face up with a blank dark "
        "screen, a complete dark silhouette standing rigidly at the edge of the counter, micro-control and "
        "sudden rages, graphic novel noir. The figure is a complete dark silhouette with no facial features "
        "visible, and the envelopes, the sheets, the phone, the counter and every surface are completely blank "
        "and unmarked with no writing, no letters, no numbers, no logos and no marks of any kind"
    ),
    "tk15_slashed_car_tires_curbside": (
        "a close view of a slashed car tire rim resting against a dark asphalt curb at midnight, cold amber "
        "street lamp glow casting long sinister shadows, a mobile phone lying on the pavement beside the rim "
        "with a blank dark screen, graphic novel noir. The rim, the tire, the phone, the curb and every surface "
        "are completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_bystander_guilt_whispers_livingroom": (
        "a suburban house porch at blue dusk: two indistinct complete dark silhouette figures sitting on "
        "wooden chairs looking down in silent guilt and disbelief, dim window light from inside the house, the "
        "torment of those who said nothing, graphic novel noir. Both figures are complete dark silhouettes "
        "with no facial features visible, and the chairs, the porch, the window and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_b66_slashed_car_tires_curbside": (
        "a dark sedan parked at the curb after midnight with one rear tire rim deeply gouged, the front door "
        "hanging open onto an empty seat, cold amber street lamp, wet asphalt, a parting that was never "
        "accepted, graphic novel noir. The car, the rim, the tire, the door and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no plates and no marks of any kind"
    ),
    # ---------------- TK4 ----------------
    "tk15_jodi_arias_a3_03_arizona": (
        "a police interview room at night: a reel to reel police recorder turning on a plain metal table beside "
        "plain blank bound folders and folded blank sheets, a single bare bulb burning above, a complete dark "
        "silhouette seated in the interrogation chair with its back to the room, the two faces of a single "
        "mind, graphic novel noir. The figure is a complete dark silhouette with no facial features visible, "
        "and the recorder, the folders, the sheets, the table and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers, no labels and no marks of any kind"
    ),
    "tk15_jodi_arias_a3_04_desert": (
        "a vast arid desert under a bleached pale sky: a barren dirt road disappearing into shimmering heat "
        "haze, no shade anywhere, a single complete dark silhouette standing alone on the road, profound "
        "psychological isolation, graphic novel noir. The figure is a complete dark silhouette with no facial "
        "features visible, and the road, the sand, the scrub and every surface are completely blank and "
        "unmarked with no writing, no letters, no numbers and no marks of any kind"
    ),
    "tk15_jodi_arias_a3_06_gascan": (
        "a complete dark silhouette standing before a large full length mirror in a bare room, the reflection "
        "split into multiple fragmented duplicates sliding out of alignment, a single metal fuel can on the "
        "floor beside the frame, psychological duality and unstable self image, graphic novel noir. The "
        "figure and its reflections are complete dark silhouettes with no facial features visible, and the "
        "mirror, the can, the frame and every surface are completely blank and unmarked with no writing, no "
        "letters, no numbers, no labels and no marks of any kind"
    ),
    "tk15_jodi_arias_a3_07_bpd": (
        "a tangled intricate knot of black thread resting on a dark wooden floor, dramatic side lighting "
        "casting an intricate chaotic web of shadows, a single loose strand running off the edge into "
        "darkness, the terror of being left, graphic novel noir. The thread, the floor, the strand and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers and no marks of any "
        "kind"
    ),
    "tk15_jodi_arias_a3_08_abandonment": (
        "a symbolic noir composition of two chess pieces standing in direct opposition on a chessboard in deep "
        "chiaroscuro lighting, a toppled piece lying beside them, one piece turned away and refusing contact, "
        "rejection felt as the collapse of a self, graphic novel noir. The chessboard squares, the pieces and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers, no engraved "
        "symbols and no marks of any kind"
    ),
    "tk15_b67_borderline_splitting_black_w": (
        "a dramatic stark division between pure light and pitch black shadow falling across a cracked marble "
        "bust on a plinth, one half of the face lit and the other half swallowed by darkness, a world split "
        "into two absolute extremes, graphic novel noir. The bust, the plinth, the marble and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no engraved symbols and no "
        "marks of any kind"
    ),
    "tk15_trauma_bonding_push_pull_tangle": (
        "intricate intertwined dark ropes coiled tightly around a cracked antique hourglass, dramatic high "
        "contrast psychological metaphor, the hourglass sand frozen mid fall, ownership collapsing into "
        "destruction, graphic novel noir. The ropes, the hourglass, the glass and every surface are completely "
        "blank and unmarked with no writing, no letters, no numbers, no engraved symbols and no marks of any "
        "kind"
    ),
    # ---------------- TK5 ----------------
    "tk15_b41_jodi_arias_a2_11_abandonment": (
        "a bare police interview room: a large wall map of desert highway routes drawn as plain unmarked lines "
        "with no place names, a single desk lamp throwing a hard pool of light across the table, an empty chair "
        "facing an unseen questioner, a complete denial, graphic novel noir. The map, the chair, the table, "
        "the lamp and every surface are completely blank and unmarked with no writing, no letters, no numbers, "
        "no labels and no marks of any kind"
    ),
    "tk15_b26_darryl_brewer_garage_gas_can": (
        "a cluttered suburban garage at night: one metal fuel can on the concrete floor beside a plain dark "
        "compact camera and a small memory card, a cold shaft of light from the open garage door, dust motes in "
        "the beam, a lie collapsing against recovered photographs, graphic novel noir. The can, the camera, the "
        "card, the shelves and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers, no labels, no logos and no marks of any kind"
    ),
    "tk15_b17_interstate_highway_gas_stop_": (
        "an empty desert interstate highway at midnight under a starless sky with two complete dark silhouette "
        "figures wearing plain featureless masks standing far apart on the asphalt, faint red taillights "
        "vanishing into the distance, an absurd new story, graphic novel noir. Both figures are complete dark "
        "silhouettes with no facial features visible, and the masks, the road, the mountains and every surface "
        "are completely blank and unmarked with no writing, no letters, no numbers, no logos and no marks of "
        "any kind"
    ),
    "tk15_b18_jodi_arias_a4_09_interrogati": (
        "a steel holding cell door with a small barred rectangular window in a cold bluish institutional "
        "corridor, an empty bench along the wall, a single caged ceiling light, three stories told in three "
        "different ways, graphic novel noir. The door, the bars, the bench, the light and every surface are "
        "completely blank and unmarked with no writing, no letters, no numbers, no plaques and no marks of any "
        "kind"
    ),
    "tk15_jodi_arias_a4_10_mesa": (
        "a courtroom gallery seen from the back row: rows of dark mahogany benches in hushed solemn stillness, "
        "a complete dark silhouette of a lone figure in the front row facing away, the bench of the judge out "
        "of focus in the distance, graphic novel noir. The figure is a complete dark silhouette with no "
        "facial features visible, and the benches, the rails, the floor and every surface are completely blank "
        "and unmarked with no writing, no letters, no numbers, no seals and no marks of any kind"
    ),
    "tk15_jodi_arias_a4_12_desert": (
        "the evening exterior of a courthouse in Phoenix: tall stone columns illuminated from below, plain "
        "unmarked news vans parked on the perimeter, a cold desert sky behind the building, patient questions "
        "uncovering every contradiction, graphic novel noir. The vans, the columns, the steps, the pavement and "
        "every surface are completely blank and unmarked with no writing, no letters, no numbers, no logos, no "
        "seals and no marks of any kind"
    ),
    "tk15_b30_jodi_arias_a4_09_interrogati": (
        "a cold blue interrogation room seen through an open holding cell door: a metal table bolted to the "
        "floor, a single plastic chair, a barred window with night beyond, a complete dark silhouette of an "
        "investigator standing in the doorway, every layer of disguise collapsing, graphic novel noir. The "
        "figure is a complete dark silhouette with no facial features visible, and the door, the bars, the "
        "table, the chair and every surface are completely blank and unmarked with no writing, no letters, no "
        "numbers and no marks of any kind"
    ),
    # ---------------- TK6 ----------------
    "tk15_b63_cognitive_dissonance_scriptu": (
        "a bedside table in a dim bedroom: plain clothbound books with completely blank unmarked covers and "
        "spines stacked beside a digital audio recorder with an unlit display, a soft twilight beam through "
        "the window blinds, the craving to be the centre of attention, graphic novel noir. The books, the "
        "spines, the recorder, the blinds and every surface are completely blank and unmarked with no "
        "writing, no letters, no numbers, no titles and no marks of any kind"
    ),
    "tk15_b10_two_guilt_polarities_scales": (
        "dual antique apothecary scales standing on a dark slate slab, one tray carrying heavy lead weights "
        "and the other holding a single light feather, a drop of water fallen onto the slate beside them, the "
        "polarity of guilt, graphic novel noir. The scales, the weights, the feather, the slate and every "
        "surface are completely blank and unmarked with no writing, no letters, no numbers, no engraved "
        "symbols and no marks of any kind"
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
    for n9, n16 in PAIRS:
        p = prompt_for(n9)
        print("%-48s <- %-46s  %5d ky tu" % (n9, n16, len(p)))
