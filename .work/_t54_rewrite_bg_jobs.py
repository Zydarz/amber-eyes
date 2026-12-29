# -*- coding: utf-8 -*-
"""Viết lại bg_jobs_tap54.json theo kịch bản 26/12/2026 (301 câu). Giữ ảnh cũ nếu hợp nghĩa (R), job mới (N).
Chạy: py -3 .work/_t54_rewrite_bg_jobs.py   (bản cũ: .work/_cu/bg_jobs_tap54_20261222_old240.json)"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).parent
OLD = json.load(open(W / "_cu" / "bg_jobs_tap54_20261222_old240.json", encoding="utf-8"))
import importlib.util
spec = importlib.util.spec_from_file_location("q", W / "qc_bg_mapping.py"); q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
IDS = [s["id"] for e in q.pk.parse_file(q.script_file(54)) for s in (e.get("sentences") or [])]
P = "Noir graphic novel illustration, "
JOBS = []
def rng(a, b):
    i, j = IDS.index(a), IDS.index(b); return IDS[i:j + 1]
def R(idx, a, b=None):
    o = OLD[idx - 1]; JOBS.append(dict(name=o["name"], act=int(a[0]), sentences=",".join(rng(a, b or a)), desc=o["desc"], prompt=o["prompt"], reuse=idx))
SEQ = {}
def N(a, b, slug, desc, prompt):
    act = int(a[0]); SEQ[act] = SEQ.get(act, 50) + 1
    JOBS.append(dict(name=f"t54_a{act}_{SEQ[act]}_{slug}", act=act, sentences=",".join(rng(a, b or a)), desc=desc, prompt=prompt))
NT = " No people, no lettering, nothing written anywhere."
# ---------------- HỒI 1
R(1, "1.02#1", "1.02#2"); R(2, "1.02#3"); R(3, "1.02#4", "1.02#5")
N("1.02#6", "1.02#7", "adult_ed_computer_classroom_1990s", "Phòng máy vi tính thập niên 1990 của lớp giáo dục người lớn, màn hình be cũ, ghế trống.", "Empty 1990s computer classroom with beige CRT monitors showing only dim blank glow, rows of wooden desks, winter dusk through tall windows, unfamiliar new city feeling." + NT)
N("1.02#8", "1.02#9", "lone_road_leaving_village_toward_city_lights", "Con đường quê dẫn về ánh đèn thành phố xa, chỉ có một bóng người mang túi nhỏ đi xa dần.", "A rural dirt road at winter dusk leading toward distant glowing city lights, tiny distant silhouette of a young traveler with a small bag walking away seen from far behind, long cold shadows." + NT)
N("1.03#1", "1.03#1", "blank_case_folder_open_under_lamp_who_is_she", "Hồ sơ mở với trang giấy trắng dưới đèn bàn, câu hỏi nạn nhân là ai.", "Open case folder with completely blank pages and an empty photo frame beside it under a single desk lamp, dark investigator's desk." + NT)
R(4, "1.03#2")
N("1.03#3", "1.03#4", "clothesline_hand_me_down_coat_winter_farmyard", "Dây phơi sân nhà nông với những bộ đồ cũ và một chiếc áo khoác đỏ sờn.", "Winter farmyard clothesline with worn patched hand-me-down clothes and a faded red wool coat hanging among them, frost on the ground, no people." + NT)
R(5, "1.03#5", "1.03#6")
N("1.03#7", "1.03#8", "exam_hall_desks_rain_window_two_failed_attempts", "Phòng thi trống với bàn gỗ và tờ giấy thi trắng, mưa ngoài cửa sổ.", "Empty old exam hall with wooden desks and blank exam sheets, rain streaking tall windows, grey disappointed mood." + NT)
N("1.03#9", "1.03#10", "university_gate_open_morning_light_rare_door", "Cổng đại học mở rộng trong ánh sáng buổi sáng, cánh cửa hiếm hoi mở ra.", "Old stone university gate standing open in soft morning light, warm glow beyond, rural dirt road leading to it, hopeful mood." + NT)
N("1.04#1", "1.04#2", "girl_reading_by_farmhouse_window_lamp_silhouette", "Bóng cô gái đọc sách bên cửa sổ nhà quê dưới ngọn đèn nhỏ.", "Faceless silhouette of a young girl reading beside a small farmhouse window with a warm lamp, winter night outside, quiet introverted mood." + NT)
N("1.04#3", "1.04#5", "single_seat_long_canteen_table_groups_blurred", "Một chỗ ngồi đơn độc ở dãy bàn dài căng tin, nhóm đông mờ xa.", "Campus canteen with a long table where one lone empty seat sits apart, distant blurred groups of students, cool grey light." + NT)
R(8, "1.06#1", "1.06#2"); R(9, "1.06#3", "1.06#4"); R(12, "1.06#5")
N("1.06#6", "1.06#7", "two_nearly_identical_evening_streets_one_day_apart", "Hai con phố chập tối gần giống nhau cạnh nhau, lệch nhau một ngày.", "Two nearly identical winter evening streets side by side separated by a thin dark line, slightly different lamp glow, symbol of a one-day discrepancy." + NT)
N("1.06#8", "1.06#8", "red_wool_coat_on_dormitory_hook", "Chiếc áo khoác đỏ treo trên móc cửa phòng ký túc xá.", "A red wool coat hanging on a hook behind a dormitory door, dim warm bulb, plain concrete wall." + NT)
N("1.06#9", "1.06#9", "single_red_lantern_light_lost_in_evening_crowd", "Một đốm đèn đỏ nhỏ lẫn trong dòng người chiều đông mờ nhòe.", "Winter evening street crowd of anonymous silhouettes seen from behind, blurred bicycles, a single small red light glowing and fading among them." + NT)
N("1.07#1", "1.07#2", "blank_notice_board_wall_reward_notice_pinned", "Bảng tin trống với một tờ thông báo trắng ghim lệch.", "Station wall notice board with one completely blank pale paper pinned crookedly, cold fluorescent light, nothing written." + NT)
N("1.07#3", "1.07#4", "dorm_bunk_rumpled_blanket_curtain_light_two_days", "Giường ký túc xá chăn nhàu, ánh sáng nhạt qua rèm trong nhiều giờ.", "Dormitory bunk bed with rumpled blanket, pale daylight leaking through drawn curtains, quiet stillness, no people." + NT)
N("1.07#5", "1.07#6", "two_plain_pocket_watches_side_by_side_desk_lamp", "Hai chiếc đồng hồ bỏ túi mặt trơn đặt cạnh nhau dưới đèn bàn.", "Two plain vintage pocket watches without numerals lying side by side on an investigator's desk under a lamp, hands at slightly different positions, symbol of timeline conflict." + NT)
N("1.07#7", "1.07#8", "unsent_letter_on_desk_pen_lamp_dorm", "Lá thư viết dở trên bàn học, cây bút và ngọn đèn nhỏ.", "A single completely blank smooth cream sheet of paper with no marks at all lying beside a fountain pen on a dormitory desk under a small lamp, plain unmarked envelope, blank and unmarked with no writing at all." + NT)
R(14, "1.07#9"); R(15, "1.07#10", "1.07#11"); R(17, "1.07#12", "1.07#13"); R(19, "1.07#14", "1.07#15"); R(36, "1.07#16", "1.07#17")
N("1.08#1", "1.08#2", "village_farmhouse_window_glow_unaware_winter_night", "Ô cửa nhà quê sáng đèn trong đêm đông, gia đình chưa hay biết.", "Distant farmhouse window glowing warm in a dark snowy winter village at night, peaceful and unaware, no people." + NT)
R(23, "1.08#3", "1.08#4")
N("1.08#5", "1.08#6", "guesthouse_father_back_turned_holding_paper_lamp", "Bóng người cha quay lưng trong phòng khách trọ, cầm tờ giấy dưới ngọn đèn.", "Faceless silhouette of an older man seen from behind in a bare guesthouse room holding a paper under a single lamp, cold window, heavy silence." + NT)
N("1.08#7", "1.08#7", "closed_heavy_door_end_of_empty_corridor", "Cánh cửa nặng đóng kín ở cuối hành lang vắng.", "Long empty institutional corridor ending in a closed heavy door, cold pale light, a bench to one side." + NT)
N("1.08#8", "1.08#9", "bus_window_snowy_fields_decades_of_waiting", "Cửa kính xe khách nhìn ra cánh đồng tuyết trên đường về quê.", "Interior of a long-distance bus at dawn, frosted window showing snowy fields, empty seats, melancholy waiting mood." + NT)
R(29, "1.08#10", "1.09#1"); R(27, "1.09#2", "1.09#3")
N("1.09#4", "1.09#5", "hanging_receiver_phone_booth_night_street", "Ống nghe treo lơ lửng trong bốt điện thoại đêm.", "Plain public phone booth at night on an empty street with the receiver left dangling, pool of cold light, rain on glass, booth panels and nearby walls completely plain, blank and unmarked with no signs, no stickers, no advertising panels, no writing at all." + NT)
R(31, "1.10#1", "1.10#2"); R(35, "1.10#3"); R(30, "1.10#4", "1.10#5"); R(32, "1.10#6", "1.10#7"); R(34, "1.11#1", "1.11#3")
# ---------------- HỒI 2
R(37, "2.02#1", "2.02#2"); R(38, "2.02#3"); R(41, "2.02#4", "2.02#5"); R(52, "2.02#6", "2.02#7"); R(43, "2.02#8")
R(45, "2.03#1", "2.03#2"); R(47, "2.03#3", "2.03#5"); R(46, "2.03#6")
N("2.03#7", "2.03#8", "two_blank_portrait_frames_two_possible_profiles", "Hai khung chân dung trống đặt cạnh nhau, hai chân dung khả dĩ.", "Two empty ornate portrait frames side by side on a dark wall, each lit differently, no image inside, symbol of two possible profiles." + NT)
N("2.04#1", "2.04#2", "city_street_grid_search_shaded_blocks_no_origin", "Bản đồ lưới phố với nhiều khối được tô đã rà soát nhưng không thấy điểm xuất phát.", "Aerial view of a dense winter city street grid with many blocks softly shaded as searched, one dark unexplained center, cold blue haze." + NT)
N("2.04#3", "2.04#4", "half_drawn_map_blank_beginning_unknown_start", "Tấm bản đồ chỉ vẽ nửa, nửa còn lại trắng, nơi bắt đầu chưa biết.", "A large sheet of aged paper shaded only on its right half with a dotted route ending at the right edge, the left half completely blank, no labels and no writing on the map at all, lamp light on a desk." + NT)
N("2.04#5", "2.04#6", "open_book_first_chapters_torn_out_lamp", "Cuốn sách mở với những trang đầu bị xé mất, ngọn đèn bàn.", "Old thick book lying open with ragged torn-out page stubs at the front, the visible pages completely blank smooth cream paper with no writing at all, lamp light on a dark desk." + NT)
N("2.05#1", "2.05#2", "red_thread_between_two_blank_cards_cut", "Sợi chỉ đỏ nối hai tấm thẻ trống đã bị cắt đứt.", "Corkboard with two completely blank cards joined by a red thread that has been cut, dim lamp, noir mood." + NT)
R(64, "2.05#3", "2.05#5"); R(55, "2.06#1"); R(57, "2.06#2", "2.06#3"); R(61, "2.06#4", "2.06#5")
N("2.06#6", "2.06#7", "corridor_many_doors_only_one_lit_keeping_options_open", "Hành lang nhiều cửa, chỉ một cửa sáng, giữ nhiều giả thuyết.", "Long dim corridor with many closed doors, only one softly lit, symbol of keeping many hypotheses open." + NT)
R(63, "2.06#8", "2.06#9"); R(65, "2.07#1", "2.07#2"); R(66, "2.07#3", "2.07#4"); R(67, "2.07#5", "2.07#6"); R(69, "2.07#7", "2.07#8")
N("2.08#1", "2.09#1", "chalk_line_threshold_across_dark_floor_doorway", "Vạch phấn ngang sàn tối trước ngưỡng cửa, ranh giới bị bước qua.", "A single chalk line across a dark wooden floor in front of an open doorway with faint light beyond, symbol of crossing a boundary." + NT)
N("2.09#2", "2.09#3", "closed_door_dim_hallway_slammed_rejection", "Cánh cửa đóng sập ở cuối hành lang mờ, lời từ chối.", "Dim apartment hallway with a door firmly shut, cold light spilling underneath, symbol of rejection and hurt pride." + NT)
N("2.09#4", "2.09#5", "dark_room_ceiling_lamp_sleepless_imagination", "Căn phòng tối với bóng đèn trần, trí tưởng tượng thức trắng.", "Dark small room seen from the floor with a bare ceiling bulb glowing, long shadows, symbol of obsessive imagination, no people." + NT)
N("2.09#6", "2.09#7", "floor_tape_boundary_line_receding_step_by_step", "Vạch ranh giới trên sàn lùi dần từng bước.", "Several parallel tape lines on a concrete floor each a little farther back, symbol of a boundary receding step by step, cold light." + NT)
R(44, "2.09#8")
N("2.09#9", "2.10#1", "two_diverging_paths_into_fog_unknown_which", "Hai lối đi tách ra trong sương, chưa biết lối nào.", "Two paths diverging into thick winter fog under dim lamps, symbol of not knowing which path is true." + NT)
N("2.10#2", "2.10#3", "two_roads_converging_crossroads_fog_night", "Hai con đường hội tụ ở một ngã tư sương đêm.", "Two narrow roads converging at a foggy night crossroads under a single streetlight, symbol of paths intersecting." + NT)
# ---------------- HỒI 3
R(80, "3.02#1", "3.02#2"); R(81, "3.02#3", "3.02#4"); R(71, "3.02#5", "3.02#6")
N("3.03#1", "3.03#2", "two_tea_cups_small_table_warm_lamp_trust", "Hai tách trà trên bàn nhỏ dưới đèn ấm, lòng tin có sẵn.", "Two steaming tea cups on a small dormitory table under a warm lamp, one cup near each chair, symbol of familiarity and trust, no people." + NT)
R(83, "3.03#3", "3.03#4"); R(13, "3.03#5", "3.03#7"); R(6, "3.04#1", "3.04#2")
N("3.04#3", "3.04#5", "park_bench_under_lamp_two_empty_seats_night", "Ghế đá dưới đèn đêm, hai chỗ trống, người cần ai đó lắng nghe.", "Empty park bench under a single streetlamp on a cold night with a space for two, falling leaves, solitary mood." + NT)
N("3.05#1", "3.05#3", "trophy_case_university_hallway_polished_glow", "Tủ kính thành tích trong hành lang đại học sáng bóng, hào quang.", "Polished glass trophy case in a university hallway with warm halo-like light, empty shelves and plain medals, symbol of the halo effect." + NT)
R(84, "3.05#4", "3.05#6"); R(87, "3.05#7"); R(85, "3.05#8", "3.05#9")
R(94, "3.06#1", "3.07#2"); R(95, "3.07#3", "3.07#4"); R(93, "3.07#5", "3.07#6"); R(131, "3.08#1", "3.08#2"); R(92, "3.08#3", "3.08#4")
N("3.08#5", "3.08#6", "dusk_bench_two_distant_silhouettes_too_close_too_fast", "Hai bóng người ngồi sát nhau trên ghế đá lúc chạng vạng, thân thiết quá nhanh.", "Dusk park bench with exactly two faceless dark silhouettes sitting side by side pressed unusually close together, long shadows, uneasy mood." + NT)
N("3.08#7", "3.08#7", "private_room_door_ajar_lamplit_corridor", "Cánh cửa phòng riêng hé mở trên hành lang sáng đèn.", "Narrow corridor with a private room door slightly ajar and warm lamp light spilling out, uneasy invitation." + NT)
N("3.08#8", "3.08#9", "glass_of_water_untouched_on_table_polite_refusal", "Ly nước đặt nguyên trên bàn, lời từ chối nhỏ.", "A single glass of water untouched on a wooden table beside an empty chair, soft side light, symbol of a small refusal." + NT)
N("3.08#10", "3.08#11", "open_gate_path_leaving_freely_soft_light", "Cổng mở và con đường ánh sáng nhẹ, quyền được rời đi.", "Open iron gate with a clear road beyond lit by soft light, symbol of the right to leave freely." + NT)
R(97, "3.09#1", "3.09#2"); R(98, "3.09#3", "3.09#4"); R(99, "3.09#5"); R(100, "3.09#6", "3.09#7"); R(101, "3.10#1", "3.10#2")
# ---------------- HỒI 4
R(103, "4.02#1", "4.02#2"); R(106, "4.02#3"); R(108, "4.02#4"); R(107, "4.02#5")
N("4.02#6", "4.02#6", "empty_1990s_lab_bench_dusty_glassware", "Bàn thí nghiệm thập niên 1990 trống, dụng cụ thủy tinh phủ bụi.", "Empty 1990s laboratory bench with dusty glassware and an old unplugged machine, dim winter light, symbol of limited DNA technology." + NT)
R(109, "4.02#7"); R(110, "4.03#1", "4.03#2"); R(111, "4.03#3"); R(112, "4.03#4"); R(117, "4.03#5"); R(116, "4.03#6"); R(118, "4.03#7", "4.03#8")
N("4.04#1", "4.04#2", "sea_of_uniformed_caps_from_behind_snowy_square", "Biển mũ cảnh sát nhìn từ phía sau trên quảng trường tuyết.", "Large crowd of uniformed officers seen from behind in a snowy square at dawn, rows of caps, faceless, symbol of the human-wave tactic." + NT)
N("4.04#3", "4.04#4", "plain_apartment_kitchen_doorway_officers_shadows_entering", "Bóng mấy người bước vào cửa bếp căn hộ giản dị.", "Plain 1990s apartment kitchen doorway with a few faceless shadows of officers entering, warm bulb, tense ordinary household." + NT)
R(114, "4.04#5"); R(56, "4.04#6", "4.04#7")
N("4.04#8", "4.04#9", "sealed_sample_envelopes_on_desk_never_answered", "Những phong bì mẫu niêm phong trên bàn, chưa từng có phản hồi.", "Sealed plain envelopes stacked on a desk under a lamp, completely blank, none opened, symbol of an unanswered result." + NT)
R(119, "4.04#10", "4.05#1"); R(120, "4.05#2", "4.05#3"); R(121, "4.05#4", "4.05#5")
N("4.06#1", "4.06#2", "dark_room_many_glowing_screens_abstract_forum_glow", "Căn phòng tối với nhiều màn hình sáng mờ ảo, diễn đàn mạng.", "Dark room with many glowing computer monitors showing only abstract blurred light, no readable content, symbol of internet speculation, no people." + NT)
N("4.06#3", "4.06#4", "crowd_of_shadows_all_pointing_at_one_lone_silhouette", "Đám đông bóng người cùng chỉ vào một bóng đơn độc.", "Crowd of faceless shadows on a wall all pointing at one lone silhouette, cold light, symbol of mob suspicion." + NT)
N("4.06#5", "4.06#6", "sister_silhouette_window_holding_phone_evening_correction", "Bóng người chị bên cửa sổ cầm điện thoại buổi tối, đính chính.", "Faceless silhouette of a woman by a window at evening holding a phone, soft cold light, quiet determined mood." + NT)
N("4.06#7", "4.06#7", "stack_of_blank_photo_prints_fake_scene_on_desk", "Chồng ảnh in trống trên bàn, ảnh giả không có thật.", "Stack of completely blank glossy photographic prints on a desk beside a lamp, symbol of forged images, nothing visible on them." + NT)
N("4.07#1", "4.07#3", "brain_silhouette_puzzle_missing_piece_dark", "Hình bộ não ghép mảnh còn thiếu một mảnh trong bóng tối.", "Abstract human head silhouette made of puzzle pieces with one piece missing glowing faintly, dark background, symbol of the mind filling gaps." + NT)
N("4.07#4", "4.07#5", "whispering_silhouettes_chain_echo_rumor_repeated", "Chuỗi bóng người thì thầm nối nhau, tin đồn lặp lại như tiếng vọng.", "Chain of faceless silhouettes whispering to one another along a long dim hall, echo effect, symbol of rumor repeated." + NT)
R(134, "4.07#6"); R(122, "4.07#7", "4.07#8"); R(123, "4.07#9")
N("4.07#10", "4.07#11", "two_silhouettes_calm_and_trembling_hands_table", "Hai bóng người đối diện bàn, một bình thản, một run tay.", "Two faceless silhouettes across a plain interview table, one perfectly still, the other with trembling hands, cold light." + NT)
R(125, "4.07#12", "4.07#13"); R(129, "4.07#14"); R(126, "4.08#1", "4.08#2")
N("4.08#3", "4.08#4", "open_law_book_pen_amber_lamp_blank_pages", "Cuốn luật mở dưới đèn hổ phách, thời hiệu không giới hạn.", "Heavy open law book with completely blank pages and a pen under an amber lamp, symbol of unlimited prosecution." + NT)
R(130, "4.08#5", "4.08#6")
# ---------------- HỒI 5
R(133, "5.02#1", "5.02#2"); R(136, "5.02#3"); R(137, "5.02#4", "5.02#5"); R(138, "5.02#6", "5.02#7"); R(139, "5.02#8", "5.02#9"); R(132, "5.02#10", "5.02#11")
N("5.02#12", "5.02#13", "qingming_hillside_path_rain_empty_clearing", "Sườn đồi mưa dịp Thanh Minh, khoảng đất trống không có mộ.", "Rainy hillside path in spring with an empty grassy clearing and umbrellas absent, grey mist, no markers, symbol of a family with nowhere to mourn." + NT)
N("5.02#14", "5.02#15", "dark_living_room_television_glow_drama_blur", "Phòng khách tối chỉ sáng ánh tivi, phim truyền hình mờ.", "Dark living room lit only by a television glowing with abstract blurred light, empty armchair, no readable content." + NT)
N("5.02#16", "5.02#17", "mediation_table_two_empty_chairs_amber_lamp", "Bàn hòa giải với hai chiếc ghế trống dưới đèn hổ phách.", "Plain mediation room with a table and two empty chairs under a soft amber lamp, closure mood." + NT)
N("5.03#1", "5.03#2", "unfinished_jigsaw_puzzle_missing_pieces_lamp", "Bức ghép hình dang dở thiếu mảnh dưới ngọn đèn.", "Unfinished jigsaw puzzle on a table with several gaps, lamp light, symbol of unresolved loss." + NT)
N("5.03#3", "5.03#4", "worn_loop_path_in_snow_around_empty_bench", "Lối mòn vòng tròn trên tuyết quanh chiếc ghế trống.", "Circular worn footpath in snow looping around an empty bench in a quiet yard, symbol of a mind circling the same place." + NT)
R(152, "5.03#5", "5.03#6")
N("5.04#1", "5.04#3", "family_living_room_old_sofa_tea_window_winter_interview", "Phòng khách gia đình giản dị với sofa cũ, tách trà, cửa sổ mùa đông.", "Modest farmhouse living room with an old sofa and tea cups, winter window light, quiet sincere mood, no people." + NT)
R(144, "5.05#1", "5.05#3"); R(149, "5.05#4", "5.05#6"); R(141, "5.06#1", "5.06#2"); R(142, "5.06#3", "5.06#4"); R(143, "5.06#5", "5.06#6"); R(21, "5.06#7", "5.06#8"); R(128, "5.06#9", "5.06#10"); R(155, "5.06#11", "5.06#13")
R(150, "5.07#1", "5.08#2"); R(154, "5.08#3", "5.08#4"); R(153, "5.09#1", "5.09#2"); R(151, "5.09#3", "5.09#4"); R(156, "5.09#5", "5.09#6"); R(157, "5.09#7"); R(158, "5.09#8")

names = [j["name"] for j in JOBS]; assert len(set(names)) == len(names), "trùng tên"
got = [c for j in JOBS for c in j["sentences"].split(",")]
assert got == IDS, ("phủ không liền/đủ", [c for c in IDS if c not in got][:10], len(got), len(IDS))
ro = [j["reuse"] for j in JOBS if "reuse" in j]; assert len(set(ro)) == len(ro), "ảnh cũ dùng 2 lần"
out = [{k: j[k] for k in ("name", "act", "sentences", "desc", "prompt")} for j in JOBS]
json.dump(out, open(W / "bg_jobs_tap54.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
unused = sorted(set(range(1, 159)) - set(ro))
print(f"{len(out)} job · 301 câu · dùng lại ảnh cũ {len(ro)} · job mới {len(out)-len(ro)} · ảnh cũ không dùng {len(unused)}")
json.dump([OLD[i - 1]["name"] for i in unused], open(W / "_cu" / "t54_old_images_unused.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
