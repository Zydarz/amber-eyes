# Lập lại bg_jobs Tập 54 theo kịch bản 347 câu (mở rộng lần 2, 30/12/2026) — H25/H27/H28.
# Nhóm câu: liền nhau, cùng phần tử, ≤ 3 câu, ≤ 13,5 s (đo trên timeline_s_EN_t54.json thật).
# Mỗi nhóm = 1 job = 1 ảnh riêng. H1: không vẽ nạn nhân (dùng đồ vật). H26: mọi bề mặt trơn, không chữ.
import json, shutil, time
from pathlib import Path
B = "completely blank and unmarked surfaces with no writing at all"
J = [
("nanjing_winter_campus_bare_plane_trees","Đại học Nam Kinh mùa đông 1996, ngô đồng trơ trụi","Wide establishing shot of an old Chinese university campus in Nanjing in deep winter 1996, bare plane trees lining a grey boulevard, cold haze, old brick lecture buildings in the distance."),
("jiangyan_farmhouse_winter_fields","Nhà nông ở Khương Yển giữa đồng mùa đông","A small rural brick farmhouse in Jiangsu countryside surrounded by flat frozen winter fields at dusk, thin smoke from the chimney, a single dim window light."),
("adult_class_classroom_empty_desks_window","Lớp học người lớn, bàn trống bên cửa sổ","An empty 1990s Chinese university classroom with rows of wooden desks and an old boxy computer on a side table, pale winter light through tall windows."),
("long_road_leaving_village_toward_city","Con đường rời làng về phía thành phố","A long empty country road leading from a village toward a distant hazy city skyline at dawn, bare trees on both sides, melancholy mood."),
("victimology_desk_lamp_empty_chair","Bàn nghiên cứu nạn nhân học, ghế trống dưới đèn","A dim study with a single desk lamp illuminating an empty wooden chair and a closed plain folder, "+B+"."),
("small_plot_of_farmland_winter","Mảnh ruộng nhỏ nuôi cả nhà","A tiny plot of farmland beside a modest rural house in winter, rows of dormant soil, a hoe leaning against a low wall, overcast sky."),
("red_coat_folded_on_wooden_chest","Chiếc áo khoác đỏ cũ gấp trên rương gỗ","A worn red wool coat neatly folded on an old wooden chest in a humble farmhouse room, soft window light, quiet and tender mood."),
("stack_of_romance_novels_by_bed","Chồng tiểu thuyết tình cảm cũ cạnh giường","A small stack of well-worn paperback novels with plain blank covers beside a narrow bed and a pair of reading glasses, warm lamp glow."),
("rural_family_lamp_hope_table","Bàn học dưới đèn dầu nhà quê, niềm hy vọng","A simple wooden study table in a rural home under a warm oil lamp, a pair of thin wire glasses resting on closed notebooks with "+B+"."),
("exam_hall_rows_empty_winter","Phòng thi trống, hai lần thi trượt","A large empty examination hall with rows of single desks and chairs, cold fluorescent light, an air of pressure and disappointment."),
("open_door_bright_corridor_new_life","Cánh cửa mở ra cuộc đời khác","A wooden door slightly open onto a bright corridor full of morning light, seen from a dim room, symbol of opportunity."),
("quiet_corner_reading_nook_solitude","Góc đọc yên tĩnh, tính hướng nội","A quiet corner of a small room with a single chair by a window, an open book with blank pages lying face down, soft grey light."),
("crowded_city_street_lone_umbrella","Phố đông người, một chiếc ô lẻ loi","Overhead view of a crowded 1990s Chinese city street in winter with many dark coats and bicycles, one lone figure standing still, faces not visible."),
("evidence_board_soft_light_respect","Bảng hồ sơ dưới ánh sáng dịu, không đổ lỗi","An investigator's corkboard softly lit, with blank index cards and a single dried flower pinned in the corner, "+B+", respectful mood."),
("dorm_corridor_inspection_night","Hành lang ký túc xá, buổi kiểm tra nội quy","A long 1990s university dormitory corridor at night with identical doors, a dim bulb, a silhouetted dorm supervisor walking away, faces hidden."),
("dorm_room_bunk_beds_unfair_mood","Phòng ký túc xá, cảm giác oan ức","A cramped dormitory room with metal bunk beds and a small desk, cold blue light from the window, heavy sorrowful atmosphere, nobody present."),
("calendar_pages_two_dates_blur","Hai mốc ngày lệch nhau","Two torn tear-off calendar pages with blank faces lying side by side on a wooden desk under a lamp, "+B+", symbol of uncertain dates."),
("winter_evening_crowd_dissolving","Đám đông chiều đông nuốt chửng","A winter evening street in old Nanjing with a dense moving crowd of silhouettes and bicycles under amber street lamps, misty, faces hidden."),
("investigator_desk_hourglass_one_day","Một ngày lệch với điều tra viên","An investigator's desk at night with an hourglass and a closed case folder, lamp light, "+B+"."),
("dormitory_gate_dusk_lamp","Cổng ký túc xá lúc chập tối","An old university dormitory gate at dusk with an iron gate half open, a single yellow lamp above, empty path beyond, cold winter mood."),
("small_dorm_window_resting_days","Cửa sổ phòng ký túc, những ngày nằm nghỉ","View of a dormitory window from inside with thin curtains half drawn, a folded blanket on a bed, quiet grey winter afternoon."),
("qingdao_road_dusk_bicycles","Đường Thanh Đảo lúc chạng vạng","A narrow street near a Nanjing campus at dusk in 1996, rows of parked bicycles, shop lights, distant silhouettes walking, faces hidden."),
("envelope_and_letter_blank_desk","Lá thư gửi bạn cũ trên bàn","A sealed plain envelope and a folded sheet of paper on a student desk beside a fountain pen, "+B+", soft lamp light."),
("snowy_roadside_dawn_sanitation_broom","Ven đường tuyết sớm, chổi của công nhân vệ sinh","A snowy roadside at early dawn in a Chinese city, a sanitation worker's bamboo broom and cart parked by the curb, silhouette in the distance, cold blue light."),
("police_cordon_tape_winter_street","Cảnh sát phong tỏa phố mùa đông","A winter street at night sealed by police with plain barrier tape and a parked old police vehicle with lights, silhouetted officers, no visible faces."),
("city_center_streets_aerial_winter","Các con phố trung tâm Nam Kinh từ trên cao","Aerial view of dense 1990s Nanjing city center streets in winter haze, low rooftops and narrow lanes, muted colors."),
("thick_case_folder_closed_amber","Hồ sơ vụ án dày khép lại","A thick closed case folder tied with string on a dark desk under amber lamp light, "+B+", haunting atmosphere."),
("empty_road_question_night","Câu hỏi: những ngày ấy cô ở đâu","An empty city street at night with wet asphalt reflecting a single street lamp, long shadows, a sense of unanswered questions."),
("farmhouse_at_night_unaware","Nhà quê trong đêm, gia đình chưa hay biết","A rural farmhouse at night with a warm lit window in a silent snowy field, peaceful yet ominous."),
("car_headlights_snowy_night_road","Xe chạy trong đêm tuyết lên Nam Kinh","A car with headlights driving along a dark snowy country road at night, snowflakes in the beams, seen from far behind."),
("guesthouse_room_folded_paper_dim","Phòng nhà khách, tờ báo trên bàn","A plain university guesthouse room with a single bed and a folded sheet of plain grey paper with "+B+" on a small table, a silhouetted older man sitting at the edge of the bed, face in shadow."),
("bus_leaving_long_wait","Chuyến về quê, cuộc chờ đợi kéo dài","An old intercity bus driving away on a grey winter road, seen from behind, bare trees and empty fields, long waiting mood."),
("dorm_window_night_lone_light","Cửa sổ ký túc xá sáng đèn trong đêm","Exterior of a dormitory block at night with one single lit window among dark ones, cold winter air."),
("study_desk_textbooks_empty_chair","Bàn ôn thi bỏ trống","Two dormitory study desks side by side with stacked textbooks, one chair pushed in and empty, a cup of tea gone cold, lamplight."),
("dorm_door_half_open_corridor","Cánh cửa phòng hé mở, nỗi day dứt","A dormitory room door left half open onto a dark corridor, light spilling across the floor, sense of regret."),
("rewinding_clock_regret","Chiếc đồng hồ và mặc cảm người sống sót","An old wall clock in a dim room with a soft reflection, symbolising looking back in time, melancholic."),
("campus_path_people_glancing_back","Khuôn viên thành nơi đề phòng","A campus path at dusk with a few silhouetted students walking quickly, some glancing over their shoulders, faces hidden, tense atmosphere."),
("faceless_shadow_on_wall","Kẻ không mặt","A long blurred human shadow cast on an old brick wall by a street lamp, no person visible, ominous noir mood."),
("vanishing_footprints_snow_city","Dấu vết biến mất giữa thành phố","Footprints in fresh snow on a city sidewalk fading away under falling snow, street lamp glow, desolate."),
("sealed_plain_parcels_shelf_dim","Những gói đồ được bọc kỹ","Several plain wrapped parcels of brown paper on a dim metal shelf, carefully tied, "+B+", cold clinical light."),
("calm_hands_folded_desk_control","Sự tự chủ đáng sợ","A silhouetted figure sitting perfectly still at a bare table in a dim room, hands folded, face in deep shadow, unsettling calm."),
("isolated_rented_room_exterior_night","Căn phòng trọ biệt lập","An isolated small rented room at the back of an old building at night, one curtained window faintly lit, empty alley, damp walls."),
("two_paths_split_corridor","Thủ đoạn và dấu ấn: hai lối rẽ","A dark corridor splitting into two separate passages, one lit cold blue and one warm amber, symbolic choice."),
("objects_in_perfect_order_table","Nhu cầu kiểm soát, mọi thứ ngay hàng","Ordinary household objects arranged in perfect rows on a bare table under harsh overhead light, obsessive order."),
("two_portraits_blank_frames","Hai chân dung khác nhau","Two empty picture frames side by side on a dark wall, one lit and one in shadow, "+B+"."),
("search_team_flashlights_field","Tìm kiếm quy mô lớn tháng 2–4/1996","Silhouetted police search team with flashlights spread across an empty winter wasteland at the edge of a city, misty night, faces hidden."),
("unknown_door_darkness_origin","Không biết mọi việc bắt đầu ở đâu","A closed anonymous door at the end of a dark hallway, faint light under the gap, mystery."),
("book_with_torn_first_pages","Cuốn sách bị xé mất những chương đầu","An old hardcover book lying open with its first pages torn out, ragged edges, "+B+", lit by a desk lamp."),
("early_forensic_laboratory_lyon","Phòng thí nghiệm pháp y sơ khai ở Lyon","An early twentieth century forensic laboratory in a French city attic, brass microscopes, glass bottles, wooden benches, sepia toned noir light, no people."),
("fibers_and_soil_under_magnifier","Sợi vải, hạt đất dưới kính lúp","Macro shot of a single cloth fiber and grains of soil under a large magnifying glass on a lab bench, dramatic light."),
("two_worlds_touching_light_beams","Nơi hai thế giới chạm nhau","Two beams of light, one cold and one warm, meeting on a dark concrete floor, abstract noir symbolism."),
("investigator_lamp_not_giving_up","Lý do để không bỏ cuộc","A lone investigator silhouette at a desk late at night, lamp glow, files stacked, determined mood, face hidden."),
("blank_relationship_chart_corkboard","Mối liên hệ hung thủ – nạn nhân","A corkboard with strings connecting blank cards, one central card left empty, "+B+", dim office."),
("question_mark_shadow_no_suspect","Giả thuyết, không chỉ vào ai","An empty interrogation room with a single chair and table, a light bulb hanging, nobody present."),
("hospital_corridor_and_market_split","Bác sĩ, đồ tể, đầu bếp — những nghi vấn ban đầu","Split composition: an empty 1990s hospital corridor on one side and an empty early morning meat market stall area with shutters closed on the other, no people."),
("clock_and_open_time_meticulous","Sự tỉ mỉ đến từ thời gian","A wall clock above an empty tidy workbench in a quiet room, slanting light, sense of plenty of time."),
("three_doors_space_time_chance","Ba câu hỏi: không gian, thời gian, cơ hội","Three closed doors side by side in a dim corridor, each with a faint light beneath, symbolic of three questions."),
("mannequin_behind_glass_object","Phi nhân hoá: con người thành đồ vật","A faceless store mannequin standing alone behind cold glass in an empty room, harsh light, dehumanization metaphor."),
("switched_off_light_panel","Nỗi kinh hãi và hối hận bị tắt đi","An old electrical switch panel with all switches turned off in a dark room, one small indicator light, metaphor."),
("ordinary_life_street_morning_return","Trở lại cuộc sống thường ngày","A normal morning street with commuters on bicycles and steam from breakfast stalls, silhouettes, deceptively ordinary."),
("crime_novels_and_films_shelf","Ý thức pháp y: sách, báo, phim","A bookshelf with novels with blank spines, a few plain video cassettes and an old television set, "+B+", dim room."),
("silhouette_reading_in_shadow","Dấu hiệu cách nghĩ, không chỉ ra ai","A silhouetted person reading under a lamp in a dark room, face entirely hidden, ambiguous."),
("line_on_floor_crossing","Ranh giới bị vượt qua","A single painted line across a dark concrete floor with a long shadow approaching it, minimalist noir."),
("cracked_glass_trigger","Ngòi nổ: căng thẳng vượt giới hạn","A pane of glass with a spreading crack under dramatic light, metaphor for a breaking point."),
("fragile_mirror_shards","Cái tôi mong manh và ảo tưởng leo thang","Shards of a broken mirror on a dark floor reflecting fragments of a dim room, unsettling."),
("receding_line_fog","Lằn ranh lùi dần trong tâm trí","A white line on a road receding into thick fog at night, sense of shifting boundary."),
("familiar_path_and_aftermath_fear","Không kế hoạch, chỉ là nỗi sợ sau đó","An empty stairwell in an old apartment building at night with a single flickering bulb, tense atmosphere."),
("unanswered_fork_honesty","Không biết vụ án thuộc lối nào","A fork in a dark forest path, both ways disappearing into mist, honest uncertainty."),
("two_paths_cross_nanjing_night","Hai con đường gặp nhau ở đâu","Two empty streets crossing at an intersection in old Nanjing at night, wet cobblestones, a single street lamp."),
("newcomer_small_world_map_blank","Thế giới nhỏ của người mới đến","A small blank paper map with only a few pencil dots and no labels, "+B+", lying on a dormitory desk beside a key."),
("doors_that_open_psychology","Những cánh cửa thường được mở","A row of doors in a hallway, one slightly ajar with warm light, psychological metaphor."),
("acquaintance_and_stranger_two_silhouettes","Người quen hay người lạ đáng tin","Two indistinct silhouettes standing apart under a street lamp on a winter night, faces hidden, ambiguous trust."),
("polite_stranger_offering_help","Người lạ lịch sự, nhiệt tình giúp đỡ","A silhouetted well dressed figure holding an umbrella out at a rainy bus stop at night, face hidden, unsettling politeness."),
("tangled_threads_timeline","Không có mốc thời gian chắc chắn","Tangled red threads on a dark table with no beginning or end, symbol of an unclear timeline."),
("dormitory_gate_from_inside_night","Bước ra cổng với tâm trạng oan ức","View from inside a dormitory courtyard toward the gate at night, iron gate open, empty street beyond, a lone lamp."),
("bench_under_lamp_someone_listening","Tìm một người chịu lắng nghe","An empty park bench under a single lamp on a cold night, a space beside it, loneliness."),
("gate_closing_behind_silence","Từ đó gia đình không còn tin tức","An iron gate slowly closing at night, the street beyond swallowed in darkness, finality."),
("void_black_room_single_key","Khoảng trống, chỉ một người giữ câu trả lời","A pitch black room with a single old key lying in a small pool of light on the floor."),
("halo_light_around_silhouette","Hiệu ứng hào quang","A silhouetted figure backlit by a bright halo of light in a dark hall, face invisible, deceptive aura."),
("compartment_drawers_cabinet","Chia ngăn nhận thức","A tall wooden cabinet with many closed drawers, one drawer slightly open and dark inside, dim light."),
("warm_window_exterior_normal_life","Sự bình thường thành tấm khiên","A warm lit apartment window seen from a cold dark street, the silhouette of an ordinary family dinner behind thin curtains, faces hidden."),
("train_station_first_year_arrival","Sinh viên năm nhất lần đầu xa nhà","A 1990s Chinese railway station platform with a lone suitcase standing beside a pillar, steam and crowd silhouettes in the distance."),
("village_lane_everyone_knows","Ở quê ai cũng biết ai","A narrow village lane with open wooden doors and drying vegetables, warm afternoon light, community feeling, no faces."),
("cafe_table_two_cups_invitation","Một lời mời tử tế cũng cần kiểm chứng","Two cups of tea on a small café table by a rainy window at night, one chair empty, ambiguous invitation."),
("lamp_in_dark_not_a_fault","Tin người không phải là lỗi","A single warm lantern glowing in a dark empty room, gentle and protective mood."),
("warning_red_lamps_street","Những dấu hiệu cảnh báo","A dark street with several red warning lamps glowing along a barrier at night, symbolic warnings."),
("car_door_open_private_place","Đề nghị đi chỗ riêng","An old car parked in a dim alley with its passenger door open, headlights off, ominous invitation."),
("hand_raised_refusal_silhouette","Lời từ chối không được tôn trọng","A silhouetted raised hand in a stop gesture against a bright doorway, face unseen, boundary."),
("open_exit_door_right_to_leave","Bạn có quyền rời đi","An exit door wide open onto a bright street at night from a dim interior, freedom to leave."),
("security_specialist_book_desk","Gavin de Becker và Món quà của nỗi sợ","A closed hardcover book with a plain blank cover on a desk beside reading glasses and a cup of coffee, "+B+"."),
("unsolicited_hand_on_bag","Lời hứa không ai yêu cầu","A silhouetted hand reaching toward a shopping bag on a dim stairway landing, unsettling, faces unseen."),
("brain_intuition_light_dark","Trực giác nhận ra trước khi gọi tên","Abstract noir image of a faint light flickering inside a dark doorway, symbol of intuition and unease."),
("central_district_near_campus_streets","Khu trung tâm gần trường","Street level view of old central Nanjing lanes near a university at dawn, low buildings, misty, empty."),
("empty_alley_early_hours","Kẻ hiểu giờ nào vắng người","A deserted narrow alley in the early morning hours with closed shutters and a single lamp, quiet."),
("bicycle_with_load_dawn_street","Xe đạp chở đồ lúc sớm","A 1990s bicycle with a heavy wrapped load on the rear rack parked on an empty misty street at dawn."),
("question_mark_lamp_assumption","Giả định, không phải kết luận","A desk with a lamp and a blank notepad with a pencil lying across it, "+B+", thoughtful."),
("geographic_profiling_blank_map_pins","Lập hồ sơ địa lý","A large blank city map pinned to a wall with several red pins and no labels, "+B+", dim office light."),
("criminologist_desk_1990s_computer","Kim Rossmo phát triển công thức","A 1990s research office desk with a boxy computer monitor glowing blank, scattered plain papers, night."),
("concentric_rings_distance_decay","Suy giảm theo khoảng cách và vùng đệm","Concentric rings of light spreading on dark water, abstract visualization of distance decay."),
("buffer_zone_neighborhood_aerial","Vùng đệm quanh nơi quen thuộc","Aerial night view of a residential neighborhood with a faint ring of darkness around one block, abstract."),
("map_and_magnifier_caution","Bản đồ chỉ gợi ý nơi tìm","A magnifying glass resting on a blank paper map with no labels, "+B+", cautious mood."),
("ordinary_surface_doorways","Ẩn sau bề mặt bình thường nhất","A row of identical apartment doors in an old Chinese building corridor, all closed, ordinary and anonymous."),
("1996_chinese_city_changing_cranes","Thành phố Trung Quốc 1996 thay đổi nhanh","A 1990s Chinese city skyline with construction cranes and half built towers at dusk, migrant crowds below as silhouettes."),
("hand_written_registers_no_phones","Sổ hộ khẩu viết tay, chưa có điện thoại di động","A neighborhood office desk stacked with old paper registers with "+B+", a rotary telephone, no computers, dim light."),
("urban_blind_spot_fog_alley","Điểm mù đô thị","Thick fog filling narrow alleys of an old city at night, bicycles parked, silent."),
("police_briefing_room_1996","Công an Nam Kinh tổ chức rà soát","A 1990s police briefing room with rows of silhouetted officers facing a blank board, faces hidden."),
("door_to_door_checks_alley","Rà soát người quen và nơi cô có thể đến","Silhouetted officers knocking on doors along a narrow residential lane at night, flashlights, faces hidden."),
("fading_photographs_old_case","Ký ức nhân chứng phai mờ","Faded blank photographs scattered on a dusty table in a dim archive, "+B+", passage of time."),
("evidence_bags_sealed_log","Niêm phong vật chứng có ghi nhận","Plain sealed evidence bags on a steel table beside a closed logbook, "+B+", sterile light."),
("cold_storage_evidence_shelves","Chuỗi lưu giữ vật chứng","Rows of sealed plain boxes in a cold evidence storage room, metal shelves, blue light, "+B+"."),
("archivist_hands_storing_files","Công việc thầm lặng của người lưu hồ sơ","A silhouetted archivist placing a plain box on a high shelf in a quiet archive, face unseen, soft light."),
("human_wave_officers_crowd","Chiến thuật biển người","A large crowd of silhouetted police officers in 1990s winter uniforms gathered in a courtyard, seen from above, faces hidden."),
("home_kitchen_inspection_flashlights","Nhiều cán bộ đến khám xét nhà","Silhouettes of officers with flashlights inspecting a modest 1990s apartment, faces hidden, tense."),
("trash_bins_alley_checked","Bị kiểm tra chỉ vì đổ rác gần đó","Old metal trash bins in a quiet alley at dawn, an officer silhouette in the distance, faces hidden."),
("dna_sample_kit_2008","Lấy mẫu ADN người thân năm 2008","A plain DNA sample kit with sterile swabs on a clean table, "+B+", clinical light."),
("investigator_looking_back_window","Điều tra viên nhìn lại sau nhiều năm","A silhouetted older investigator standing at a window looking at a city at night, face in shadow."),
("hallway_of_doors_knocked","Những cánh cửa đã gõ","A long residential hallway with many closed doors under dim lights, memory and doubt."),
("passing_torch_lamp_desk","Hy vọng người đến sau có công cụ","A desk lamp passing light onto an empty new desk with a modern laptop with a blank screen, hope."),
("glowing_forum_screens_dark_room","Mạng xã hội tự viết câu trả lời","Several old computer monitors glowing blank in a dark room, faint light on an empty chair, "+B+"."),
("crowd_shadows_pointing_suspicion","Đám đông nghi ngờ người viết phân tích","Many silhouetted hands pointing toward a single figure in a spotlight, faces hidden, crowd suspicion."),
("sister_silhouette_correcting_rumors","Chị gái lên tiếng đính chính","A silhouetted woman seen from behind standing at a window, face hidden, determined posture, soft light."),
("torn_fake_photographs","Ảnh giả lan truyền","Torn blank photographs scattered on a dark floor, "+B+", symbol of fakes."),
("unfinished_puzzle_mind_fills","Não lấp đầy chỗ trống","An unfinished jigsaw puzzle with a missing central piece on a dark table, lamp light."),
("magnifier_selective_details","Thiên kiến xác nhận","A magnifying glass highlighting only one small area of a blank table full of scattered plain cards."),
("echo_chamber_whispers","Tin đồn lặp lại thành sự thật","Many old telephones with tangled cords in a dark room, metaphor for an echo chamber of rumor."),
("1920s_psychology_lab_waitress_cafe","Thí nghiệm Zeigarnik năm 1927","A 1920s Berlin café interior with empty tables and coffee cups, sepia noir light, no people."),
("curiosity_lamp_real_people","Sau mỗi giả thuyết là người thật","A warm lamp beside an empty family chair in a modest home, real people behind every theory."),
("staying_still_ordinary_street","Ở lại sống như cũ","An ordinary residential building at evening with lit windows, one window dark, quiet."),
("interrogation_table_calm_vs_tremble","Bình thản không phải là bằng chứng","An empty interrogation table with two chairs facing each other under a hanging lamp."),
("dusty_mirror_self_justification","Tự bào chữa để sống với bí mật","A dusty mirror in a dim room reflecting nothing but darkness, metaphor for self justification."),
("decades_of_silence_clock_dust","Im lặng kéo dài hàng thập kỷ","A dusty stopped clock on a shelf covered in cobwebs, decades of silence."),
("ministry_building_2016_morning","Năm 2016, Cục Cảnh sát Hình sự lên tiếng","A large official government building in Beijing at morning, grey sky, wide steps, no people."),
("law_books_gavel_no_time_limit","Không bị giới hạn thời hiệu","Thick law books with blank spines and a wooden gavel on a desk, "+B+", serious light."),
("nanjing_police_building_2022","Năm 2022 cảnh sát Nam Kinh bác tin đồn","A modern Chinese police headquarters exterior at dusk, lights on, no visible signage."),
("modern_nanjing_skyline_changed","Nam Kinh đã thay đổi rất nhiều","Modern Nanjing skyline at dusk with glass towers along a river, contrasting with old rooftops in the foreground."),
("open_file_single_lamp","Hồ sơ vẫn mở","An open plain case folder on a dark desk under a single lamp, "+B+"."),
("family_home_window_daughter_never_home","Một người con, người em không trở về","A rural home window at dusk with a single bowl and chair at the table, empty seat, sorrow."),
("courthouse_steps_2021_lawsuit","Gia đình kiện Đại học Nam Kinh năm 2021","Grey courthouse steps on a spring morning, empty, solemn, no visible signage."),
("withdrawn_folder_on_bench","Rút đơn kiện, câu hỏi vẫn còn","A closed plain folder lying on an empty courthouse bench, "+B+", quiet."),
("parents_moved_old_house_closed","Nhà cũ đóng cửa, bố mẹ đến ở với chị","An old rural house with its door locked and windows shuttered, overgrown yard, melancholic."),
("tomb_sweeping_day_no_grave","Tiết Thanh minh, không có mộ phần","A misty hillside on a spring morning with incense smoke rising beside an empty patch of spring grass, gentle sorrow."),
("tv_set_drama_glow","Phim truyền hình năm 2023","An old television set glowing in a dark living room with an empty sofa, screen blank."),
("mediation_table_2025","Hoà giải năm 2025","A plain meeting room table with two empty chairs facing each other and a glass of water, soft light."),
("memory_candle_protect","Người sống bảo vệ ký ức người đã khuất","A single candle burning steadily in a dark room, gentle protective light."),
("unfinished_road_into_fog","Mất mát không có điểm khép","A road disappearing into thick fog with no visible end, ambiguous loss."),
("researcher_study_1970s","Pauline Boss và khái niệm mất mát mơ hồ","A 1970s university study room with bookshelves of plain blank spines and a typewriter, warm light, no people."),
("living_with_question_window_rain","Học sống cùng câu hỏi","A rain soaked window with a cup of tea on the sill, quiet acceptance."),
("incense_and_ritual_shape_grief","Nghi lễ cho nỗi đau một hình hài","A small home altar with incense and a flower, no photograph, soft candlelight, "+B+"."),
("community_lanterns_remember","Cộng đồng ghi nhớ nạn nhân","Paper lanterns floating on a calm river at night, gentle remembrance."),
("pointing_finger_shadow_victim","Buộc tội không bằng chứng","A shadow of an accusing pointing finger on a blank wall, ominous."),
("family_interview_room_2016","Cuộc phỏng vấn gia đình đầu năm 2016","A simple rural living room with two empty chairs and a microphone stand, soft light, 2016."),
("hands_holding_cup_forgiveness","Lời tha thứ của người chị","Silhouetted hands gently holding a cup of tea by a window, face unseen, quiet strength."),
("door_closing_on_shadow_freedom","Tha thứ để kẻ thủ ác không chiếm cuộc đời","A door closing on a dark shadow, the room becoming bright, emotional release."),
("unanswered_letter_box","Lời đề nghị chưa được hồi đáp","An empty old mailbox on a gate at dusk, lid open, nothing inside."),
("empty_courtroom_no_verdict","Chưa có bản án","An empty courtroom with a vacant judge's bench under dim light, no verdict."),
("confession_chair_light","Lời thú tội, dù muộn","A single empty chair in a pool of light in a dark room."),
("modern_dna_lab_blue_light","Pháp y hôm nay khác xa 1996","A modern forensic DNA laboratory with blue light, sequencers and sterile benches, no people."),
("baiyin_city_dusk","Vụ án Bạch Ngân được phá năm 2016","A northwestern Chinese industrial city at dusk with mountains behind, hazy, quiet streets."),
("dna_sample_retest_racks","Xét nghiệm lại kho mẫu ADN cũ","Racks of plain unlabeled sample tubes in a lab fridge, cold light, "+B+"."),
("small_shop_inside_school_arrest","Bắt giữ tại một cửa hàng nhỏ","A small modest shop counter inside a school compound, silhouettes of officers at the door, faces hidden."),
("nanjing_1992_campus_night","Vụ năm 1992 tại Nam Kinh","An old Nanjing medical college campus at night in the early 1990s, quiet building, lamps."),
("mountain_of_files_15600","Hơn 15.600 người được rà soát","A towering wall of plain file boxes in an archive, a tiny silhouette standing before it, "+B+"."),
("preserved_samples_1992_freezer","Dấu vết được bảo quản từ 1992","An old laboratory freezer with plain sealed sample boxes, frost, dim light."),
("dna_profile_screen_2002","Hồ sơ ADN năm 2002","An early 2000s computer screen glowing with an abstract DNA band pattern, no text, dark lab."),
("old_file_not_dead_lamp","Hồ sơ cũ không phải hồ sơ chết","An old case box under a fresh beam of light on an archive shelf, hope."),
("student_today_phone_dusk","Một sinh viên hôm nay","A modern university campus at dusk with a lone bench and a smartphone glowing on it, screen blank."),
("phone_message_safe_walk","Nhắn cho ai đó biết mình ở đâu","A smartphone with a blank glowing screen in a hand silhouette on a lit evening path, face unseen."),
("dorm_door_knock_night","Hỏi ngay khi bạn chưa về","A modern dormitory door at night with a hand silhouette about to knock, warm corridor light."),
("three_lamps_lessons","Ba điều đáng giữ lại","Three lit street lamps along a quiet path at night, guiding light, hopeful."),
("winter_flowers_remember_her","Người đáng được nhớ là cô","A small bouquet of white flowers resting on a snowy bench in a quiet Nanjing park at dawn, remembrance."),
("amber_eyes_closing_file_card","Thẻ kết: hồ sơ khép lại, đôi mắt hổ phách","Close shot of a closed black case folder "+B+", resting on a dark table, two glowing amber eyes watching from the darkness behind it, warm amber glow."),
]
it = [x for x in json.loads(Path('.work/timeline_s_EN_t54.json').read_text())['items'] if '#' in str(x['id'])]
G, cur = [], []
dur = lambda g: g[-1]['end'] - g[0]['start']
for x in it:
    if cur and (x['element'] != cur[-1]['element'] or dur(cur + [x]) > 13.5 or len(cur) >= 3):
        G.append(cur); cur = []
    cur.append(x)
