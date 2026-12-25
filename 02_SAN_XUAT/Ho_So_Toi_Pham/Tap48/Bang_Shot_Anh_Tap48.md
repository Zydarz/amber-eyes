# BẢNG MAPPING SHOT ↔ ẢNH NỀN · TẬP 48

- Nguồn: `.work/bg_jobs_tap48.json` + kịch bản VN hiện tại · **135 shot · 135 ảnh khác nhau · ảnh bị dùng lặp ở >1 shot: 0** · phủ 240/240 câu
- Ảnh đã có file `assets/bg/`: **135/135** · Tổng thời lượng ƯỚC LƯỢNG: 33.5 phút (chỉ để tham khảo; thời lượng thật lấy từ `timeline_s` sau khi có audio, H14)
- **LUẬT DỰNG (AGENTS.md H28):** AI dựng video PHẢI đọc file này (hoặc `.work/shot_map_tap48.json`) và dùng **đúng ảnh ở cột Tên ảnh cho đúng câu ở cột Câu** — CẤM tự chọn ảnh theo chủ đề, CẤM lặp ảnh, CẤM đổi thứ tự. Trước khi dựng chạy `py -3 .work/map_shot_anh.py --check 48` phải ĐẠT.
- Cách dùng: dựng theo đúng thứ tự dòng; shot bắt đầu ở câu đầu của cột Câu và kéo tới hết câu cuối; ảnh = cột Tên ảnh.
- Lỗi mapping (cần xử lý): 0
- Shot dài ước > 15 s (H10, chỉ ước lượng — kiểm lại khi có timeline): 80 · > 30 s (H22): 0

