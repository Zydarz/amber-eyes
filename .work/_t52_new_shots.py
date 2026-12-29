# -*- coding: utf-8 -*-
"""Tập 52 (25/12/2026): nền mới tách shot 2 câu dài > 15 s (H10/H25) + sinh lại nền lỗi (H1/H2/H26/H3).
RAW: job_index | câu thứ mấy nhận ảnh MỚI | slug | mô tả | prompt.   FIX: mã ngắn | prompt (giữ nguyên tên ảnh)."""
BLANK = " Every surface is completely blank, plain and unmarked, smooth with no writing at all. Single continuous scene filling the whole frame, no border."
RAW = """
2|2|tutoring_desk_small_chairs_lamp|Bàn dạy kèm trẻ nhỏ của người mẹ, đèn ấm|Low wooden tutoring table with two small children's chairs, empty white exercise sheets and pencils under a warm lamp in a Japanese home, no people.
5|1|glowing_windows_from_winter_garden|Ô cửa sáng ấm nhìn từ khu vườn mùa đông|View from a dark frosty garden toward the glowing paper screen windows of a Japanese wooden house, soft light spilling on the ground, no people.
7|1|four_pairs_of_shoes_in_entryway|Bốn đôi giày xếp ngay ngắn nơi hiên cửa|Japanese house entryway with four pairs of shoes neatly lined up, two adult pairs and two small children's pairs, low light from the hall, no people.
8|1|old_lively_neighborhood_lane_evening|Khu phố cũ đông đúc san sát nhà sáng đèn|Dense old Tokyo residential lane at evening seen from above, dozens of tiled roofs packed close together, many warm windows, thin smoke, no people.
9|2|unlit_park_pressing_against_wall|Công viên tối không đèn ép sát tường nhà|The side wall of a wooden house at night directly touching a pitch black park of bare trees, empty dirt path, total darkness beyond, no people.
10|2|house_seen_through_dark_branches|Ngôi nhà bị nhìn qua kẽ lá từ bụi rậm|Point of view from inside dark bushes looking through tangled branches at a small house with one lit window, blurred leaves in the foreground, no people.
11|1|open_dossier_house_floor_plan|Hồ sơ hiện trường mở ra dưới đèn|An open thick case folder on a steel desk under a hard lamp showing a simple drawn floor plan of a house without any lettering, a magnifying glass beside it, no people.
12|2|torn_insect_screen_bathroom_window|Tấm lưới cửa sổ phòng tắm bị xé|Close view of a small bathroom window at night with its fine insect screen torn and curling inward, moonlight on the tiled wall, no people.
13|2|study_door_flung_open_light_on_stairs|Cửa phòng làm việc bật mở, ánh đèn hắt lên cầu thang|Ground floor of a dark Japanese house, a study door flung wide open with lamp light spilling across the first steps of a steep wooden staircase, a chair pushed back, no people.
14|1|two_long_shadows_on_stair_wall|Hai chiếc bóng đối mặt trên vách cầu thang|Two long human shadows facing each other cast on the plain wall of a narrow wooden stairwell, no bodies visible, cold light from below, tense stillness.
15|2|metal_sliver_in_glass_evidence_dish|Mảnh kim loại gãy trong đĩa vật chứng|One tiny sliver of steel lying in a round glass laboratory dish on a black surface under a hard forensic lamp, tweezers beside it, no people.
17|2|velvet_curtain_over_sleeping_town|Tấm màn nhung phủ lên thị trấn say ngủ|Surreal view of a heavy dark velvet curtain hanging from the night sky and draped over a small sleeping town of tiled roofs, no people.
18|2|shadow_across_nursery_threshold|Chiếc bóng dài đổ qua ngưỡng cửa phòng trẻ|Doorway of a child's bedroom at night, a stuffed toy on the floor, a long thin shadow stretching from the corridor across the threshold, no people.
19|2|resident_at_gate_facing_skateboarders|Bóng người chủ nhà ở cổng nhìn nhóm trượt ván|Seen from far away: a small black silhouette of a man standing at his garden gate at dusk, a group of distant teenage silhouettes with skateboards on a park path.
26|2|open_side_gate_escape_ignored|Lối thoát mở sẵn mà kẻ đột nhập không màng|A side gate of a dark garden standing open toward a lit empty road, while a single line of footprints in the frost leads the other way toward the house, no people.
28|2|giant_shadow_over_tiny_model_house|Chiếc bóng khổng lồ trùm lên ngôi nhà nhỏ|A tiny wooden model house on a bare table in a pool of light with the enormous shadow of a hand spreading over it on the wall behind, no people.
32|2|wall_clock_dark_living_room|Chiếc đồng hồ trong phòng khách tối|An old round pendulum clock with a plain face and only two hands on the wall of a dark living room, moonlight stripe across it, empty armchair below, no people.
33|1|folding_ladder_up_to_attic|Chiếc thang gấp dẫn lên gác xép tối|Looking up from a dark hallway at a folding wooden ladder leading into the black square opening of an attic, faint moonlight above, no people.
34|1|forensic_lamp_on_attic_floorboards|Đèn khám nghiệm rọi sàn gác xép|A portable forensic lamp on a tripod lighting the bare floorboards of a low attic, small plain white cones placed on the floor, dust in the beam, no people.
35|1|cracked_window_glass_storm|Mặt kính rạn nứt trong gió dữ|Close view of a dark window pane splitting into a web of cracks, violent wind bending bare trees outside, cold flash of lightning, no people.
36|2|four_candles_extinguished_smoke|Bốn ngọn nến vừa tắt|Four white candles standing in a row on a dark table, all just blown out, thin threads of smoke rising into blackness, no people.
37|2|frozen_black_river_dead_tree|Dòng sông đóng băng đen lạnh|A narrow black river frozen over between stone banks, one dead leafless tree leaning above it, no light in any window, bitter cold, no people.
38|2|muddy_shoe_prints_in_corridor|Dấu giày bùn dọc hành lang|A single line of muddy shoe prints crossing a polished wooden corridor floor under a low raking forensic light, closed doors, no people.
41|2|gloves_and_knitted_cap_on_tray|Đôi găng da rách và chiếc mũ len xám|A pair of black leather gloves with one small cut and a plain grey knitted cap laid on a steel evidence tray under a hard lamp, no people.
45|2|empty_clothes_on_faceless_mannequin|Bộ trang phục không người mặc: câu đố hiện trường|A headless tailor's mannequin wearing a plain grey long sleeved shirt, a dark scarf and a hip bag, alone under a spotlight in a dark empty room, no people.
46|1|bandage_strip_on_wooden_step|Dải băng rơi trên bậc thang gỗ|A loose strip of clean white gauze trailing down two dark wooden steps, cold moonlight from a small window, no people.
47|2|two_glowing_strands_in_darkness|Hai chuỗi xoắn phát sáng trong bóng tối|Two thin glowing strands twisting together into a double helix floating in deep darkness above a laboratory bench, pale blue light, no people.
51|2|mirror_bursting_into_shards|Tấm gương vỡ tung|A tall wall mirror bursting into flying shards in a dark hallway, each shard reflecting only blackness, frozen moment, no people.
52|2|still_black_lake_after_storm|Mặt hồ phẳng lặng ngay sau cơn bão|A perfectly still black lake right after a storm, one broken branch floating on it, heavy clouds parting, eerie calm, no people.
53|2|open_front_door_ignored_figure_inside|Cánh cửa mở ra đường đêm, bóng người quay lưng vào trong|Dark living room with the front door standing open to an empty night road, a small distant black silhouette of a man walking away from the door deeper into the house.
54|2|shadow_with_crown_on_bare_wall|Chiếc bóng đội vương miện trên vách trống|The shadow of a seated man wearing a jagged crown cast on a bare cracked wall by a low lamp, only the shadow is visible, an empty chair in front.
56|1|moonlight_on_cold_dark_floorboards|Ánh trăng trên sàn gỗ buốt giá|Empty dark wooden floor of a Japanese room in winter moonlight, frost flowers growing on the window glass, silent and clean, no people.
57|1|locked_front_door_from_inside|Cửa chính nhìn từ bên trong, không ai rời đi|The inside of a closed front door at night, a coat hook with a hanging coat, an umbrella stand, keys resting in a bowl, dim hallway, no people.
58|1|silhouette_behind_frosted_glass|Bóng người thản nhiên sau lớp kính mờ|A blurred dark human shape standing calmly behind a sliding frosted glass door, ice crystals along the frame, cold blue light, no visible face.
59|1|head_of_table_chair_pulled_out|Chiếc ghế chủ nhà bị kéo ra|A family dining table in the dark with the chair at the head pulled out and turned toward the viewer, a single hanging lamp swinging above, no people.
60|2|single_lit_window_deep_night|Một ô cửa còn sáng giữa đêm khuya|A dark row of roofs in deep night seen from a street corner, one single upstairs window still lit in one house, empty road, no people.
61|1|slippers_and_lamp_beside_sofa|Đôi dép và ngọn đèn bên sofa như của chủ nhà|A pair of house slippers placed beside a sofa, a lamp switched on, a blanket thrown over the armrest, dark living room, quietly wrong, no people.
63|1|cabinet_drawers_pulled_open|Những ngăn tủ bị kéo ra lục tìm|A tall wooden cabinet with several drawers pulled open at different depths, folded linen hanging out, one low lamp, dark room, no people.
64|1|hard_drive_on_forensic_bench|Ổ cứng máy tính trên bàn giám định|An opened old beige computer case and a bare metal hard drive on a forensic workbench, thin cables, a magnifier lamp, plain surfaces, no people.
67|1|old_monitor_glow_grey_morning|Màn hình cũ sáng lên trong buổi sáng xám|An old bulky CRT monitor glowing plain empty white in a dim home study, grey morning light through half closed blinds, an empty chair, no people.
68|2|boots_on_family_low_table|Đôi chân gác lên bàn của gia đình|Low view of a family living room, the black silhouette of a man's legs with feet resting on the low table, the rest of him hidden in darkness, cups scattered.
71|2|colossal_figure_above_rooftops|Bóng khổng lồ đứng trên những mái nhà|Surreal colossal black silhouette of a man made of smoke rising above a tiny sleeping neighborhood of tiled roofs, seen from behind.
72|2|house_turned_into_stone_fortress|Ngôi nhà hóa thành pháo đài|Surreal small Japanese house surrounded by towering stone fortress walls with one narrow gate shut, storm clouds, one faint lit window, no people.
74|2|lonely_rented_room_facing_wall|Kẻ thất bại trong căn phòng trọ chật|A very small black silhouette of a man sitting on the floor of a tiny bare rented room facing an empty wall, seen from far behind through the doorway.
77|1|footprints_in_frost_ending|Dấu chân trên sương giá bỗng dừng lại|A line of footprints crossing a frosty white field in a park and ending abruptly in the middle of nothing, pale morning mist, no people.
79|1|door_opened_for_bandaged_hand|Cánh cửa hé mở trước một bàn tay quấn băng|A house door opened a crack from inside, warm light through the gap, outside in the dark a black silhouette's hand wrapped in clean white gauze resting on the door frame.
80|1|telephone_not_answered_silhouette|Chiếc điện thoại và người không dám gọi|A black silhouette of a person sitting hunched at a table with hands folded, staring at a plain old telephone in a pool of light, wide dark room.
82|1|airplane_leaving_over_dark_bay|Chiếc máy bay rời đi trên vịnh lúc rạng sáng|A distant airplane climbing over a dark bay at dawn, the low skyline of a huge city behind, long clouds, grey water, no people.
85|1|glowing_fingerprint_on_glass_plate|Dấu vân tay phát sáng trên tấm kính|One faint glowing fingerprint pattern on a dark glass plate held in a metal clamp, rows of plain sealed glass jars behind, forensic light, no people.
86|2|clothing_shop_racks_empty_ledger|Cửa hàng quần áo với cuốn sổ trống|Dim small clothing shop interior with racks of plain dark shirts, an open ledger with empty white pages on the counter under a lamp, no people.
92|2|covered_dishes_year_end_table|Mâm cơm tất niên đậy sẵn chờ người|A low Japanese table prepared for a year-end family meal, covered lacquer boxes and empty bowls for many people, cushions around it, morning light, no people.
99|1|elderly_silhouette_kneeling_on_landing|Bóng người bà khuỵu xuống nơi đầu cầu thang|Seen from behind at a distance: the small black silhouette of an elderly woman sinking to her knees on an upstairs landing, one hand on the rail, pale light.
101|2|four_paper_cranes_on_floor|Bốn cánh hạc giấy trên sàn gỗ|Four plain white paper cranes lying on a dark wooden floor, two large and two small, a thin beam of light touching them, no people.
106|2|elderly_figure_walking_snowy_path|Bóng người bà chống gậy bước trên đường tuyết|The small black silhouette of an elderly woman with a cane walking away along a long snowy path between bare trees, a single line of footprints behind her.
107|2|search_line_torches_in_woods|Hàng đèn pin rà soát rừng cây|A long line of small torch beams moving through dark foggy park woods, tiny officers' silhouettes far apart searching the ground.
111|2|old_detective_coat_and_hat_on_hook|Áo khoác và mũ của người điều tra viên đã nghỉ hưu|A worn trench coat and a hat hanging on a hook beside an empty office desk stacked with plain folders, last evening light, no people.
115|2|stone_mask_sinking_in_dark_water|Chiếc mặt nạ đá chìm dần trong nước đen|A cold stone theatre mask half sunk in still black water, cracks across it, faint ripples, no light in the eyes, no people.
119|2|figure_inside_cage_of_shadows|Bóng người trong chiếc lồng bằng bóng tối|A small black silhouette of a man sitting alone in a vast empty room, long shadow bars crossing the floor around him like a cage, one high light.
120|2|scales_with_white_flowers|Cán cân và những bông hoa trắng|A plain old brass balance scale on a stone ledge with white chrysanthemum flowers lying in one pan, cold dawn light, no people.
130|2|stopped_hourglass_broken_glass|Chiếc đồng hồ cát vỡ: thời hiệu không còn|A broken hourglass lying on a marble floor, sand spilled out and perfectly still, strong beam of light from above, no people.
144|1|three_plain_keys_under_lamp|Ba chiếc chìa khóa: ba bài học|Three plain old metal keys laid side by side on a dark wooden table in a warm pool of lamp light, deep shadow around, no people.
149|2|lighthouse_beam_and_mask_on_rocks|Hải đăng rọi biển đêm, chiếc mặt nạ trên đá|A tall lighthouse on a rocky coast sending a long pale beam over a black sea, a cracked white theatre mask lying on the wet rocks in the foreground, no people.
151|2|warm_home_window_latched_at_night|Ô cửa nhà ấm được cài chốt cẩn thận|Inside a warm family home at night, a sturdy closed window with its latch firmly locked, soft lamp, a kettle steaming, four cups on the table, no people.
"""
FIX = """
a1_04|Child's bedroom in a Japanese home at night, a small neat bed, a pair of little ballet slippers on the floor and wooden toys on a shelf, warm small lamp, no people.
a1_05|Japanese family dinner table laid with exactly four bowls and four pairs of chopsticks, four empty chairs, warm hanging lamp, dark quiet kitchen behind, no people.
a1_10|Four lonely wooden houses standing in a row at the edge of a vast empty dark park at night, only one of them with a lit window, black tree line behind, no people.
a1_12|A tall wooden fence behind a Japanese house at night with a dark park footpath running along it, a big tree branch hanging over the fence, no people.
a2_17|One single pair of worn plain white and grey sports shoes with dried mud on the soles in a steel evidence tray under a hard lamp, no people.
a2_20|An enormous distorted black human shadow stretching across the wall and ceiling of an empty dark room, only the shadow visible, one overturned lamp on the floor.
a3_03|Dark kitchen counter with two plain unlabeled glass bottles of brown tea, a cut melon on a dish and pear peel, cold light from the window, no people.
a3_08|Home study desk with an old bulky beige computer switched off, its power cord pulled out and lying on the wooden floor, thin morning light through blinds, no people.
a3_18|A lone black silhouette in an oversized coat seen from behind walking along a residential street in grey morning mist, plain garden walls on both sides, bare trees, no shops.
a3_20|Huge concrete underground station concourse with smooth bare columns and a crowd of anonymous black silhouettes, one figure standing still apart from the others, cold overhead light, no shops.
a3_24|High overhead view of a wide plain pedestrian crossing at dusk filled with black silhouettes and long shadows, one figure standing still in the middle, wet asphalt, only the ground visible.
a3_27|Long clinic corridor at night with a row of empty waiting benches, plain closed doors and a tall shelf full of plain folders, cold ceiling light, no people.
a3_28|A black human silhouette dissolving into drifting smoke in the middle of an empty foggy park avenue at bright morning, bare trees on both sides, no buildings.
a3_29|A plain white jigsaw puzzle on a dark desk with one single piece missing in the center, sealed plain paper bags around it, desk lamp, no people.
a4_01|Japanese wooden house entrance on a cold grey morning decorated with plain pine branches and bamboo stalks on both sides of the door, frost on the ground, no people.
a4_09|A flock of black crows bursting into the grey winter sky above tiled rooftops of a quiet neighborhood, bare branches, no people.
a4_11|Three picture frames laid face down on a dark wooden shelf, only their plain wooden backs visible, a thin layer of dust, window light, no people.
a4_16|A large plain concrete government building at dusk with rows of lit windows and a completely bare smooth facade, black police car silhouettes in front, wet road.
a4_19|Dark railway platform at night with a passing train blurred into long streaks of light, plain smooth wall, a single bench, no people.
a4_20|A misty empty park path fading into pure white fog between bare trees, last footprints vanishing in the frost, no people.
a4_30|Seen from behind at dusk: a procession of black silhouettes carrying small round plain glowing lanterns along a riverside road, heads lowered, faces never visible.
a5_04|Seen from behind: black silhouettes of people sitting in a circle on the floor of a dark hall, every face lost in black shadow, small candles burning in the middle of the circle.
a5_05|Tall stacks of empty white paper sheets on a table in the foreground, behind them a long silent march of black silhouettes under umbrellas on a plain wide avenue with bare trees, no shops.
a5_07|A massive grey granite parliament building with a stepped pyramid shaped central tower and tall columns, wide symmetrical front, blossoming cherry branches framing the view, spring morning, no people.
a5_13|The lone black silhouette of an elderly woman with short white hair seen from behind at a large window at dawn, one hand on the frame, quiet empty room.
a5_16|Old monumental stone police headquarters with tall smooth columns and a completely bare facade, low angle, heavy grey sky, wet stone steps, no people.
a5_17|Small plain two storey police station at night with every window lit, smooth bare walls, a parked bicycle, wet empty street, no people.
a5_25|A lonely two storey house at the edge of a wide empty park at dusk, one lit window, long grass in the wind, dark tree line, no people.
a5_29|Empty noir broadcast studio, a vintage microphone on a wooden desk, two small round amber lights glowing in the darkness behind like eyes, no people.
"""
ROWS = [(int(a[0]), int(a[1]), a[2], a[3], a[4] + BLANK) for a in (l.split("|") for l in RAW.strip().splitlines())]
FIXES = {a: b + BLANK for a, b in (l.split("|") for l in FIX.strip().splitlines())}