G.append(cur)
assert len(G) == len(J), (len(G), len(J))
# --- 30/12/2026 (sau khi kéo máy dựng): GIỮ 160 job đã có ảnh, chỉ thêm job cho câu mới ---
BK = Path('.work/_cu/t54_truoc_mo_rong_lan2_29122026/work')
def sents(p):
    out = []
    def w(o):
        if isinstance(o, dict):
            if '#' in str(o.get('id', '')) and isinstance(o.get('text'), str): out.append((o['id'], o['text']))
            for v in o.values(): w(v)
        elif isinstance(o, list):
            for v in o: w(v)
    w(json.loads(Path(p).read_text())); return out
old = sents(BK / 'script_tap54_EN.json'); new = sents('.work/script_tap54_EN.json')
t2o = {}
for i, t in old: t2o.setdefault(t, i)
base = json.loads((BK / 'bg_jobs_tap54_160job_maydung.json').read_text())
c2j = {c.strip(): k for k, j in enumerate(base) for c in j['sentences'].split(',')}
own = [c2j.get(t2o.get(t)) for _, t in new]
# job bị chèn giữa: giữ đoạn liền đầu tiên, đoạn sau coi như câu mới (H28e)
done, prev = set(), None
for n, k in enumerate(own):
    if k is not None and k != prev and k in done: own[n] = None; continue
    if k is not None: done.add(k)
    prev = k if own[n] is not None else None