| Shot | Hồi | Câu (đầu – cuối) | Số câu | Ước (s) | Tên ảnh (`assets/bg/<tên>.png`) | Có file | Mô tả cảnh |
|---|---|---|---|---|---|---|---|
| 1-001 | 1 | `1.02#1 – 1.02#2` | 2 | 19.2 | `t48_a1_01_dunedin_dark_family_house_windows` | ✅ | Căn nhà gia đình Bain chìm trong đêm, những ô cửa tối ẩn chứa rạn nứt vô hình, thành phố Dunedin ở phía xa. |
| 1-002 | 1 | `1.02#3` | 1 | 14.1 | `t48_a1_02_every_street_winter_dawn_house` | ✅ | Ngôi nhà ở đường Every, khu Andersons Bay, trong rạng sáng mùa đông. |
| 1-003 | 1 | `1.02#4 – 1.02#5` | 2 | 15.1 | `t48_a1_03_hallway_telephone_lone_silhouette` | ✅ | Bóng người một mình bên chiếc điện thoại trong hành lang tối, David Bain, người duy nhất sống sót. |
| 1-004 | 1 | `1.02#6 – 1.02#7` | 2 | 20.1 | `t48_a1_04_dunedin_harbour_city_stunned` | ✅ | Thành phố Dunedin ven biển rúng động, tâm điểm dư luận khắp thế giới. |
| 1-005 | 1 | `1.02#8 – 1.02#9` | 2 | 14.0 | `t48_a1_05_press_vans_cordon_tape_crowd` | ✅ | Xe của báo chí và dải phong toả, đám đông bóng người lặng ngắt. |
| 1-006 | 1 | `1.02#10` | 1 | 8.0 | `t48_a1_06_empty_dining_room_closed_door` | ✅ | Phòng ăn trống của gia đình, cánh cửa đóng kín. |
| 1-007 | 1 | `1.02#11 – 1.02#12` | 2 | 15.3 | `t48_a1_07_winter_neighbourhood_suspicion_street` | ✅ | Khu phố mùa đông ngột ngạt nghi hoặc, ai cũng đóng cửa. |
| 1-008 | 1 | `1.04#1 – 1.04#2` | 2 | 15.6 | `t48_a1_08_emergency_dispatch_room_1990s` | ✅ | Phòng tiếp nhận cuộc gọi khẩn cấp thập niên chín mươi, bóng điều phối viên. |
| 1-009 | 1 | `1.04#3` | 1 | 10.4 | `t48_a1_09_patrol_car_arrives_cold_dawn` | ✅ | Xe tuần tra đầu tiên đến nơi trong sương lạnh. |
| 1-010 | 1 | `1.04#4 – 1.04#5` | 2 | 17.6 | `t48_a1_10_empty_armchair_wooden_staircase` | ✅ | Chiếc ghế bành trống và cầu thang gỗ im lìm trong căn nhà. |
| 1-011 | 1 | `1.04#6` | 1 | 11.6 | `t48_a1_11_investigators_doorway_question` | ✅ | Các điều tra viên bóng đen đứng ở ngưỡng cửa cân nhắc giả thuyết. |
| 1-012 | 1 | `1.04#7 – 1.04#8` | 2 | 15.6 | `t48_a1_12_cordoned_rooms_forensic_lamps` | ✅ | Căn phòng phong toả, kỹ thuật viên pháp y bóng đen cùng đèn soi. |
| 1-013 | 1 | `1.04#9 – 1.04#10` | 2 | 12.6 | `t48_a1_13_unmade_beds_cold_light` | ✅ | Những chiếc giường trống chưa kịp dọn, ánh sáng lạnh. |
| 1-014 | 1 | `1.04#11 – 1.04#12` | 2 | 15.1 | `t48_a1_14_ballistics_reconstruction_strings_room` | ✅ | Dựng lại hiện trường trong căn phòng trống bằng sợi dây đo. |
| 1-015 | 1 | `1.05#1 – 1.05#2` | 2 | 14.8 | `t48_a1_15_police_cordon_church_spire` | ✅ | Dây phong toả trên phố, tháp nhà thờ phía xa. |
| 1-016 | 1 | `1.05#3 – 1.05#4` | 2 | 15.3 | `t48_a1_16_empty_primary_school_playground` | ✅ | Sân trường tiểu học vắng lặng buổi sáng mùa đông. |
| 1-017 | 1 | `1.05#5 – 1.05#6` | 2 | 17.0 | `t48_a1_17_shuttered_lane_dusk_peering` | ✅ | Con ngõ lúc chạng vạng, cửa sổ khép, bóng người hé nhìn. |
| 1-018 | 1 | `1.05#7 – 1.05#8` | 2 | 15.3 | `t48_a1_18_neighbours_corner_huddle` | ✅ | Hàng xóm tụ lại thành nhóm bóng đen ở góc đường. |
| 1-019 | 1 | `1.05#9 – 1.05#10` | 2 | 14.0 | `t48_a1_19_locked_doors_empty_winter_street` | ✅ | Những cánh cửa khoá chặt, phố vắng, lời thì thầm. |
| 1-020 | 1 | `1.06#1 – 1.06#2` | 2 | 19.8 | `t48_a1_20_family_home_divided_lit_windows` | ✅ | Các ô cửa sáng đèn riêng rẽ, mỗi người một thế giới. |
| 1-021 | 1 | `1.06#3` | 1 | 9.6 | `t48_a1_21_garden_caravan_night_lit_window` | ✅ | Chiếc xe lưu động ở góc vườn, cửa sổ sáng nhỏ. |
| 1-022 | 1 | `1.06#4 – 1.06#5` | 2 | 18.1 | `t48_a1_22_austere_bare_hallway_plain_room` | ✅ | Không gian nghiêm khắc, hành lang trống, căn phòng tĩnh lặng. |
| 1-023 | 1 | `1.06#6 – 1.06#7` | 2 | 14.8 | `t48_a1_23_closed_bedroom_doors_kitchen_table` | ✅ | Các cánh cửa phòng đóng kín quanh bàn bếp lạnh lẽo. |
| 1-024 | 1 | `1.06#8 – 1.06#9` | 2 | 16.7 | `t48_a1_24_two_chairs_far_apart_long_room` | ✅ | Hai chiếc ghế đặt xa nhau trong căn phòng dài, khoảng cách im lặng. |
| 1-025 | 1 | `1.06#10` | 1 | 6.0 | `t48_a1_25_cracked_window_shadows_gathering` | ✅ | Cửa sổ nứt, bóng tối tích tụ. |
| 1-026 | 1 | `1.06#11 – 1.06#12` | 2 | 12.8 | `t48_a1_26_dark_stairwell_basement_pressure` | ✅ | Cầu thang tối xuống tầng dưới như chiếc lồng áp lực. |
| 2-027 | 2 | `2.02#1 – 2.02#2` | 2 | 18.1 | `t48_a2_01_cluttered_house_interior_chaos` | ✅ | Ngôi nhà hỗn loạn đồ đạc chất đống, không phải tổ ấm. |
| 2-028 | 2 | `2.02#3 – 2.02#4` | 2 | 17.3 | `t48_a2_02_silhouette_garden_looking_old_house` | ✅ | Bóng chàng trai ngoài vườn ngước nhìn ngôi nhà cũ lúc chạng vạng. |
| 2-029 | 2 | `2.02#5` | 1 | 9.6 | `t48_a2_03_empty_plot_fantasy_new_dawn` | ✅ | Mảnh đất trống sáng rực lên trong ảo tưởng tái sinh. |
| 2-030 | 2 | `2.02#6 – 2.02#7` | 2 | 14.0 | `t48_a2_04_opera_stage_empty_spotlight` | ✅ | Sân khấu opera trống dưới vệt đèn sân khấu. |
| 2-031 | 2 | `2.02#8 – 2.02#9` | 2 | 16.7 | `t48_a2_05_cyclist_silhouette_steep_dunedin_hill` | ✅ | Bóng người đạp xe lên con dốc Dunedin lúc tinh mơ với túi vải. |
| 2-032 | 2 | `2.02#10` | 1 | 11.0 | `t48_a2_06_fork_in_dawn_road_two_paths` | ✅ | Ngã rẽ đường sáng sớm, hai lối đi khác nhau. |
| 2-033 | 2 | `2.02#11 – 2.02#12` | 2 | 14.8 | `t48_a2_07_theatre_half_house_half_split_scene` | ✅ | Cảnh chia đôi: nhà hát thanh lịch và ngôi nhà tối. |
| 2-034 | 2 | `2.02#13` | 1 | 8.0 | `t48_a2_08_dark_room_blank_notebook_lamp` | ✅ | Căn phòng tối với cuốn sổ trống và ngọn đèn bàn. |
| 2-035 | 2 | `2.03#1 – 2.03#2` | 2 | 18.1 | `t48_a2_09_theatre_mask_dressing_table` | ✅ | Mặt nạ sân khấu trên bàn trang điểm, bộ lễ phục treo bên cạnh. |
| 2-036 | 2 | `2.03#3 – 2.03#4` | 2 | 17.0 | `t48_a2_10_oppressive_kitchen_window_silhouette` | ✅ | Căn bếp ngột ngạt, bóng chàng trai bên cửa sổ. |
| 2-037 | 2 | `2.03#5 – 2.03#6` | 2 | 18.7 | `t48_a2_11_photo_frames_face_down_shelf` | ✅ | Khung ảnh gia đình úp xuống trên giá, sự đồng cảm bị tắt. |
| 2-038 | 2 | `2.03#7 – 2.03#8` | 2 | 17.3 | `t48_a2_12_hilltop_night_city_lights_freedom` | ✅ | Bóng người trên đồi nhìn xuống ánh đèn thành phố, khát khao tự do. |
| 2-039 | 2 | `2.03#9 – 2.03#10` | 2 | 16.5 | `t48_a2_13_corridor_two_doors_light_dark` | ✅ | Hành lang hẹp giữa hai cánh cửa, một sáng một tối. |
| 2-040 | 2 | `2.03#11 – 2.03#12` | 2 | 13.1 | `t48_a2_14_shadow_climbing_wall_dark_glass` | ✅ | Bóng đen nhân đôi trên tường và mặt kính tối. |
| 2-041 | 2 | `2.03#13 – 2.03#14` | 2 | 13.7 | `t48_a2_15_kitchen_counter_objects_dim_light` | ✅ | Vật dụng trên mặt bếp dưới ánh đèn mờ, những toan tính ngầm. |
| 2-042 | 2 | `2.05#1 – 2.05#2` | 2 | 17.0 | `t48_a2_16_forensic_lab_evidence_bags_lamp` | ✅ | Phòng thí nghiệm pháp y, túi chứng cứ trống dưới đèn sáng. |
| 2-043 | 2 | `2.05#3` | 1 | 9.6 | `t48_a2_17_locked_wooden_cabinet_closet` | ✅ | Tủ gỗ khoá trong góc phòng. |
| 2-044 | 2 | `2.05#4 – 2.05#5` | 2 | 19.0 | `t48_a2_18_boys_bedroom_disarranged_empty` | ✅ | Phòng ngủ cậu bé trống, chăn gối xô lệch trong ánh bình minh lạnh. |
| 2-045 | 2 | `2.05#6 – 2.05#7` | 2 | 15.1 | `t48_a2_19_spectacles_missing_lens_open_drawer` | ✅ | Cặp kính thiếu một tròng và ngăn kéo mở. |
| 2-046 | 2 | `2.05#8` | 1 | 6.0 | `t48_a2_20_plain_white_gloves_under_bed` | ✅ | Đôi găng tay trắng nằm dưới gầm giường. |
| 2-047 | 2 | `2.05#9 – 2.05#10` | 2 | 15.3 | `t48_a2_21_washing_machine_dim_kitchen_clothes` | ✅ | Máy giặt hoạt động trong bếp tối, quần áo ướt. |
| 2-048 | 2 | `2.05#11` | 1 | 7.4 | `t48_a2_22_investigators_silhouettes_doorway_dawn` | ✅ | Điều tra viên bóng đen ở cửa nhà lúc bình minh, nghi vấn về lời khai. |
| 2-049 | 2 | `2.05#12 – 2.05#13` | 2 | 15.1 | `t48_a2_23_lone_survivor_silhouette_stepping_out_house` | ✅ | Bóng người duy nhất bước ra khỏi ngôi nhà trong ánh sáng lạnh. |
| 2-050 | 2 | `2.06#1 – 2.06#2` | 2 | 18.4 | `t48_a2_24_funeral_flowers_church_steps` | ✅ | Hoa tưởng niệm đặt trên bậc thềm nhà thờ, ô đen từ xa. |
| 2-051 | 2 | `2.06#3 – 2.06#4` | 2 | 19.0 | `t48_a2_25_choir_silhouettes_uneasy_cold` | ✅ | Bóng người trong dàn nhạc và hàng xóm thấp thỏm giữa trời lạnh. |
| 2-052 | 2 | `2.06#5 – 2.06#6` | 2 | 16.5 | `t48_a2_26_church_pews_five_wreaths_lone_figure` | ✅ | Hàng ghế nhà thờ và năm vòng hoa, bóng chàng trai lặng lẽ. |
| 2-053 | 2 | `2.06#7 – 2.06#8` | 2 | 14.8 | `t48_a2_27_friends_apart_gap_silhouettes` | ✅ | Bạn bè đứng xa nhau, khoảng cách vô hình. |
| 2-054 | 2 | `2.06#9 – 2.06#10` | 2 | 14.2 | `t48_a2_28_parish_hall_whispers_university_corridor` | ✅ | Lời xì xầm lan trong hội trường giáo xứ và hành lang đại học. |
| 2-055 | 2 | `2.07#1 – 2.07#2` | 2 | 19.0 | `t48_a2_29_golden_halo_spotlight_singer_silhouette` | ✅ | Vầng sáng ấm quanh bóng ca sĩ trên sân khấu, hiệu ứng hào quang. |
| 2-056 | 2 | `2.07#3 – 2.07#4` | 2 | 19.0 | `t48_a2_30_applauding_audience_silhouettes_stage` | ✅ | Khán giả bóng đen vỗ tay, lời ngợi khen củng cố niềm tin. |
| 2-057 | 2 | `2.07#5 – 2.07#6` | 2 | 18.1 | `t48_a2_31_backstage_mirror_masks_row` | ✅ | Hậu trường với gương và hàng mặt nạ sân khấu. |
| 2-058 | 2 | `2.07#7` | 1 | 8.2 | `t48_a2_32_detective_table_magnifier_blank_files` | ✅ | Bàn làm việc điều tra viên, kính lúp trên hồ sơ trống. |
| 2-059 | 2 | `2.07#8 – 2.07#9` | 2 | 17.0 | `t48_a2_33_overconfident_silhouette_walks_bright_street` | ✅ | Bóng người tự tin bước đi, tin mọi toan tính đều hoàn hảo. |
| 3-060 | 3 | `3.02#1` | 1 | 9.9 | `t48_a3_01_police_station_dawn_arrival_1994` | ✅ | Đồn cảnh sát lúc bình minh, xe chở nghi phạm đến. |
| 3-061 | 3 | `3.02#2 – 3.02#3` | 2 | 19.0 | `t48_a3_02_interrogation_room_steel_table_lamp` | ✅ | Phòng thẩm vấn với bàn thép, hai ghế và một ngọn đèn. |
| 3-062 | 3 | `3.02#4 – 3.02#5` | 2 | 15.9 | `t48_a3_03_young_man_seated_head_lowered_folder` | ✅ | Bóng chàng trai ngồi cúi đầu, bàn có hồ sơ trống. |
| 3-063 | 3 | `3.02#6 – 3.02#7` | 2 | 17.8 | `t48_a3_04_two_detectives_facing_silhouettes` | ✅ | Hai điều tra viên bóng đen đối diện nhau trên bàn. |
| 3-064 | 3 | `3.02#8 – 3.02#9` | 2 | 14.0 | `t48_a3_05_blank_folders_spread_on_table` | ✅ | Các tập hồ sơ trống trải trên mặt bàn. |
| 3-065 | 3 | `3.02#10 – 3.02#11` | 2 | 14.2 | `t48_a3_06_police_corridor_night_door_closing` | ✅ | Hành lang đồn cảnh sát về đêm, cửa đang đóng lại. |
| 3-066 | 3 | `3.04#1 – 3.04#2` | 2 | 17.0 | `t48_a3_07_bicycle_leaning_gate_dawn` | ✅ | Chiếc xe đạp tựa cổng nhà lúc bình minh, mốc thời gian buổi sáng. |
| 3-067 | 3 | `3.04#3` | 1 | 10.2 | `t48_a3_08_clasped_hands_steel_table_closeup` | ✅ | Đôi bàn tay đan chặt trên mặt bàn thép. |
| 3-068 | 3 | `3.04#4 – 3.04#5` | 2 | 19.5 | `t48_a3_09_spectacles_on_table_silence` | ✅ | Cặp kính thiếu một tròng đặt trên bàn, căn phòng lặng đi. |
| 3-069 | 3 | `3.04#6 – 3.04#7` | 2 | 15.3 | `t48_a3_10_landline_phone_dark_hallway_head_bowed` | ✅ | Điện thoại bàn trong hành lang tối, bóng người cúi đầu. |
| 3-070 | 3 | `3.04#8 – 3.04#9` | 2 | 16.7 | `t48_a3_11_chessboard_midgame_interrogation_table` | ✅ | Bàn cờ dang dở giữa bàn thẩm vấn, chiếc bẫy logic. |
| 3-071 | 3 | `3.04#10 – 3.04#11` | 2 | 14.0 | `t48_a3_12_suspect_turning_away_door_ajar` | ✅ | Bóng nghi phạm quay đi, cửa phòng hé mở. |
| 3-072 | 3 | `3.04#12 – 3.04#13` | 2 | 14.5 | `t48_a3_13_suspect_staring_bare_tabletop` | ✅ | Bóng người nhìn xuống mặt bàn trống, im lặng tuyệt đối. |
| 3-073 | 3 | `3.05#1 – 3.05#2` | 2 | 18.7 | `t48_a3_14_psychologist_behind_one_way_glass` | ✅ | Bóng chuyên gia quan sát qua tấm kính một chiều. |
| 3-074 | 3 | `3.05#3 – 3.05#4` | 2 | 19.2 | `t48_a3_15_beige_computer_dark_screen_study` | ✅ | Chiếc máy tính thập niên chín mươi màu be với màn hình tối trong phòng làm việc. |
| 3-075 | 3 | `3.05#5 – 3.05#6` | 2 | 19.8 | `t48_a3_16_cracked_theatre_mask_plaster` | ✅ | Mặt nạ sân khấu nứt dần, lớp ngụy trang rạn. |
| 3-076 | 3 | `3.05#7 – 3.05#8` | 2 | 15.1 | `t48_a3_17_silhouette_retreat_corner_silence` | ✅ | Bóng người thu mình vào góc phòng im lặng. |
| 3-077 | 3 | `3.05#9 – 3.05#10` | 2 | 15.9 | `t48_a3_18_cold_stone_courthouse_corridor` | ✅ | Hành lang đá lạnh của toà án, bước chân vắng. |
| 3-078 | 3 | `3.05#11 – 3.05#12` | 2 | 13.1 | `t48_a3_19_empty_courtroom_dock_gallery` | ✅ | Ghế bị cáo và khán phòng trống của phòng xử án. |
| 3-079 | 3 | `3.05#13 – 3.05#14` | 2 | 13.7 | `t48_a3_20_closed_case_folders_dark_desk` | ✅ | Những hồ sơ khép lại trên bàn tối. |
| 3-080 | 3 | `3.06#1 – 3.06#2` | 2 | 17.3 | `t48_a3_21_violet_uv_lamp_hallway_floor` | ✅ | Hành lang tối dưới ánh đèn tia cực tím, kỹ thuật viên bóng đen. |
| 3-081 | 3 | `3.06#3 – 3.06#4` | 2 | 18.7 | `t48_a3_22_faint_glowing_footprints_wood_floor` | ✅ | Dấu chân tất mờ phát sáng xanh tím trên sàn gỗ. |
| 3-082 | 3 | `3.06#5 – 3.06#6` | 2 | 16.7 | `t48_a3_23_dark_sweater_lab_ballistic_strings` | ✅ | Chiếc áo len sẫm treo trong phòng thí nghiệm, dây đo quỹ đạo trong phòng trống. |
| 3-083 | 3 | `3.06#7 – 3.06#8` | 2 | 16.5 | `t48_a3_24_living_room_computer_glow_early_morning` | ✅ | Máy tính phòng khách phát sáng yếu lúc sáng sớm. |
| 3-084 | 3 | `3.06#9 – 3.06#10` | 2 | 17.8 | `t48_a3_25_empty_study_chair_desk` | ✅ | Chiếc ghế trống trước bàn làm việc yên ắng. |
| 3-085 | 3 | `3.06#11` | 1 | 6.0 | `t48_a3_26_forensic_lab_dawn_closed_files` | ✅ | Phòng pháp y lúc bình minh, hồ sơ đã khép. |
| 4-086 | 4 | `4.02#1` | 1 | 8.2 | `t48_a4_01_dunedin_high_court_exterior_1995` | ✅ | Toà án Tối cao Dunedin năm một chín chín lăm. |
| 4-087 | 4 | `4.02#2 – 4.02#3` | 2 | 17.6 | `t48_a4_02_jury_box_empty_wooden_courtroom` | ✅ | Ghế bồi thẩm đoàn trống trong phòng xử án gỗ. |
| 4-088 | 4 | `4.02#4 – 4.02#5` | 2 | 17.8 | `t48_a4_03_prison_gate_heavy_door_dusk` | ✅ | Cánh cổng nhà tù nặng nề lúc chạng vạng. |
| 4-089 | 4 | `4.02#6 – 4.02#7` | 2 | 13.7 | `t48_a4_04_crowd_split_courthouse_steps` | ✅ | Đám đông bóng người chia hai phe trên bậc toà án. |
| 4-090 | 4 | `4.02#8 – 4.02#9` | 2 | 16.2 | `t48_a4_05_newsroom_desk_blank_papers_night` | ✅ | Bàn toà soạn đêm với chồng giấy trắng. |
| 4-091 | 4 | `4.02#10 – 4.02#11` | 2 | 16.2 | `t48_a4_06_government_corridors_scales_dark` | ✅ | Hành lang cơ quan tư pháp với chiếc cân công lý trong bóng tối. |
| 4-092 | 4 | `4.04#1 – 4.04#2` | 2 | 17.8 | `t48_a4_07_prosecution_lectern_empty_lamp` | ✅ | Bục công tố trống dưới ngọn đèn. |
| 4-093 | 4 | `4.04#3 – 4.04#4` | 2 | 19.2 | `t48_a4_08_microscope_forensic_samples_lab` | ✅ | Kính hiển vi và mẫu vật pháp y trong phòng thí nghiệm. |
| 4-094 | 4 | `4.04#5 – 4.04#6` | 2 | 15.9 | `t48_a4_09_evidence_table_courtroom_prosecutor_silhouette` | ✅ | Bóng công tố viên bên bàn chứng cứ trong phòng xử án. |
| 4-095 | 4 | `4.04#7 – 4.04#8` | 2 | 14.2 | `t48_a4_10_jurors_silhouettes_courtroom_wide` | ✅ | Bồi thẩm đoàn bóng đen trong phòng xử án rộng. |
| 4-096 | 4 | `4.04#9 – 4.04#10` | 2 | 14.2 | `t48_a4_11_prison_cell_corridor_heavy_gate` | ✅ | Hành lang phòng giam với cổng sắt nặng. |
| 4-097 | 4 | `4.05#1` | 1 | 7.4 | `t48_a4_12_prison_fence_dusk_waiting_silhouette` | ✅ | Bóng người đứng chờ ngoài hàng rào nhà tù lúc chạng vạng. |
| 4-098 | 4 | `4.05#2 – 4.05#3` | 2 | 16.7 | `t48_a4_13_empty_rugby_stadium_goalposts_dusk` | ✅ | Sân bóng bầu dục trống lúc chiều muộn, cột gôn lặng im. |
| 4-099 | 4 | `4.05#4 – 4.05#5` | 2 | 19.2 | `t48_a4_14_man_poring_over_blank_case_files_lamp` | ✅ | Bóng người miệt mài bên chồng hồ sơ trống dưới ánh đèn đêm. |
| 4-100 | 4 | `4.05#6` | 1 | 8.5 | `t48_a4_15_rural_road_car_new_zealand_dawn` | ✅ | Chiếc xe chạy trên đường quê New Zealand lúc bình minh. |
| 4-101 | 4 | `4.05#7 – 4.05#8` | 2 | 14.8 | `t48_a4_16_plain_bound_books_dim_bookshop` | ✅ | Những cuốn sách bìa trơn trong hiệu sách mờ. |
| 4-102 | 4 | `4.05#9 – 4.05#10` | 2 | 15.6 | `t48_a4_17_former_athlete_silhouette_prison_gate_judges_chamber` | ✅ | Bóng người cựu danh thủ trước cổng tù, phòng thẩm phán trống. |
| 4-103 | 4 | `4.06#1 – 4.06#2` | 2 | 17.0 | `t48_a4_18_courtroom_split_light_two_sides` | ✅ | Phòng xử án chia đôi hai luồng sáng đối nghịch. |
| 4-104 | 4 | `4.06#3 – 4.06#4` | 2 | 19.0 | `t48_a4_19_study_desk_chair_turned_away` | ✅ | Bàn học trống và chiếc ghế xoay đi, ngọn đèn mờ. |
| 4-105 | 4 | `4.06#5 – 4.06#6` | 2 | 16.5 | `t48_a4_20_maze_of_corridors_cognitive` | ✅ | Mê cung hành lang, ma trận nhận thức không lối ra. |
| 4-106 | 4 | `4.06#7 – 4.06#8` | 2 | 15.3 | `t48_a4_21_scales_of_justice_court_bench_balanced` | ✅ | Cán cân công lý đặt thăng bằng trên bàn xử. |
| 4-107 | 4 | `4.06#9 – 4.06#10` | 2 | 16.2 | `t48_a4_22_law_books_blank_spines_chamber` | ✅ | Giá sách luật gáy trơn trong phòng thẩm phán. |
| 4-108 | 4 | `4.07#1 – 4.07#2` | 2 | 22.3 | `t48_a4_23_london_government_building_overcast_2007` | ✅ | Toà nhà chính phủ London dưới trời u ám. |
| 4-109 | 4 | `4.07#3` | 1 | 8.8 | `t48_a4_24_prison_release_gate_morning_silhouette` | ✅ | Bóng người bước ra từ cổng nhà tù buổi sáng. |
| 4-110 | 4 | `4.07#4 – 4.07#5` | 2 | 22.6 | `t48_a4_25_christchurch_high_court_exterior_2009` | ✅ | Toà án Christchurch năm hai nghìn không trăm lẻ chín. |
| 4-111 | 4 | `4.07#6 – 4.07#7` | 2 | 15.1 | `t48_a4_26_courtroom_applause_crowd_silhouettes` | ✅ | Đám đông bóng đen vỗ tay trong phòng xử án. |
| 4-112 | 4 | `4.07#8 – 4.07#9` | 2 | 15.9 | `t48_a4_27_law_book_dim_street_crowd_split` | ✅ | Cuốn sách luật và đám đông bị chia rẽ trên phố tối. |
| 4-113 | 4 | `4.07#10 – 4.07#11` | 2 | 14.0 | `t48_a4_28_empty_house_plot_dawn_fog` | ✅ | Mảnh đất trống buổi bình minh sương mù, câu hỏi chưa lời đáp. |
| 5-114 | 5 | `5.02#1` | 1 | 8.0 | `t48_a5_01_silhouette_courthouse_steps_daylight` | ✅ | Bóng người bước xuống bậc toà án ra ánh ban ngày. |
| 5-115 | 5 | `5.02#2 – 5.02#3` | 2 | 19.5 | `t48_a5_02_international_judges_bench_scales` | ✅ | Ghế thẩm phán quốc tế và cán cân trên bàn. |
| 5-116 | 5 | `5.02#4 – 5.02#5` | 2 | 18.1 | `t48_a5_03_empty_dining_table_five_chairs` | ✅ | Bàn ăn trống với năm chiếc ghế, một gia đình biến mất. |
| 5-117 | 5 | `5.02#6` | 1 | 9.1 | `t48_a5_04_bare_foundation_demolished_house_lot` | ✅ | Nền nhà bị san phẳng, cỏ mọc. |
| 5-118 | 5 | `5.02#7 – 5.02#8` | 2 | 14.8 | `t48_a5_05_survivors_apart_bench_seaside` | ✅ | Bóng người sống sót ngồi xa nhau trên ghế bên biển. |
| 5-119 | 5 | `5.02#9 – 5.02#10` | 2 | 16.7 | `t48_a5_06_courthouse_door_closing_candle` | ✅ | Cánh cửa toà án khép lại, ngọn nến lương tâm. |
| 5-120 | 5 | `5.02#11 – 5.02#12` | 2 | 16.5 | `t48_a5_07_dawn_light_courtroom_window` | ✅ | Ánh bình minh qua cửa sổ phòng xử án. |
| 5-121 | 5 | `5.03#1` | 1 | 11.0 | `t48_a5_08_three_closed_doors_corridor_warning` | ✅ | Ba cánh cửa khép lại trong hành lang, ba bài học. |
| 5-122 | 5 | `5.03#2 – 5.03#3` | 2 | 18.1 | `t48_a5_09_family_silhouettes_sitting_apart_one_room` | ✅ | Bóng người trong gia đình ngồi tách biệt trong cùng một phòng. |
| 5-123 | 5 | `5.03#4` | 1 | 9.1 | `t48_a5_10_warm_open_window_kitchen_light` | ✅ | Cửa sổ ấm áp mở ra, kênh giao tiếp lành mạnh. |
| 5-124 | 5 | `5.03#5 – 5.03#6` | 2 | 19.0 | `t48_a5_11_figure_hunched_alone_window_night` | ✅ | Bóng người co ro một mình bên cửa sổ đêm. |
| 5-125 | 5 | `5.03#7` | 1 | 9.9 | `t48_a5_12_counsellor_office_warm_lamp` | ✅ | Văn phòng chuyên gia tâm lý với ngọn đèn ấm. |
| 5-126 | 5 | `5.03#8 – 5.03#9` | 2 | 18.4 | `t48_a5_13_forensic_lab_microscope_objectivity` | ✅ | Phòng thí nghiệm với kính hiển vi, tính khách quan khoa học. |
| 5-127 | 5 | `5.03#10 – 5.03#11` | 2 | 17.6 | `t48_a5_14_theatre_mask_set_down_guardian_light` | ✅ | Mặt nạ sân khấu đặt xuống bên ngọn đèn, trực giác an toàn. |
| 5-128 | 5 | `5.03#12 – 5.03#13` | 2 | 16.2 | `t48_a5_15_warm_house_vs_cracked_fence` | ✅ | Ngôi nhà sáng ấm cạnh hàng rào nứt, mái ấm mong manh. |
| 5-129 | 5 | `5.03#14 – 5.03#15` | 2 | 14.2 | `t48_a5_16_family_silhouettes_together_lamp_living_room` | ✅ | Bóng cả gia đình bên nhau dưới ánh đèn phòng khách. |
| 5-130 | 5 | `5.03#16` | 1 | 5.5 | `t48_a5_17_open_front_door_dawn_hope` | ✅ | Cửa nhà mở ra ánh bình minh nhẹ. |
| 5-131 | 5 | `5.04#1` | 1 | 10.4 | `t48_a5_18_archive_shelf_closing_file` | ✅ | Giá lưu trữ, hồ sơ được khép lại. |
| 5-132 | 5 | `5.04#2 – 5.04#3` | 2 | 21.7 | `t48_a5_19_dunedin_sunrise_harbour_thirty_years` | ✅ | Bình minh trên cảng Dunedin, ba mươi năm sau. |
| 5-133 | 5 | `5.04#4` | 1 | 8.5 | `t48_a5_20_warm_house_window_dusk_cherish` | ✅ | Cửa sổ ngôi nhà ấm áp lúc hoàng hôn. |
| 5-134 | 5 | `5.04#5` | 1 | 7.4 | `t48_a5_21_studio_microphone_warm_lamp_closing` | ✅ | Phòng thu với micro và ánh đèn ấm, lời cảm ơn. |
| 5-135 | 5 | `5.04#6` | 1 | 4.6 | `t48_a5_22_amber_tiger_eyes_closed_file_end_card` | ✅ | Đôi mắt hổ phách trong bóng tối trên tập hồ sơ khép lại, thẻ kết. |
