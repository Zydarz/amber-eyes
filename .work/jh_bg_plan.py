# -*- coding: utf-8 -*-
"""Tin nóng Jensen Huang: gán nền cho shot + sinh prompt 4 tầng (H21) + kiểm H22/H25.
Dùng: py -3 .work/jh_bg_plan.py   -> ghi bg_jobs_jh.json, bg_jobs_jh_tk.json, bảng shot .md
Cần .work/jh_shots.py (cùng thư mục).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import jh_shots as S

ROOT = Path(__file__).resolve().parents[1]
OUT_LONG = ROOT / "01_KICH_BAN/BayTamLyVaHanhVi/TinNong_JensenHuang"
OUT_TK = ROOT / "02_SAN_XUAT/TIKTOK/TinNong_JensenHuang"

STYLE = ("A masterpiece graphic novel noir illustration, dark investigative dossier aesthetic, "
         "bold black ink linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, ")
# Mood riêng cho tin nóng doanh nghiệp/chính trị (không phải hiện trường án) — người dùng chốt
# 04/12/2026 rằng tập này không theo hệ luật hồ sơ tội phạm.
MOOD = (", cold steel-blue and muted amber palette, quiet psychological tension, corporate noir atmosphere, "
        "faded retro colors, fine 35mm film grain, David Fincher meets vintage crime comic style, ")
NEG = ("Every person is a featureless silhouette with the face completely hidden in shadow, "
       "no recognizable real person, no company logos, no brand marks, all screens, papers and surfaces "
       "completely blank and unmarked with no writing at all. Strictly no vibrant colors, no cheerful sunlight, "
       "no 3D render, no CGI, no photorealism, strictly no text, no letters, no words, no numbers, no signs, "
       "no labels, no logos, no watermark, full-bleed {ar}.")


SAFE = (", every person a featureless silhouette with the face hidden in shadow, no recognizable real person, "
        "no company logos, all screens, papers and surfaces completely blank and unmarked with no writing at all")


def scene_only(scene):
    return scene[0].upper() + scene[1:] + SAFE + "."


def prompt(scene, ar):
    return STYLE + scene + MOOD + NEG.format(ar=ar)


# (tên, [shot...], mô tả VN, cảnh EN) — tập dài, shot theo jh_shots.py long
LONG = [
 ("a1_01_server_hall_night", [1, 2], "Sảnh máy chủ trí tuệ nhân tạo về đêm, hàng tủ rack chạy vào bóng tối", "an endless hall of AI server racks at night, rows of tiny status lights fading into darkness, a single figure silhouette standing small at the far end"),
 ("a1_02_wedding_rings_letter", [3], "Hai chiếc nhẫn cưới cũ cạnh một lá thư trắng trên bàn gỗ", "two worn wedding rings resting beside a folded blank letter on a dark wooden desk, a desk lamp casting a narrow cone of light"),
 ("a1_03_senate_hearing_wide", [4], "Phòng điều trần Thượng viện, bàn nhân chứng trống, micro", "a wide view of a grand legislative hearing room, an empty witness table with two microphones facing a raised curved dais, heavy drapes and marble columns"),
 ("a1_04_five_figures_spotlights", [5], "Năm bóng người đứng tách nhau dưới năm vệt đèn", "five separate human silhouettes standing apart on a dark stage, each in its own cone of light, none of them looking at each other"),
 ("a1_05_phone_glow_office_girl", [6], "Cô gái văn phòng lướt điện thoại trong đêm", "a young woman silhouette at an office desk late at night, her face lit only from below by a blank glowing phone screen, city lights through the window"),
 ("a1_06_market_stall_phone", [7], "Chị bán hàng ở chợ đêm cầm điện thoại", "a middle-aged woman silhouette sitting behind a night market vegetable stall, holding a phone with a blank glowing screen, hanging bulbs and steam around"),
 ("a1_07_witness_back_view", [8, 9], "Bóng lưng người đàn ông ngồi ở bàn nhân chứng", "back view of an older man silhouette in a dark jacket seated alone at a witness table, facing a row of shadowed lawmakers far above him, flash bursts from distant cameras"),
 ("a1_08_psychologist_study", [10, 11], "Phòng làm việc chuyên gia tâm lý: ghế bành, sổ ghi chép trống", "a psychologist's study at night, an empty leather armchair, a closed blank notebook and a pen on a side table, bookshelves dissolving into shadow"),
 ("a1_09_five_doors_corridor", [12], "Hành lang có năm cánh cửa, mỗi cửa một luồng sáng khác", "a long dark corridor with five closed doors, a different thin line of light leaking under each one"),
 ("a2_01_penthouse_window_lonely", [13, 14], "Bóng người đơn độc bên cửa kính tầng thượng nhìn thành phố", "a lone businessman silhouette standing at the floor-to-ceiling window of a penthouse office at night, looking down at a vast glittering city, his reflection faint in the glass"),
 ("a2_02_three_boxes_desk", [15, 16], "Ba chiếc hộp đóng kín trên bàn, mỗi hộp một vệt sáng", "three closed wooden boxes placed apart on a long dark desk, each lit by its own separate narrow beam of light, darkness between them"),
 ("a2_03_poker_chips_boardroom", [17], "Phỉnh cược chồng cao trên bàn họp", "tall stacks of poker chips and a pair of dice on a polished boardroom table, empty executive chairs around it, low hanging light"),
 ("a2_04_late_night_worker", [18], "Người làm việc khuya một mình trong văn phòng trống", "a man silhouette working alone at a desk in a vast empty open-plan office after midnight, only his monitor glowing with a blank screen"),
 ("a2_05_spotlight_empty_auditorium", [19, 20], "Bóng người trên sân khấu dưới đèn rọi, khán phòng trống", "a single figure silhouette standing on a huge stage under one harsh spotlight, thousands of empty seats in darkness before him"),
 ("a2_06_hotel_lobby_introduction", [21, 22], "Hai doanh nhân bắt tay ở sảnh khách sạn, bóng một người phụ nữ phía sau", "two businessman silhouettes shaking hands in a dim luxury hotel lobby, a woman silhouette standing a step behind one of them, marble floor reflections"),
 ("a2_07_hand_not_knocking", [23, 24], "Bàn tay dừng lại trước cánh cửa đóng, ánh sáng dưới khe cửa", "a man's hand raised but stopped just before knocking on a closed door, a thin line of light under the door, the corridor in deep shadow"),
 ("a2_08_fogged_mirror", [25, 26], "Gương mờ hơi nước phản chiếu bóng người không rõ", "a fogged bathroom mirror reflecting only a vague blurred human silhouette, a hand wiping a small clear patch"),
 ("a2_09_rearranged_photos", [27], "Những tấm ảnh cũ mờ được xếp lại trên bàn", "scattered old faded photographs being rearranged by a hand on a dark table, the images blurred into soft shapes with no faces visible"),
 ("a2_10_two_commenters_cafe", [28, 29], "Hai người tranh luận nhẹ nhàng bên bàn cà phê đêm", "two people silhouettes talking across a small cafe table at night, coffee cups between them, rain on the window behind"),
 ("a2_11_empty_head_chair", [30], "Phòng họp với chiếc ghế chủ toạ trống dưới ánh đèn", "a long boardroom with one empty high-backed chair at the head of the table caught in a pale light, all other chairs in shadow"),
 ("a3_01_singapore_datacenter_night", [31, 32], "Đường chân trời Singapore về đêm và khối trung tâm dữ liệu", "the Singapore skyline at night across the water, a massive windowless data center building in the foreground with cooling towers, humid haze"),
 ("a3_02_empty_interview_chair", [33], "Ghế phỏng vấn trống với micro chờ sẵn", "an empty interview chair facing a microphone on a stand in a dark studio, a single soft light, no one has come"),
 ("a3_03_balance_scale", [34, 35], "Cân hai đĩa cân bằng trong bóng tối", "an antique brass balance scale perfectly level on a dark table, both pans empty, rim light on the metal"),
 ("a3_04_two_over_blueprints", [36], "Hai bóng người cúi xem bản vẽ tủ máy chủ", "a man and a woman silhouette leaning together over blank technical blueprints of server racks spread on a table, a lamp between them"),
 ("a3_05_ajar_door_corridor", [37, 38], "Dãy cửa trong hành lang, một cửa hé sáng", "a corridor of identical closed doors with one door slightly ajar, warm thin light spilling out across the floor"),
 ("a3_06_magnifier_blank_folder", [39], "Kính lúp trên tập hồ sơ trống", "a magnifying glass resting on an open blank dossier folder, a desk lamp, everything else dark"),
 ("a3_07_night_train_phone", [40], "Người phụ nữ trên tàu đêm đọc điện thoại", "a woman silhouette sitting alone on a night train, holding a phone with a blank glowing screen, city lights streaking past the window"),
 ("a3_08_bed_tablet_reader", [41], "Người đàn ông đọc tin trên máy tính bảng trong phòng tối", "a man silhouette sitting up in bed in a dark room reading a tablet with a blank glowing screen"),
 ("a3_09_wet_kiosk_newspapers", [42, 43], "Sạp báo dưới mưa đêm, chồng báo trắng", "a street newspaper kiosk at night in the rain, stacks of folded blank newspapers under a dim bulb, wet pavement reflections"),
 ("a3_10_dinner_table_far_apart", [44], "Cặp vợ chồng ngồi hai đầu bàn ăn dài", "a couple silhouettes sitting at opposite ends of a very long dinner table, a single candle in the middle, vast empty space between them"),
 ("a3_11_chess_king_queen", [45], "Quân vua và quân hậu trên bàn cờ tối", "a chess board in low light with a black king and a white queen standing close together, other pieces watching from the shadows"),
 ("a3_12_three_forked_roads", [46], "Ba con đường rẽ trong sương", "a misty crossroads where one road splits into three paths disappearing into fog, a lone street lamp at the junction"),
 ("a4_01_hourglass_desk", [47, 48], "Đồng hồ cát trên bàn làm việc tối", "an hourglass with sand running on a dark executive desk, a closed laptop beside it, venetian blind shadows across the surface"),
 ("a4_02_office_door_reopens", [49], "Cánh cửa văn phòng mở lại, ánh sáng tràn vào", "a heavy office door swinging back open, light flooding into a dark executive office, a silhouette in the doorway"),
 ("a4_03_port_chip_crates", [50, 51], "Cảng container đêm, kiện hàng chip được niêm phong", "a container port at night, sealed crates of computer hardware on a forklift under floodlights, customs inspectors silhouettes in the distance"),
 ("a4_04_press_outside_hq", [52], "Báo chí vây trước toà nhà kính trụ sở", "a crowd of press photographers silhouettes with camera flashes outside a modern glass headquarters building at night"),
 ("a4_05_vault_light_keyhole", [53, 54], "Cửa két sắt, ánh sáng rò qua lỗ khoá", "a heavy steel vault door in darkness with a beam of light leaking through its keyhole"),
 ("a4_06_rooftop_watcher", [55], "Bóng người trên sân thượng quan sát toà nhà đối diện", "a silhouette on a distant rooftop watching a lit office tower through binoculars at night"),
 ("a4_07_taipei_street_flash", [56], "Phố Đài Bắc về đêm, đèn flash từ xa chụp hai bóng người", "a narrow Taipei street at night with scooters and hanging lanterns, a distant camera flash catching two small silhouettes walking together"),
 ("a4_08_glass_meeting_room", [57, 58], "Phòng họp vách kính, hai bóng người bước vào, nhóm ngồi chờ", "a glass-walled meeting room at dusk, a man and a woman silhouette entering while a team sits waiting around the table in shadow"),
 ("a4_09_cleanroom_workers", [59], "Kỹ sư trong phòng sạch bán dẫn", "semiconductor cleanroom engineers in full white bunny suits and masks working at wafer machines, yellow safety lighting"),
 ("a4_10_plaza_glowing_phones", [60, 61], "Đám đông cầm điện thoại sáng trong quảng trường đêm", "a large crowd of silhouettes in a night plaza, each holding up a phone with a blank glowing screen like candles"),
 ("a4_11_stylus_signing", [62], "Bàn tay ký bằng bút cảm ứng trên máy tính bảng", "a close-up of a hand signing with a stylus on a tablet whose screen is completely blank, dark background"),
 ("a4_12_open_office_empty_glass", [63, 64], "Nhân viên văn phòng nhìn về văn phòng kính trống", "silhouettes of employees at desks in a huge open-plan office all turned toward an empty glass corner office with its light still on"),
 ("a4_13_founders_workshop", [65, 66], "Xưởng nhỏ thuở khởi nghiệp, bảng mạch và đèn bàn", "a cramped early-days startup workshop, circuit boards and soldering tools on a cluttered bench under a single lamp, an old chair pushed back"),
 ("a4_14_kitchen_worried_parent", [67, 68], "Phụ huynh lo lắng bên bàn bếp đêm khuya", "a parent silhouette sitting at a kitchen table late at night with a laptop showing a blank screen, children's shoes by the door"),
 ("a4_15_halo_behind_figure", [69], "Vầng sáng toả sau lưng bóng người trên sân khấu", "a figure silhouette on a stage with a huge circular halo of backlight behind him, the audience below in darkness"),
 ("a4_16_split_screen_commenters", [70, 71], "Hai người ở hai căn phòng khác nhau, cùng cầm điện thoại", "a split composition of two separate apartment windows at night, a person silhouette in each holding a glowing blank phone"),
 ("a4_17_stone_bridge_two_paths", [72], "Hai lối đi: cây cầu đá vững và con đường bằng phẳng", "two paths diverging in a dark park, one crossing a sturdy old stone bridge, the other running straight and level, both under lamplight"),
 ("a4_18_board_speakerphone", [73, 74], "Hội đồng quản trị quanh bàn, điện thoại hội nghị ở giữa", "board directors silhouettes around a long table leaning toward a conference speakerphone in the center, rain on tall windows"),
 ("a5_01_crowd_two_lights", [75, 76], "Đám đông chia đôi dưới hai màu đèn", "a crowd split into two halves facing each other, one side lit cold blue and the other dim amber, a narrow gap between them"),
 ("a5_02_dais_above_witness", [77, 78], "Hàng nghị sĩ trên bục cao nhìn xuống nhân chứng", "a row of lawmaker silhouettes seated high on a curved wooden dais looking down at a small lone witness silhouette below"),
 ("a5_03_hearing_microphone_close", [79, 80], "Cận cảnh micro trên bàn điều trần", "an extreme close-up of a hearing room microphone with its red light on, a glass of water beside it, blurred dais behind"),
 ("a5_04_lawyer_whisper", [81, 82], "Luật sư nghiêng người nói nhỏ với thân chủ", "a lawyer silhouette leaning to whisper to his client at a witness table, papers face down, camera flashes in the background"),
 ("a5_05_capitol_dome_dusk", [83, 84], "Mái vòm Quốc hội lúc chạng vạng", "a great domed capitol building at dusk under heavy clouds, seen from a distance across a reflecting pool"),
 ("a5_06_lighthouse_beam_city", [85, 86], "Ngọn hải đăng quét qua thành phố về đêm", "a lighthouse beam sweeping across a dark city skyline at night, illuminating towers one at a time"),
 ("a5_07_tv_camera_hearing", [87, 88], "Máy quay truyền hình hướng vào phòng điều trần", "a broadcast television camera on a tripod in the foreground pointed at a distant lit hearing room, its blank monitor glowing"),
 ("a5_08_cracked_glass", [89], "Tấm kính nứt dần trong ánh sáng lạnh", "a pane of glass with a crack spreading across it, cold light refracting through the fracture lines"),
 ("a5_09_factory_break_phone", [90], "Công nhân giờ nghỉ đọc điện thoại cạnh dây chuyền", "a factory worker silhouette on a break sitting beside a paused assembly line, reading a phone with a blank glowing screen"),
 ("a5_10_chip_under_magnifier", [91], "Con chip dưới kính lúp trên bàn tối", "a single computer chip under a lit magnifying lamp on a dark workbench, its surface completely plain and unmarked"),
 ("a5_11_valley_road_headlights", [92], "Đường quanh khu công nghệ đêm, vệt đèn xe", "a winding road through a tech campus at night with long streaks of car headlights, low modern buildings with lit windows"),
 ("a5_12_engineer_lab", [93], "Kỹ sư làm việc trong phòng thí nghiệm phần cứng", "an engineer silhouette bent over test equipment in a hardware lab, oscilloscope screens glowing blank"),
 ("a5_13_therapy_couch", [94], "Phòng trị liệu với ghế dài trống", "an empty therapy room with a couch, a box of tissues and a small clock, soft light from a curtained window"),
 ("a5_14_crowd_big_screen", [95, 96], "Đám đông xem màn hình lớn có bóng người phát biểu", "an audience silhouette crowd watching a giant blank stage screen where a tiny speaker silhouette stands, light spilling over their heads"),
 ("a5_15_two_hands_reaching", [97, 98], "Hai bàn tay vươn về phía nhau", "two hands reaching toward each other across a dark table, almost touching, a soft light between them"),
 ("a5_16_family_window_evening", [99, 100], "Một gia đình đứng bên cửa sổ lúc tối", "a family of silhouettes standing together at an apartment window at dusk, looking out at a corporate tower on the skyline"),
 ("a5_17_two_podiums", [101, 102], "Hai bục phát biểu trống dưới hai luồng đèn", "two empty podiums facing different directions on a dark stage, each under its own spotlight"),
 ("a6_01_house_one_window", [103, 104], "Ngôi nhà về đêm, chỉ một ô cửa sáng", "a large quiet suburban house at night with only one upstairs window lit, bare trees around"),
 ("a6_02_two_teacups_dawn", [105], "Hai tách trà trên bàn lúc rạng sáng", "two teacups on a kitchen table at dawn, one full and one empty, pale light through a window"),
 ("a6_03_therapist_chair_clock", [106, 107], "Ghế chuyên gia trị liệu và đồng hồ, ánh sáng sớm", "a therapist's chair and an empty client chair facing each other, a wall clock without numerals, early morning light"),
 ("a6_04_candle_window", [108], "Ngọn nến bên cửa sổ đêm", "a single candle burning on a windowsill at night, rain softly on the glass"),
 ("a6_05_three_rail_tracks", [109], "Ba đường ray toả ra trong đêm", "three railway tracks branching apart at a junction at night, signal lamps glowing in fog"),
 ("a6_06_board_new_chairs", [110, 111], "Phòng họp có thêm những chiếc ghế mới quanh ghế chủ toạ", "a boardroom where new chairs have been added close around the head chair, freshly placed, morning light"),
 ("a6_07_security_monitors", [112, 113], "Phòng an ninh với nhân viên trước dãy màn hình", "a security officer silhouette in a dark control room before a wall of blank glowing monitors"),
 ("a6_08_storm_over_capitol", [114, 115], "Mây bão trên mái vòm Quốc hội", "storm clouds gathering over a domed capitol building, lightning in the distance"),
 ("a6_09_jacket_on_ceo_chair", [116, 117], "Áo khoác vắt trên ghế chủ toạ trống", "a dark jacket draped over an empty executive chair at a window, the city at dawn beyond"),
 ("a6_10_singapore_gov_dawn", [118], "Toà nhà công quyền ở Singapore lúc bình minh", "a colonial-style government building in Singapore at dawn, palm trees and empty steps"),
 ("a6_11_bench_conversation", [119, 120], "Hai người trò chuyện trên ghế đá công viên đêm", "two people silhouettes sitting on a park bench at night talking, city lights beyond the trees"),
 ("a6_12_boxes_touching_light", [121, 122], "Những chiếc hộp chạm nhau, ánh sáng tràn qua khe", "three wooden boxes pushed together on a dark desk, light spilling out where their edges touch"),
 ("a6_13_closing_server_dawn", [123], "Sảnh máy chủ lúc bình minh, khép lại câu chuyện", "the AI server hall at dawn, first grey light entering from a high window, the rows of racks quiet"),
]
LONG_ENDCARD = ("endcard_closed_dossier", "Thẻ kết: hồ sơ đóng trên bàn tối (chữ AMBER EYES do Pillow vẽ, H12)",
                "a closed dark leather dossier on a desk under a single lamp, an owl figurine beside it, large empty dark space in the center")

# TikTok 9:16 — shot theo jh_shots.py tk (đánh số toàn bộ 1..79)
TK = [
 ("tk1_01_hearing_witness", [1, 2], "Bàn nhân chứng điều trần, bóng lưng người đàn ông", "back view of an older man silhouette at a witness table in a grand hearing room, raised dais looming above"),
 ("tk1_02_rings_letter", [3], "Nhẫn cưới cạnh lá thư trắng", "two worn wedding rings beside a folded blank letter on a dark desk under lamplight"),
 ("tk1_03_dais_lawmakers", [4, 5], "Nghị sĩ trên bục nhìn xuống", "lawmaker silhouettes on a tall curved dais seen from below, stern and shadowed"),
 ("tk1_04_phone_comment", [6], "Điện thoại sáng trong tay người đọc", "a hand holding a phone with a blank glowing screen in a dark bedroom"),
 ("tk1_05_closed_door_light", [7, 8], "Cánh cửa đóng, ánh sáng dưới khe", "a hand stopped before knocking on a closed door, light leaking underneath"),
 ("tk1_06_fogged_mirror", [9], "Gương mờ hơi nước", "a fogged mirror with a vague human silhouette reflected"),
 ("tk2_01_penthouse_window", [10, 11], "Bóng người bên cửa kính tầng thượng", "a lone businessman silhouette at a penthouse window over a glittering night city"),
 ("tk2_02_psych_study", [12, 13], "Phòng chuyên gia tâm lý", "a psychologist's study with an empty armchair and a closed blank notebook"),
 ("tk2_03_yes_men_table", [14], "Bàn họp toàn người gật đầu", "a boardroom of silhouettes all bowing their heads toward one man at the head of the table"),
 ("tk2_04_poker_chips", [15], "Phỉnh cược trên bàn họp", "tall stacks of poker chips and dice on a polished boardroom table"),
 ("tk2_05_late_worker", [16], "Người làm việc khuya một mình", "a man working alone at a desk in an empty office after midnight, blank monitor glow"),
 ("tk2_06_spotlight_stage", [17, 18], "Bóng người dưới đèn rọi, khán phòng trống", "a single figure on a huge stage under one spotlight, empty seats in darkness"),
 ("tk3_01_three_boxes", [19, 20, 21], "Ba chiếc hộp tách biệt", "three closed wooden boxes on a long dark desk, each in its own beam of light"),
 ("tk3_02_focused_executive", [22], "Người điều hành tập trung, các vùng khác chìm tối", "an executive silhouette at a desk lit in a tight circle, the rest of the room swallowed by darkness"),
 ("tk3_03_unasked_door", [23], "Câu hỏi không đặt ra: cánh cửa không mở", "a closed door at the end of a corridor that no one approaches, a figure turning away from it"),
 ("tk3_04_cafe_two_commenters", [24, 25], "Hai người trò chuyện bên bàn cà phê", "two people silhouettes talking across a cafe table at night, rain on the window"),
 ("tk3_05_empty_head_chair", [26], "Ghế chủ toạ trống", "a boardroom with an empty head chair caught in pale light"),
 ("tk3_06_endcard", [27], "Khung kết clip", "a closed dark dossier on a desk under a single lamp, an owl figurine, large empty dark space in the upper half"),
 ("tk4_01_two_doors", [28], "Hai cánh cửa, một mở một đóng", "two doors side by side in darkness, one closed, one ajar with light"),
 ("tk4_02_singapore_datacenter", [29], "Singapore đêm và trung tâm dữ liệu", "a massive windowless data center building in front of the Singapore skyline at night"),
 ("tk4_03_sealed_folder", [30], "Tập hồ sơ niêm phong trên bàn", "a sealed blank government folder with a wax seal on a dark desk"),
 ("tk4_04_balance_scale", [31], "Cân hai đĩa", "an antique balance scale perfectly level in darkness"),
 ("tk4_05_two_over_blueprints", [32, 33], "Hai bóng người xem bản vẽ máy chủ", "a man and a woman silhouette leaning over blank server rack blueprints under a lamp"),
 ("tk4_06_doors_chosen", [34], "Dãy cửa, một cửa được đánh dấu bằng ánh sáng", "a corridor of doors, one of them lit from behind as if chosen in advance"),
 ("tk4_07_magnifier_folder", [35], "Kính lúp trên hồ sơ trống", "a magnifying glass on an open blank dossier"),
 ("tk4_08_train_phone", [36], "Người phụ nữ đọc điện thoại trên tàu đêm", "a woman silhouette on a night train reading a glowing blank phone"),
 ("tk4_09_forked_road", [37], "Ngã rẽ trong sương", "a misty road splitting into two paths under a single lamp"),
 ("tk4_10_endcard", [38], "Khung kết clip", "a closed dark dossier and an owl figurine under a green banker lamp, empty dark space above"),
 ("tk5_01_vault_keyhole", [39], "Két sắt rò sáng qua lỗ khoá", "a steel vault door with light leaking through the keyhole"),
 ("tk5_02_newspaper_kiosk", [40], "Sạp báo dưới mưa", "a newspaper kiosk in night rain with stacks of blank newspapers"),
 ("tk5_03_rooftop_watcher", [41, 42], "Người quan sát trên sân thượng", "a silhouette on a rooftop watching a lit tower through binoculars"),
 ("tk5_04_taipei_flash", [43], "Phố Đài Bắc, ánh flash xa", "a Taipei night street with scooters and lanterns, a distant camera flash catching two silhouettes"),
 ("tk5_05_boxes_touching", [44], "Các hộp chạm vào nhau", "three wooden boxes pushed together, light spilling from their touching edges"),
 ("tk5_06_glass_meeting_room", [45, 46], "Phòng họp kính, hai người bước vào", "a glass-walled meeting room, a man and woman silhouette entering, a team waiting"),
 ("tk5_07_endcard", [47], "Khung kết clip", "a closed dark dossier tied with string beside an owl figurine, rain on a window behind, empty dark space above"),
 ("tk6_01_plaza_phones", [48], "Đám đông cầm điện thoại sáng", "a night plaza crowd holding up glowing blank phones like candles"),
 ("tk6_02_hourglass", [49], "Đồng hồ cát trên bàn", "an hourglass running on a dark executive desk"),
 ("tk6_03_port_crates", [50], "Cảng container, kiện chip niêm phong", "a container port at night with sealed hardware crates under floodlights"),
 ("tk6_04_stylus_sign", [51], "Ký bằng bút cảm ứng", "a hand signing with a stylus on a blank tablet"),
 ("tk6_05_open_office", [52], "Nhân viên nhìn về văn phòng kính trống", "employees silhouettes at desks turned toward an empty lit glass corner office"),
 ("tk6_06_founders_workshop", [53], "Xưởng khởi nghiệp thuở đầu", "a cramped startup workshop with circuit boards under a single lamp"),
 ("tk6_07_kitchen_parent", [54], "Phụ huynh lo lắng bên bàn bếp", "a parent silhouette at a kitchen table late at night with a blank laptop"),
 ("tk6_08_halo_figure", [55], "Vầng sáng sau lưng người trên sân khấu", "a figure silhouette on a stage with a huge circular halo of backlight"),
 ("tk6_09_two_windows", [56, 57], "Hai ô cửa, hai người cầm điện thoại", "two apartment windows at night stacked vertically, a person in each holding a glowing blank phone"),
 ("tk6_10_endcard", [58], "Khung kết clip", "a stack of closed dark dossiers on a shelf with an owl figurine on top, a beam of moonlight, empty dark space above"),
 ("tk7_01_hearing_mic", [59, 60], "Cận cảnh micro điều trần", "an extreme close-up of a hearing microphone with red light on, blurred dais behind"),
 ("tk7_02_dais_above", [61], "Bục nghị sĩ nhìn xuống nhân chứng", "lawmaker silhouettes on a high dais looking down at a lone witness"),
 ("tk7_03_capitol_dusk", [62], "Mái vòm Quốc hội lúc chạng vạng", "a domed capitol building at dusk under heavy clouds"),
 ("tk7_04_tv_camera", [63], "Máy quay truyền hình ở phòng điều trần", "a broadcast camera in the foreground aimed at a lit hearing room"),
 ("tk7_05_factory_phone", [64], "Công nhân đọc điện thoại giờ nghỉ", "a factory worker on a break reading a glowing blank phone by a paused assembly line"),
 ("tk7_06_therapy_couch", [65], "Phòng trị liệu trống", "an empty therapy room with a couch and a small clock"),
 ("tk7_07_two_hands", [66], "Hai bàn tay vươn về nhau", "two hands reaching toward each other across a dark table"),
 ("tk7_08_crowd_defending", [67], "Đám đông đứng chắn trước một bóng người", "a crowd of silhouettes standing shoulder to shoulder in front of a single figure, facing outward"),
 ("tk7_09_two_podiums", [68, 69], "Hai bục phát biểu dưới hai luồng đèn", "two empty podiums facing different directions, each under its own spotlight"),
 ("tk8_01_rail_tracks", [70], "Ba đường ray toả ra", "three railway tracks branching apart at night, signal lamps in fog"),
 ("tk8_02_board_new_chairs", [71], "Ghế mới quanh ghế chủ toạ", "a boardroom with new chairs placed close around the head chair"),
 ("tk8_03_security_room", [72], "Phòng an ninh với dãy màn hình", "a security officer before a wall of blank glowing monitors"),
 ("tk8_04_storm_capitol", [73], "Mây bão trên Quốc hội", "storm clouds and distant lightning over a domed capitol"),
 ("tk8_05_jacket_chair", [74], "Áo khoác vắt trên ghế trống", "a dark jacket draped over an empty executive chair at dawn"),
 ("tk8_06_singapore_gov", [75], "Toà nhà công quyền Singapore lúc bình minh", "a colonial-style Singapore government building at dawn with palm trees"),
 ("tk8_07_house_window", [76], "Ngôi nhà một ô cửa sáng", "a quiet house at night with one lit window"),
 ("tk8_08_bench_talk", [77], "Hai người trên ghế đá công viên", "two silhouettes on a park bench at night talking"),
 ("tk8_09_boxes_light", [78], "Những chiếc hộp chạm nhau", "wooden boxes touching on a desk, light spilling from the seams"),
 ("tk8_10_endcard", [79], "Khung kết clip", "a closed dark dossier in an archive drawer being slid shut, an owl figurine on the cabinet, empty dark space above"),
]

# QC mắt 05/12/2026: 24 ảnh sinh lần 1 lỗi (chữ/số/logo AI vẽ, mặt lộ nét, viền sáng). Prompt cảnh viết lại để BỎ hẳn
# yếu tố gây chữ (biển, kiosk, đồng hồ số, nhãn) thay vì chỉ thêm "no text" (A11 #164/#171: phủ định không đủ).
OVERRIDE = {
 "a1_03_senate_hearing_wide": "a wide symmetrical view of a grand legislative hearing room filling the entire frame edge to edge, an empty witness table with two microphones facing a raised curved dais, heavy dark drapes and marble columns, deep shadow in all four corners, no light borders",
 "a4_13_founders_workshop": "a cramped early-days startup workshop, circuit boards and soldering tools on a cluttered bench under a single lamp, a man seen from behind, bare plain walls with nothing pinned on them, dark edges on all sides",
 "a3_04_two_over_blueprints": "two silhouettes leaning together over blank unmarked rolled paper plans spread on a table, a lamp between them, both faces completely hidden in shadow, plain bare wall behind",
 "a6_12_boxes_touching_light": "three plain wooden boxes pushed together on a dark desk, light spilling from where their edges touch, only a pair of hands visible at the edge, no face and no head in the frame",
 "endcard_closed_dossier": "a closed dark leather dossier and an owl figurine on an empty desk under a single lamp, an empty chair pushed back, a large empty dark wall behind, nobody present",
 "a3_08_bed_tablet_reader": "a man silhouette sitting up in bed in a dark room, seen from behind and above his shoulder, reading a tablet with a blank glowing screen, his face turned away and hidden, dark edges on all sides",
 "a4_02_office_door_reopens": "a heavy office door swinging back open, warm light flooding into a dark executive office, a silhouette in the doorway, dark frame edges on all sides",
 "a4_03_port_chip_crates": "a container port at night, plain brown cardboard crates shrink-wrapped on a pallet under floodlights, a forklift seen only as a dark silhouette with a completely plain body, customs inspector silhouettes in the distance, every surface blank",
 "a3_09_wet_kiosk_newspapers": "a bare concrete floor under a single hanging bulb with tall bundles of plain blank grey paper tied with string, a man silhouette standing far behind in the dark, an empty plain dark background with no walls and nothing else but the paper",
 "a4_07_taipei_street_flash": "two small silhouettes walking across a wide wet empty plaza at night, plain round paper lanterns strung overhead, a single distant camera flash, far background only a dark skyline of plain unlit towers, nothing printed anywhere",
 "a5_07_tv_camera_hearing": "view from behind a camera operator's dark silhouette looking across a dark room toward one distant lit hearing room on a single blank glowing screen, no other screens, no equipment markings",
 "a6_03_therapist_chair_clock": "a therapist's armchair and an empty client armchair facing each other, a small candle and a tissue box on a side table between them, bare plain wall behind, early morning light",
 "tk3_04_cafe_two_commenters": "two people silhouettes talking across a small cafe table at night, rain on a tall window behind them, a plain dark wall above the window with no sign",
 "tk3_05_empty_head_chair": "a boardroom with an empty high-backed head chair seen from behind under a single beam of pale light, deep shadow filling the top and bottom of the frame, no light borders",
 # 07/12/2026 — H26: 5 nen 9:16 bi FLUX ve chu gia (soi zoom 3-6x tren file thanh).
 # Sua o day (khong sua truc tiep file .json) de chay lai jh_bg_plan.py van tao dung prompt.
 # Quy tac: BO tu kich hoat chu (city/skyline/desk/paper/document/circuit board/laptop screen)
 # va MO TA be mat troi bang tu thuan (blank/plain/unmarked/empty). Khong them tu cam.
 "tk2_01_penthouse_window": "a lone businessman silhouette standing at a tall floor-to-ceiling window at night, beyond the glass a smooth dark field of soft blurred amber bokeh lights, his faint reflection in the glass, bare dark interior wall",
 "tk3_01_three_boxes": "three separate closed plain wooden boxes standing in a row on a bare dark desk, each box isolated inside its own narrow cone of light from above, deep darkness separating the three boxes, empty dark space above them, seen from a slightly low angle",
 "tk4_02_singapore_datacenter": "a massive windowless tower with a completely plain blank facade of smooth flat panels, seen from a dark rooftop terrace at night, two silhouettes beside it, the background a soft field of blurred amber bokeh lights",
 "tk6_02_hourglass": "an hourglass with fine sand running on a completely bare dark executive desk, one hand resting flat on the empty desk surface, plain empty dark background",
 "tk6_06_founders_workshop": "a cramped early startup workshop at night, a man seen from behind working at a bare empty metal workbench, only plain smooth gears coiled cables and simple metal parts lying on it, the workbench surface otherwise completely empty, bare plain walls, a single hanging lamp, dark edges on all sides",
 "tk4_03_sealed_folder": "a closed blank dossier folder tied with string on a dark desk, nothing written on it, no hands, no person, a single lamp",
 "tk4_07_magnifier_folder": "an extreme close-up of a magnifying glass lying on a blank cream sheet of dossier paper, the paper completely blank and unlined, no person, dark desk",
 "tk5_02_newspaper_kiosk": "a wet empty street at night in the rain between two bare dark brick walls with no shopfronts, tall bundles of plain blank grey paper stacked on the pavement beside a lamp post, a man silhouette under the streetlamp, no signs, no billboards, no storefronts",
 "tk5_04_taipei_flash": "a lone silhouette and a second small silhouette on a wide wet empty plaza at night, plain round paper lanterns strung overhead, a single distant camera flash, far background only a dark skyline of plain unlit towers, nothing printed anywhere",
 "tk5_05_boxes_touching": "a man silhouette seen from behind at a plain desk, in front of him three plain unmarked wooden boxes pushed together with light spilling from where their edges touch, his head clearly in frame with the face hidden in shadow, dark edges on all sides",
 "tk8_06_singapore_gov": "a colonial-style government building at dawn with a completely plain blank facade and no signboard, palm trees, empty steps",
 "tk1_06_fogged_mirror": "a fogged mirror with a vague blurred human silhouette reflected, a plain blank sheet of paper on a dark desk below",
 "tk7_01_hearing_mic": "an extreme close-up of a microphone with a red glowing light and a hand resting beside it, the background fully black with soft out-of-focus lights",
 "tk6_04_stylus_sign": "a close-up of a hand signing with a stylus on a tablet whose screen is a plain glowing blank rectangle with nothing on it, the person's head completely out of frame, dark background",
}

def build(table, shots, prefix, ar, per_clip_key=None):
    by = {s["shot"]: s for s in shots}
    jobs, rows, used = [], [], set()
    for name, ids, desc, scene in table:
        scene = OVERRIDE.get(name, scene)
        name = f"{prefix}_{name}"
        sents = [x for i in ids for x in by[i]["sentences"]]
        used.update(ids)
        jobs.append({"name": name, "shots": ids, "sentences": ",".join(sents), "desc": desc,
                     "prompt": scene_only(scene), "prompt_full": prompt(scene, ar), "aspect": ar})
        for i in ids:
            s = by[i]
            rows.append((i, s["sentences"][0] + (".." + s["sentences"][-1] if len(s["sentences"]) > 1 else ""),
                         s["role"], s["dur"], name, s["text"]))
    rows.sort()
    missing = sorted(set(by) - used)
    dup = len(used) != sum(len(t[1]) for t in table)
    viol = [(j["name"], len(j["shots"]), round(sum(by[i]["dur"] for i in j["shots"]), 1))
            for j in jobs if len(j["shots"]) > 3 or sum(by[i]["dur"] for i in j["shots"]) > 30]
    prompts_unique = len({j["prompt"] for j in jobs})  # phần cảnh (kernel tự thêm STYLE/MOOD/NEG)
    return jobs, rows, {"shots": len(by), "bg": len(jobs), "shot_per_bg": round(len(by) / len(jobs), 2),
                        "missing_shots": missing, "dup_shot": dup, "h22_viol": viol,
                        "prompt_unique": f"{prompts_unique}/{len(jobs)}"}


def write_md(path, title, rows, stats, endcard=None):
    L = [f"# {title}", "", "*Sinh tự động bởi `.work/jh_bg_plan.py` · mã câu TẠM (đánh lại khi chạy `parse_kichban.py`) · "
         "thời lượng ƯỚC (3,6 tiếng/s + 0,45 s nghỉ) — thời lượng thật lấy từ timeline sau khi đọc giọng (H14)*", "",
         "| Chỉ số | Giá trị |", "|---|---|"]
    for k, v in stats.items():
        L.append(f"| {k} | {v} |")
    L += ["", "| Shot | Câu | Vai | Ước (s) | Nền | Lời (rút gọn) |", "|---:|---|---|---:|---|---|"]
    for i, ids, role, d, bg, text in rows:
        t = text.replace("|", "/")
        L.append(f"| {i} | `{ids}` | {role} | {d} | `{bg}` | {t[:90]}{'…' if len(t) > 90 else ''} |")
    if endcard:
        L.append(f"| kết | — | — | 6,0 | `{endcard}` | Thẻ kết HỒ SƠ · AMBER EYES (Pillow, H12) |")
    path.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ls = S.long_sentences()
    for s in ls:
        s["k"] = (s["act"], s["turn"])
    lshots = S.shots(ls, "k", S.MAXSHOT)
    # gộp shot cuối < 3 s vào shot trước (H10: shot >= 3 s)
    if lshots[-1]["dur"] < 3:
        a, b = lshots[-2], lshots.pop()
        a["sentences"] += b["sentences"]; a["dur"] = round(a["dur"] + b["dur"], 2); a["text"] += " " + b["text"]
    jobs, rows, st = build(LONG, lshots, "jh", "16:9")
    end = {"name": "jh_" + LONG_ENDCARD[0], "shots": ["endcard"], "sentences": "", "desc": LONG_ENDCARD[1],
           "prompt": scene_only(OVERRIDE["endcard_closed_dossier"]), "prompt_full": prompt(OVERRIDE["endcard_closed_dossier"], "16:9"), "aspect": "16:9"}
    jobs.append(end); st["bg"] += 1; st["note"] = "+1 nền thẻ kết riêng (H12/H22)"
    (ROOT / ".work/bg_jobs_jh.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    write_md(OUT_LONG / "Bang_Shot_Anh_JensenHuang.md", "BẢNG SHOT ↔ ẢNH — TẬP DÀI TIN NÓNG JENSEN HUANG (16:9)",
             rows, st, end["name"])
    print("LONG", json.dumps(st, ensure_ascii=False))

    ts = S.tk_sentences()
    for s in ts:
        s["k"] = s["clip"]
    tshots = S.shots(ts, "k", 8.5)
    tjobs, trows, tst = build(TK, tshots, "jhtk", "9:16 vertical")
    (ROOT / ".work/bg_jobs_jh_tk.json").write_text(json.dumps(tjobs, ensure_ascii=False, indent=1), encoding="utf-8")
    write_md(OUT_TK / "Bang_Shot_Anh_Clip_JensenHuang.md", "BẢNG SHOT ↔ ẢNH — 8 CLIP TIKTOK JENSEN HUANG (9:16)", trows, tst)
    print("TK", json.dumps(tst, ensure_ascii=False))
    ok = not (st["missing_shots"] or st["dup_shot"] or st["h22_viol"] or tst["missing_shots"] or tst["dup_shot"] or tst["h22_viol"])
    print("KET QUA:", "DAT" if ok else "TRUOT")
    sys.exit(0 if ok else 1)