OVR = {  # câu mới chỉ nhận một phần nhóm ⇒ prompt riêng khớp lời (H3)
 "4.07#10": ("empty_family_table_real_people","Sau mỗi giả thuyết là những con người thật","A modest family dinner table with four empty chairs and steaming tea cups under a warm lamp, quiet presence of real people, no faces."),
 "4.08#6": ("winter_lamp_street_thirty_years","Gần ba mươi năm từ buổi tối mùa đông ấy","An old winter street lamp glowing in light snow on an empty Nanjing lane at evening, nostalgic, sense of decades passing."),
}
gid = {x['id']: gi for gi, g in enumerate(G) for x in g}
newjobs, cnt, cur = [], {}, None
for n, (sid, _) in enumerate(new):
    if own[n] is not None: cur = None; continue
    key = gid[sid]
    if cur is None or cur['_g'] != key:
        a = int(sid[0]); cnt[a] = cnt.get(a, 0) + 1
        slug, desc, pr = OVR.get(sid, J[key])
        cur = {"name": f"t54_a{a}_m{cnt[a]:02d}_{slug}", "act": a, "_ids": [], "desc": desc, "prompt": pr, "_g": key, "_new": True}
        newjobs.append(cur)
    cur['_ids'].append(sid)
jobs = []
for k, j in enumerate(base):
    ids = [sid for n, (sid, _) in enumerate(new) if own[n] == k]
    jobs.append(dict(j, sentences=",".join(ids)))
for j in newjobs:
    j['sentences'] = ",".join(j.pop('_ids')); j.pop('_g'); j.pop('_new')
order = {sid: n for n, (sid, _) in enumerate(new)}
out = sorted(jobs + newjobs, key=lambda j: order[j['sentences'].split(',')[0]])
p = Path('.work/bg_jobs_tap54.json')
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(out), 'jobs =', len(jobs), 'giữ (đã có ảnh) +', len(newjobs), 'mới ->', p)
for j in newjobs: print('  MỚI', j['name'], j['sentences'])
