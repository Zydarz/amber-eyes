# BẢNG MAPPING SHOT ↔ ẢNH NỀN · TẬP 50

- Nguồn: `.work/bg_jobs_tap50.json` + kịch bản VN hiện tại · **190 shot · 190 ảnh khác nhau · ảnh bị dùng lặp ở >1 shot: 0** · phủ 240/240 câu
- Ảnh đã có file `assets/bg/`: **190/190** · Tổng thời lượng ƯỚC LƯỢNG: 33.7 phút (chỉ để tham khảo; thời lượng thật lấy từ `timeline_s` sau khi có audio, H14)
- **LUẬT DỰNG (AGENTS.md H28):** AI dựng video PHẢI đọc file này (hoặc `.work/shot_map_tap50.json`) và dùng **đúng ảnh ở cột Tên ảnh cho đúng câu ở cột Câu** — CẤM tự chọn ảnh theo chủ đề, CẤM lặp ảnh, CẤM đổi thứ tự. Trước khi dựng chạy `py -3 .work/map_shot_anh.py --check 50` phải ĐẠT.
- Cách dùng: dựng theo đúng thứ tự dòng; shot bắt đầu ở câu đầu của cột Câu và kéo tới hết câu cuối; ảnh = cột Tên ảnh.
- Lỗi mapping (cần xử lý): 0
- Shot dài ước > 15 s (H10, chỉ ước lượng — kiểm lại khi có timeline): 37 · > 30 s (H22): 0

| Shot | Hồi | Câu (đầu – cuối) | Số câu | Ước (s) | Tên ảnh (`assets/bg/<tên>.png`) | Có file | Mô tả cảnh |
|---|---|---|---|---|---|---|---|
| 1-001 | 1 | `1.02#1 – 1.02#2` | 2 | 18.1 | `t50_a1_01_fens_flatlands_dawn_mist` | ✅ | Cánh đồng phẳng và mương thủy lợi vùng Fens, Cambridgeshire, đầu xuân 2013. |
| 1-002 | 1 | `1.02#3` | 1 | 8.5 | `t50_a1_02_old_market_town_lane` | ✅ | Con phố thị trấn cổ kính yên ắng. |
| 1-003 | 1 | `1.02#4 – 1.02#5` | 2 | 15.6 | `t50_a1_03_generations_family_cottage` | ✅ | Ngôi nhà nhiều thế hệ, niềm tin vào sự bình yên. |
| 1-004 | 1 | `1.02#6` | 1 | 6.8 | `t50_a1_04_halo_blind_spot_concept` | ✅ | Biểu tượng điểm mù xã hội: bóng người trong vòng hào quang che khuất bóng tối. |
| 1-005 | 1 | `1.02#7` | 1 | 9.6 | `t50_a1_05_peterborough_calm_street_evening` | ✅ | Phố yên bình ở Peterborough, tin rằng hiểm họa ở nơi xa. |
| 1-006 | 1 | `1.02#8` | 1 | 11.6 | `t50_a1_06_marsh_velvet_fog_curtain` | ✅ | Đầm lầy phủ sương như tấm màn nhung làm tê liệt cảnh giác. |
| 1-007 | 1 | `1.02#9 – 1.02#10` | 2 | 16.5 | `t50_a1_07_neighbour_fence_lit_windows` | ✅ | Hàng rào hàng xóm và những khung cửa sáng đèn. |
| 1-008 | 1 | `1.02#11 – 1.02#12` | 2 | 18.7 | `t50_a1_08_canal_towpath_predator_ground` | ✅ | Con đường mòn dọc mương như nơi săn mồi. |
| 1-009 | 1 | `1.04#1 – 1.04#2` | 2 | 16.2 | `t50_a1_09_cambridgeshire_missing_empty_road` | ✅ | Con đường vắng khi hàng loạt người mất tích, cuối tháng Ba 2013. |
| 1-010 | 1 | `1.04#3 – 1.04#4` | 2 | 14.8 | `t50_a1_10_families_waiting_empty_chair` | ✅ | Gia đình chờ đợi với chiếc ghế trống. |
| 1-011 | 1 | `1.04#5 – 1.04#6` | 2 | 17.0 | `t50_a1_11_converging_paths_to_doorway` | ✅ | Những lối mòn đều dẫn về một ô cửa sáng. |
| 1-012 | 1 | `1.06#1 – 1.06#2` | 2 | 16.7 | `t50_a1_12_newborough_dog_walker_dawn` | ✅ | Người dắt chó đứng bên mương ở Newborough, ngày 30/3/2013. |
| 1-013 | 1 | `1.06#3 – 1.06#4` | 2 | 15.9 | `t50_a1_13_black_sequin_gown_on_chair` | ✅ | Chiếc váy dạ hội đen kim sa vắt trên ghế bên mương. |
| 1-014 | 1 | `1.06#5 – 1.06#6` | 2 | 17.0 | `t50_a1_14_village_street_dark_windows` | ✅ | Khu dân cư chấn động, cửa sổ tối đèn. |
| 1-015 | 1 | `1.07#1 – 1.07#2` | 2 | 14.5 | `t50_a1_15_shock_street_corner_empty` | ✅ | Góc phố nơi hàng xóm từng trò chuyện. |
| 1-016 | 1 | `1.07#3 – 1.07#4` | 2 | 12.6 | `t50_a1_16_one_week_waiting_phone` | ✅ | Một tuần chờ tin trong bế tắc. |
| 1-017 | 1 | `1.07#5` | 1 | 9.1 | `t50_a1_17_lantern_in_dark_fen_lane` | ✅ | Bóng ma lẩn khuất trong ngõ nhỏ. |
| 1-018 | 1 | `1.09#1` | 1 | 9.3 | `t50_a1_18_thorney_dyke_forensic_tent` | ✅ | Lều khám nghiệm ở Thorney Dyke. |
| 1-019 | 1 | `1.09#2` | 1 | 7.7 | `t50_a1_19_old_navy_veteran_workman_things` | ✅ | Đồ vật của hai người đàn ông mất tích. |
| 1-020 | 1 | `1.09#3 – 1.09#5` | 3 | 23.3 | `t50_a1_20_police_incident_room_map` | ✅ | Phòng điều hành cảnh sát với bản đồ trống. |
| 1-021 | 1 | `1.10#1` | 1 | 7.7 | `t50_a1_21_woman_silhouette_far_fenland` | ✅ | Bóng người phụ nữ xa xa trên vùng đầm lầy. |
| 1-022 | 1 | `1.10#2 – 1.10#3` | 2 | 16.2 | `t50_a1_22_forensic_floodlights_ditch_night` | ✅ | Đèn pha đội pháp y chiếu xuống mương. |
| 1-023 | 1 | `1.10#4 – 1.10#5` | 2 | 17.8 | `t50_a1_23_fenland_ditch_night_empty` | ✅ | Mương hoang vắng trong đêm. |
| 1-024 | 1 | `1.10#6 – 1.10#7` | 2 | 17.0 | `t50_a1_24_gown_ritual_symbol_mirror` | ✅ | Nghi thức biểu tượng: váy dạ hội và gương nứt. |
| 1-025 | 1 | `1.11#1 – 1.11#2` | 2 | 14.5 | `t50_a1_25_accomplices_beside_car_night` | ✅ | Những bóng người to lớn quanh chiếc xe. |
| 1-026 | 1 | `1.11#3 – 1.11#5` | 3 | 21.1 | `t50_a1_26_getaway_car_west_road_dusk` | ✅ | Chiếc ô tô chạy về phía Tây trên đường quê. |
| 2-027 | 2 | `2.02#1` | 1 | 7.7 | `t50_a2_01_moral_void_empty_room` | ✅ | Căn phòng trống: con người không ranh giới đạo đức. |
| 2-028 | 2 | `2.02#2` | 1 | 8.2 | `t50_a2_02_thrill_not_greed_table` | ✅ | Không vì tiền, ghen hay cùng đường. |
| 2-029 | 2 | `2.02#3` | 1 | 8.5 | `t50_a2_03_boredom_restless_window` | ✅ | Cơn buồn chán ngột ngạt và khát cảm giác mạnh. |
| 2-030 | 2 | `2.02#4` | 1 | 7.4 | `t50_a2_04_disposable_toys_row` | ✅ | Sinh mạng như món đồ chơi dùng một lần. |
| 2-031 | 2 | `2.02#5` | 1 | 9.3 | `t50_a2_05_euphoria_no_remorse_neon` | ✅ | Trạng thái hưng cảm không cắn rứt. |
| 2-032 | 2 | `2.02#6` | 1 | 7.1 | `t50_a2_06_predator_gaze_dark_corridor` | ✅ | Ánh nhìn kẻ săn mồi đối diện nạn nhân (gián tiếp). |
| 2-033 | 2 | `2.04#1` | 1 | 7.1 | `t50_a2_07_hertfordshire_middle_class_home` | ✅ | Gia đình trung lưu ở Hertfordshire. |
| 2-034 | 2 | `2.04#2` | 1 | 6.8 | `t50_a2_08_sensitive_girl_pets_garden` | ✅ | Cô bé nhạy cảm yêu thương loài vật. |
| 2-035 | 2 | `2.04#3` | 1 | 8.2 | `t50_a2_09_fifteen_turning_point_fork` | ✅ | Tuổi mười lăm: biến cố đảo lộn quỹ đạo. |
| 2-036 | 2 | `2.04#4` | 1 | 9.1 | `t50_a2_10_runaway_older_man_car_night` | ✅ | Bỏ nhà đi theo người đàn ông lớn tuổi. |
| 2-037 | 2 | `2.04#5` | 1 | 8.5 | `t50_a2_11_drugs_drift_squat_room` | ✅ | Trượt dài vào ma túy và lối sống buông thả. |
| 2-038 | 2 | `2.04#6` | 1 | 7.7 | `t50_a2_12_self_harm_unseen_bathroom` | ✅ | Tự hủy hoại bản thân (ẩn dụ). |
| 2-039 | 2 | `2.04#7` | 1 | 9.6 | `t50_a2_13_pain_turns_outward_silhouette` | ✅ | Khao khát chuyển hướng sang người khác. |
| 2-040 | 2 | `2.04#8` | 1 | 8.8 | `t50_a2_14_fear_in_eyes_pleasure_abstract` | ✅ | Khoái cảm trước nỗi sợ của người khác (ẩn dụ). |
| 2-041 | 2 | `2.04#9` | 1 | 8.0 | `t50_a2_15_addiction_escalation_staircase` | ✅ | Cơn nghiện kích thích đẩy cao tầng. |
| 2-042 | 2 | `2.04#10` | 1 | 8.2 | `t50_a2_16_killing_fantasy_notebook_blank` | ✅ | Ảo tưởng giết chóc nuôi dưỡng nhiều năm. |
| 2-043 | 2 | `2.05#1 – 2.05#2` | 2 | 15.6 | `t50_a2_17_gender_stereotype_porcelain_doll` | ✅ | Định kiến: phụ nữ là phái yếu dịu dàng. |
| 2-044 | 2 | `2.05#3` | 1 | 9.3 | `t50_a2_18_trap_lure_flirt_dim_doorway` | ✅ | Dùng lả lơi và hứa hẹn để hạ phòng bị. |
| 2-045 | 2 | `2.05#4 – 2.05#5` | 2 | 15.6 | `t50_a2_19_rented_room_door_closed` | ✅ | Căn phòng trọ với cánh cửa khép kín. |
| 2-046 | 2 | `2.06#1 – 2.06#2` | 2 | 18.1 | `t50_a2_20_psychology_assessment_office` | ✅ | Khung đánh giá psychopathy và rối loạn nhân cách. |
| 2-047 | 2 | `2.06#3` | 1 | 9.1 | `t50_a2_21_empathy_void_dark_hall` | ✅ | Vùng não đồng cảm không phản xạ. |
| 2-048 | 2 | `2.06#4` | 1 | 9.3 | `t50_a2_22_people_as_tools_chessboard` | ✅ | Con người như công cụ thỏa mãn quyền lực. |
| 2-049 | 2 | `2.06#5` | 1 | 8.8 | `t50_a2_23_role_reversal_towering_shadow` | ✅ | Đảo ngược vai trò giới trong bạo lực săn mồi. |
| 2-050 | 2 | `2.06#6` | 1 | 8.2 | `t50_a2_24_narcissism_mirror_dominance` | ✅ | Thỏa mãn bản ngã ái kỷ khi khuất phục. |
| 2-051 | 2 | `2.06#7` | 1 | 8.8 | `t50_a2_25_dress_signature_hanger_dark` | ✅ | Chữ ký tâm lý: tước đoạt nam tính và phẩm giá. |
| 2-052 | 2 | `2.06#8` | 1 | 8.5 | `t50_a2_26_victims_helpless_symbolic_shoes` | ✅ | Những người đàn ông tự phụ cuối cùng bất lực. |
| 2-053 | 2 | `2.06#9` | 1 | 7.7 | `t50_a2_27_compartmentalised_dancing_room` | ✅ | Chia ngăn tâm trí: cười đùa trong căn phòng tội ác. |
| 2-054 | 2 | `2.06#10` | 1 | 8.8 | `t50_a2_28_strong_over_weak_worldview_shadow` | ✅ | Thế giới quan méo mó: kẻ mạnh định đoạt kẻ yếu. |
| 2-055 | 2 | `2.06#11` | 1 | 8.5 | `t50_a2_29_calculated_cold_planning_table` | ✅ | Tính toán lạnh lùng, không bộc phát. |
| 2-056 | 2 | `2.06#12` | 1 | 9.1 | `t50_a2_30_omnipotence_delusion_throne` | ✅ | Niềm tin hoang tưởng vào sự toàn năng. |
| 2-057 | 2 | `2.07#1` | 1 | 7.4 | `t50_a2_31_lukasz_polish_worker_suitcase` | ✅ | Chàng công nhân Ba Lan nhập cư (đồ vật thay người). |
| 2-058 | 2 | `2.07#2` | 1 | 8.2 | `t50_a2_32_longing_for_love_phone_glow` | ✅ | Khao khát tình yêu nơi xứ người. |
| 2-059 | 2 | `2.07#3` | 1 | 8.0 | `t50_a2_33_flattering_messages_phone_light` | ✅ | Tin nhắn tán tỉnh ngọt ngào. |
| 2-060 | 2 | `2.07#4` | 1 | 8.5 | `t50_a2_34_friends_cheerful_unaware_pub` | ✅ | Chia sẻ với bạn bè, không hay biết nguy hiểm. |
| 2-061 | 2 | `2.08#1` | 1 | 6.6 | `t50_a2_35_door_opening_hopeful_march` | ✅ | Ngày 19/3/2013: bước vào căn phòng trọ. |
| 2-062 | 2 | `2.08#2` | 1 | 7.4 | `t50_a2_36_door_shut_light_goes_out` | ✅ | Cánh cửa khép lại, ánh đèn tắt. |
| 2-063 | 2 | `2.08#3` | 1 | 6.0 | `t50_a2_37_wheelie_bin_courtyard_night` | ✅ | Thùng rác lớn trong sân nhà trọ. |
| 2-064 | 2 | `2.08#4` | 1 | 7.7 | `t50_a2_38_second_woman_courtyard_gate` | ✅ | Cô gái trẻ bị dẫn đến xem thùng rác. |
| 2-065 | 2 | `2.08#5` | 1 | 8.8 | `t50_a2_39_chapman_housemate_bedroom_door` | ✅ | Người bạn cùng nhà trọ (căn phòng ngủ khép cửa). |
| 2-066 | 2 | `2.08#6` | 1 | 8.5 | `t50_a2_40_kevin_lee_landlord_house_night` | ✅ | Kevin Lee chủ nhà: ngôi nhà đêm cùng ngày. |
| 2-067 | 2 | `2.08#7` | 1 | 8.0 | `t50_a2_41_rapid_chain_detectives_board` | ✅ | Chuỗi tội ác liên hoàn làm điều tra viên bàng hoàng. |
| 2-068 | 2 | `2.09#1 – 2.09#2` | 2 | 15.3 | `t50_a2_42_after_music_smoke_calm` | ✅ | Bật nhạc, hút thuốc sau đó như không có gì. |
| 2-069 | 2 | `2.09#3` | 1 | 8.0 | `t50_a2_43_phone_call_accomplices_arrive` | ✅ | Gọi tòng phạm đến vận chuyển. |
| 2-070 | 2 | `2.09#4` | 1 | 7.7 | `t50_a2_44_conscience_lost_empty_swing` | ✅ | Mất mọi điểm tựa lương tri. |
| 2-071 | 2 | `2.10#1` | 1 | 8.0 | `t50_a2_45_escalation_trajectory_ladder_dark` | ✅ | Quỹ đạo leo thang ảo tưởng. |
| 2-072 | 2 | `2.10#2` | 1 | 9.3 | `t50_a2_46_taboo_broken_chains_gate` | ✅ | Rào cản cấm kỵ bị phá vỡ, say men quyền lực. |
| 2-073 | 2 | `2.10#3` | 1 | 8.2 | `t50_a2_47_above_the_law_scales_toppled` | ✅ | Tin rằng vượt lên mọi quy luật pháp lý. |
| 2-074 | 2 | `2.10#4` | 1 | 7.7 | `t50_a2_48_new_prey_hunting_street_night` | ✅ | Cơn nghiện bạo lực đòi kích thích mới. |
| 2-075 | 2 | `2.10#5 – 2.10#6` | 2 | 14.0 | `t50_a2_49_mask_cracking_flame_inside` | ✅ | Chiếc mặt nạ nứt, ngọn lửa bên trong. |
| 2-076 | 2 | `2.11#1 – 2.11#2` | 2 | 15.6 | `t50_a2_50_peterborough_too_small_night_road` | ✅ | Peterborough chật chội, rời địa bàn trong đêm. |
| 2-077 | 2 | `2.11#3` | 1 | 6.3 | `t50_a2_51_public_hunt_road_unfamiliar` | ✅ | Cuộc săn người công khai trên cung đường lạ. |
| 3-078 | 3 | `3.02#1` | 1 | 8.8 | `t50_a3_01_hereford_arrival_car_april_2013` | ✅ | Chiếc xe đến Hereford đầu tháng Tư 2013. |
| 3-079 | 3 | `3.02#2 – 3.02#3` | 2 | 16.2 | `t50_a3_02_car_declaration_cold_interior` | ✅ | Lời tuyên bố lạnh sống lưng trong xe. |
| 3-080 | 3 | `3.02#4` | 1 | 9.1 | `t50_a3_03_random_hunting_street_scan` | ✅ | Săn lùng ngẫu nhiên bất kỳ ai. |
| 3-081 | 3 | `3.04#1` | 1 | 7.4 | `t50_a3_04_hereford_riverside_path_sunny` | ✅ | Ngày 2/4/2013: con đường ven sông nắng ấm. |
| 3-082 | 3 | `3.04#2` | 1 | 7.1 | `t50_a3_05_robin_bereza_dog_walk_far` | ✅ | Ông Robin Bereza dắt chó đi dạo. |
| 3-083 | 3 | `3.04#3` | 1 | 6.8 | `t50_a3_06_silence_before_calamity_trees` | ✅ | Không gian tĩnh lặng trước tai ương. |
| 3-084 | 3 | `3.04#4` | 1 | 7.7 | `t50_a3_07_sudden_shadow_behind_pedestrian` | ✅ | Bóng người lao tới từ phía sau (gián tiếp). |
| 3-085 | 3 | `3.05#1` | 1 | 7.7 | `t50_a3_08_investigation_irrational_scene_tape` | ✅ | Hồ sơ xác nhận vụ tấn công phi lý tính. |
| 3-086 | 3 | `3.05#2` | 1 | 7.4 | `t50_a3_09_return_to_car_calm` | ✅ | Thản nhiên quay lại xe ô tô. |
| 3-087 | 3 | `3.05#3` | 1 | 8.5 | `t50_a3_10_ordered_to_drive_stretch_wheel` | ✅ | Ra lệnh cho Gary Stretch tiếp tục lái xe. |
| 3-088 | 3 | `3.05#4` | 1 | 9.6 | `t50_a3_11_john_rogers_two_dogs_walk` | ✅ | Ông John Rogers đi dạo cùng hai chú cún. |
| 3-089 | 3 | `3.05#5` | 1 | 8.2 | `t50_a3_12_lead_dropped_on_pavement` | ✅ | Con phố sau vụ tấn công thứ hai (gián tiếp). |
| 3-090 | 3 | `3.05#6` | 1 | 8.2 | `t50_a3_13_stolen_dog_in_car_back_seat` | ✅ | Con chó bị mang đi trên xe như chiến lợi phẩm. |
| 3-091 | 3 | `3.05#7` | 1 | 8.0 | `t50_a3_14_ambulance_blue_light_street` | ✅ | Cấp cứu đưa đến bệnh viện. |
| 3-092 | 3 | `3.06#1 – 3.06#2` | 2 | 13.7 | `t50_a3_15_why_chosen_random_empty_benches` | ✅ | Tại sao họ bị chọn ngẫu nhiên. |
| 3-093 | 3 | `3.06#3 – 3.06#4` | 2 | 14.5 | `t50_a3_16_trauma_public_space_trust_broken` | ✅ | Niềm tin vào không gian công cộng sụp đổ. |
| 3-094 | 3 | `3.07#1 – 3.07#2` | 2 | 16.7 | `t50_a3_17_extreme_sensation_seeking_road` | ✅ | Bạo lực tìm kiếm cảm giác cực hạn. |
| 3-095 | 3 | `3.07#3 – 3.07#4` | 2 | 17.0 | `t50_a3_18_daylight_hunting_crossroads` | ✅ | Săn người ban ngày vì nguy cơ bị bắt. |
| 3-096 | 3 | `3.07#5 – 3.07#6` | 2 | 16.7 | `t50_a3_19_normalcy_bias_calm_park` | ✅ | Hiệu ứng thiên kiến bình thường hóa. |
| 3-097 | 3 | `3.07#7 – 3.07#9` | 3 | 26.9 | `t50_a3_20_survival_instinct_roadside` | ✅ | Ý chí sinh tồn: hướng về đường lớn xin giúp đỡ. |
| 3-098 | 3 | `3.07#10 – 3.07#11` | 2 | 16.5 | `t50_a3_21_emergency_surgery_theatre_lights` | ✅ | Can thiệp y tế khẩn cấp giành lại mạng sống. |
| 3-099 | 3 | `3.08#1` | 1 | 8.2 | `t50_a3_22_getaway_car_paradox_cabin` | ✅ | Nghịch lý tâm lý trong xe tẩu thoát. |
| 3-100 | 3 | `3.08#2` | 1 | 8.8 | `t50_a3_23_giant_obedient_driver_child` | ✅ | Gã khổng lồ ngoan ngoãn sau tay lái. |
| 3-101 | 3 | `3.08#3 – 3.08#4` | 2 | 16.7 | `t50_a3_24_fear_or_complicity_two_roads` | ✅ | Khiếp sợ hay cộng hưởng tự nguyện? |
| 3-102 | 3 | `3.08#5` | 1 | 7.7 | `t50_a3_25_toxic_symbiosis_entangled_vines` | ✅ | Mối quan hệ cộng sinh độc hại. |
| 3-103 | 3 | `3.08#6 – 3.08#7` | 2 | 14.5 | `t50_a3_26_death_chariot_road_fog` | ✅ | Cỗ xe đưa thần chết gieo rắc kinh hoàng. |
| 3-104 | 3 | `3.08#8` | 1 | 8.0 | `t50_a3_27_moral_paralysis_hollow_coat` | ✅ | Tê liệt đạo đức. |
| 3-105 | 3 | `3.09#1` | 1 | 9.1 | `t50_a3_28_coercive_control_puppet_strings` | ✅ | Kiểm soát cưỡng ép và phục tùng tâm lý. |
| 3-106 | 3 | `3.09#2` | 1 | 7.4 | `t50_a3_29_physical_vs_mental_strength_scale` | ✅ | Sức mạnh thể xác không bằng bản lĩnh tinh thần. |
| 3-107 | 3 | `3.09#3 – 3.09#4` | 2 | 17.0 | `t50_a3_30_dominant_vs_dependent_two_shadows` | ✅ | Nhân cách thống trị và nhân cách lệ thuộc. |
| 3-108 | 3 | `3.09#5` | 1 | 8.5 | `t50_a3_31_fear_of_being_next_dark_alley` | ✅ | Nỗi khiếp đảm vô hình bị tiêu diệt tiếp theo. |
| 3-109 | 3 | `3.09#6` | 1 | 8.0 | `t50_a3_32_outlaw_couple_fantasy_road` | ✅ | Ảo tưởng cặp đôi ngoài vòng pháp luật. |
| 3-110 | 3 | `3.09#7` | 1 | 8.2 | `t50_a3_33_bodyguard_pride_silhouette` | ✅ | Cảm giác quan trọng khi làm cận vệ. |
| 3-111 | 3 | `3.09#8` | 1 | 8.5 | `t50_a3_34_blind_complicity_cracked_mirror` | ✅ | Pha trộn nỗi sợ và khoái cảm tham gia. |
| 3-112 | 3 | `3.10#1` | 1 | 8.0 | `t50_a3_35_reckless_noose_tightening` | ✅ | Sự ngông cuồng thành chiếc thòng lọng. |
| 3-113 | 3 | `3.10#2` | 1 | 8.8 | `t50_a3_36_witnesses_remember_car_blur` | ✅ | Người dân ghi nhớ xe và báo cảnh sát. |
| 3-114 | 3 | `3.10#3` | 1 | 6.8 | `t50_a3_37_armed_manhunt_roadblock_night` | ✅ | Mạng lưới truy bắt vũ trang nhiều hạt. |
| 4-115 | 4 | `4.02#1` | 1 | 8.8 | `t50_a4_01_police_surround_car_dusk` | ✅ | Cảnh sát đặc nhiệm bao vây chiếc xe. |
| 4-116 | 4 | `4.02#2` | 1 | 7.7 | `t50_a4_02_arrest_silhouettes_road` | ✅ | Khống chế ngay tại trận. |
| 4-117 | 4 | `4.02#3` | 1 | 8.2 | `t50_a4_03_handcuffs_on_bare_table` | ✅ | Chiếc còng số tám. |
| 4-118 | 4 | `4.02#4` | 1 | 7.1 | `t50_a4_04_defiant_silhouette_patrol_car` | ✅ | Nụ cười thách thức nhìn lực lượng cảnh sát (gián tiếp). |
| 4-119 | 4 | `4.02#5` | 1 | 7.7 | `t50_a4_05_cell_door_closing_illusion_collapse` | ✅ | Cánh cửa nhà giam khép lại, ảo tưởng sụp đổ. |
| 4-120 | 4 | `4.03#1` | 1 | 8.8 | `t50_a4_06_accomplice_arrests_car_park` | ✅ | Bắt các mắt xích đồng phạm. |
| 4-121 | 4 | `4.03#2` | 1 | 8.5 | `t50_a4_07_interrogation_room_exposed_network` | ✅ | Phòng hỏi cung bóc trần mạng lưới. |
| 4-122 | 4 | `4.03#3 – 4.03#4` | 2 | 18.7 | `t50_a4_08_trembling_confession_silhouette` | ✅ | Layton run rẩy khai báo. |
| 4-123 | 4 | `4.03#5` | 1 | 9.3 | `t50_a4_09_denial_hostage_claim_stretch` | ✅ | Stretch quanh co chối tội. |
| 4-124 | 4 | `4.03#6` | 1 | 8.8 | `t50_a4_10_cctv_call_logs_control_room` | ✅ | Camera giám sát và nhật ký cuộc gọi. |
| 4-125 | 4 | `4.03#7` | 1 | 9.1 | `t50_a4_11_false_alibis_burned_car_field` | ✅ | Chứng cứ ngoại phạm giả, xe bị đốt. |
| 4-126 | 4 | `4.03#8` | 1 | 9.1 | `t50_a4_12_accomplices_fear_two_masks` | ✅ | Nỗi khiếp đảm và sợ pháp luật. |
| 4-127 | 4 | `4.03#9` | 1 | 9.6 | `t50_a4_13_hundreds_hours_forensic_microscope` | ✅ | Hàng trăm giờ thẩm vấn và mẫu vi vết. |
| 4-128 | 4 | `4.04#1` | 1 | 8.2 | `t50_a4_14_old_bailey_exterior_january_2014` | ✅ | Tòa Old Bailey, Luân Đôn, tháng Giêng 2014. |
| 4-129 | 4 | `4.04#2` | 1 | 7.7 | `t50_a4_15_nation_holding_breath_gallery` | ✅ | Dư luận nước Anh nín thở. |
| 4-130 | 4 | `4.04#3` | 1 | 8.5 | `t50_a4_16_defendant_contempt_empty_dock` | ✅ | Thái độ trơ tráo trước pháp đình. |
| 4-131 | 4 | `4.04#4` | 1 | 9.3 | `t50_a4_17_press_row_silhouettes_blank_notebooks` | ✅ | Cười cợt, nháy mắt với phóng viên. |
| 4-132 | 4 | `4.04#5` | 1 | 9.3 | `t50_a4_18_guilty_plea_standing_silhouette` | ✅ | Đứng dậy nhận tội. |
| 4-133 | 4 | `4.05#1` | 1 | 8.8 | `t50_a4_19_accomplice_dread_cell_corner` | ✅ | Nỗi khiếp đảm khi đối mặt người đàn bà ác quỷ (lời tòng phạm). |
| 4-134 | 4 | `4.05#2` | 1 | 8.5 | `t50_a4_20_cold_eyes_above_empty_cot` | ✅ | Ánh mắt sắc lạnh như bản án treo lơ lửng. |
| 4-135 | 4 | `4.05#3 – 4.05#4` | 2 | 19.5 | `t50_a4_21_remorse_cell_sleepless_night` | ✅ | Hối hận nghẹt thở, ước thời gian quay ngược. |
| 4-136 | 4 | `4.05#5` | 1 | 9.3 | `t50_a4_22_cell_four_walls_light` | ✅ | Bốn bức tường giam lạnh lẽo và tăm tối. |
| 4-137 | 4 | `4.05#6` | 1 | 9.3 | `t50_a4_23_police_station_entrance_regret` | ✅ | Ước đã vào đồn cảnh sát. |
| 4-138 | 4 | `4.05#7 – 4.05#8` | 2 | 15.9 | `t50_a4_24_justice_deserved_judge_lamp` | ✅ | Sự trừng phạt xứng đáng trước công lý. |
| 4-139 | 4 | `4.07#1` | 1 | 8.0 | `t50_a4_25_psychological_contrast_two_doors` | ✅ | Tương phản tâm lý giữa kẻ chính và tòng phạm. |
| 4-140 | 4 | `4.07#2` | 1 | 8.5 | `t50_a4_26_no_remorse_glass_room` | ✅ | Không một giây cắn rứt lương tâm. |
| 4-141 | 4 | `4.07#3` | 1 | 9.9 | `t50_a4_27_apology_late_barrister_silhouette` | ✅ | Lời xin lỗi muộn màng qua luật sư. |
| 4-142 | 4 | `4.07#4 – 4.07#6` | 3 | 22.5 | `t50_a4_28_remorse_mask_in_hands` | ✅ | Hối hận như phản xạ phòng vệ ngụy trang. |
| 4-143 | 4 | `4.08#1` | 1 | 8.8 | `t50_a4_29_pragmatic_move_chessboard_court` | ✅ | Lời xin lỗi như một nước cờ thực dụng. |
| 4-144 | 4 | `4.08#2` | 1 | 9.6 | `t50_a4_30_whole_life_tariff_law_books` | ✅ | Luật Anh về chung thân tuyệt đối. |
| 4-145 | 4 | `4.08#3` | 1 | 11.0 | `t50_a4_31_fake_regret_empty_theatre` | ✅ | Tiếc nuối giả tạo trước nạn nhân sống sót. |
| 4-146 | 4 | `4.08#4` | 1 | 9.6 | `t50_a4_32_jury_laughter_exposed_jury_box` | ✅ | Cười đùa trước bồi thẩm đoàn bị vạch trần. |
| 4-147 | 4 | `4.09#1` | 1 | 10.4 | `t50_a4_33_true_remorse_kneeling_church` | ✅ | Hối hận chân chính cần thấu cảm. |
| 4-148 | 4 | `4.09#2 – 4.09#3` | 2 | 18.1 | `t50_a4_34_psychopathy_emptiness_dead_tree` | ✅ | Cấu trúc psychopathy triệt tiêu rung cảm. |
| 4-149 | 4 | `4.09#4` | 1 | 9.9 | `t50_a4_35_instrumental_remorse_blank_ledger` | ✅ | Hối hận thực dụng mang tính toán công cụ. |
| 4-150 | 4 | `4.09#5 – 4.09#6` | 2 | 19.5 | `t50_a4_36_self_pity_blame_pointing_shadow` | ✅ | Tự thương hại và đổ lỗi phòng vệ. |
| 4-151 | 4 | `4.09#7 – 4.09#9` | 3 | 27.5 | `t50_a4_37_cognitive_collapse_cracked_window` | ✅ | Cơ chế quy kết ra bên ngoài trốn tránh. |
| 4-152 | 4 | `4.10#1` | 1 | 8.8 | `t50_a4_38_jury_verdict_unanimous_chamber` | ✅ | Bồi thẩm đoàn đồng thuận tuyệt đối. |
| 4-153 | 4 | `4.10#2` | 1 | 8.2 | `t50_a4_39_masks_stripped_light_truth` | ✅ | Mặt nạ tâm lý bị bóc trần dưới ánh sáng. |
| 4-154 | 4 | `4.10#3` | 1 | 6.6 | `t50_a4_40_tears_too_late_families_row` | ✅ | Nước mắt muộn không làm vơi nỗi đau. |
| 4-155 | 4 | `4.10#4 – 4.10#5` | 2 | 14.8 | `t50_a4_41_justice_gavel_ready_bench` | ✅ | Chiếc búa công lý sẵn sàng. |
| 4-156 | 4 | `4.10#6` | 1 | 8.2 | `t50_a4_42_moment_of_sentencing_dark_chapter` | ✅ | Giờ phút tuyên án khép lại chương tăm tối. |
| 5-157 | 5 | `5.02#1` | 1 | 8.2 | `t50_a5_01_sentencing_judge_bench_feb_2014` | ✅ | Ngày 28/2/2014: thẩm phán tuyên án. |
| 5-158 | 5 | `5.02#2` | 1 | 8.2 | `t50_a5_02_whole_life_order_prison_gate` | ✅ | Tù chung thân tuyệt đối, không ân xá. |
| 5-159 | 5 | `5.02#3` | 1 | 8.2 | `t50_a5_03_women_prison_wing_cell_doors` | ✅ | Người phụ nữ thứ ba nhận án trọn đời. |
| 5-160 | 5 | `5.02#4` | 1 | 10.4 | `t50_a5_04_accomplices_sentenced_corridor` | ✅ | Đồng phạm lãnh án từ 14 năm đến chung thân. |
| 5-161 | 5 | `5.02#5` | 1 | 6.0 | `t50_a5_05_nightmare_ends_fen_sunrise` | ✅ | Đặt dấu chấm hết cho cơn ác mộng đầm lầy. |
| 5-162 | 5 | `5.02#6` | 1 | 9.3 | `t50_a5_06_empty_space_families_candles` | ✅ | Khoảng trống không thể lấp đầy của gia đình. |
| 5-163 | 5 | `5.02#7` | 1 | 9.3 | `t50_a5_07_blank_picture_frames_mantel` | ✅ | Người cha, người con, người anh (đồ vật tưởng niệm). |
| 5-164 | 5 | `5.02#8` | 1 | 15.2 | `t50_a5_08_parents_tragedy_empty_kitchen` | ✅ | Bi kịch gia đình cay đắng của cha mẹ. |
| 5-165 | 5 | `5.03#1` | 1 | 8.5 | `t50_a5_09_research_legacy_archive_shelves` | ✅ | Di sản nghiên cứu cho tâm lý học tội phạm. |
| 5-166 | 5 | `5.03#2` | 1 | 9.3 | `t50_a5_10_myth_shattered_mirror_stereotype` | ✅ | Phá vỡ định kiến giới tính. |
| 5-167 | 5 | `5.03#3` | 1 | 8.5 | `t50_a5_11_evil_has_no_gender_two_spotlights` | ✅ | Cái ác không phân biệt giới tính. |
| 5-168 | 5 | `5.03#4` | 1 | 9.9 | `t50_a5_12_teen_trauma_unsupported_bench` | ✅ | Tổn thương tuổi vị thành niên không được nâng đỡ. |
| 5-169 | 5 | `5.03#5` | 1 | 9.9 | `t50_a5_13_gradual_decline_fading_road_years` | ✅ | Tiến trình tha hóa kéo dài nhiều năm. |
| 5-170 | 5 | `5.03#6` | 1 | 12.9 | `t50_a5_14_coercive_control_lesson_broken_chain` | ✅ | Bài học về kiểm soát cưỡng ép. |
| 5-171 | 5 | `5.03#7` | 1 | 9.9 | `t50_a5_15_early_recognition_shield_warning` | ✅ | Nhận diện sớm thao túng như chiếc khiên. |
| 5-172 | 5 | `5.04#1` | 1 | 10.4 | `t50_a5_16_cross_county_cooperation_table` | ✅ | Phản ứng nhanh và liên kết liên hạt. |
| 5-173 | 5 | `5.04#2` | 1 | 10.4 | `t50_a5_17_two_forces_cooperation_dawn_road` | ✅ | Phối hợp cảnh sát Cambridgeshire và West Mercia. |
| 5-174 | 5 | `5.04#3` | 1 | 9.9 | `t50_a5_18_law_will_not_retreat_lady_justice` | ✅ | Tinh thần thượng tôn pháp luật. |
| 5-175 | 5 | `5.04#4` | 1 | 10.2 | `t50_a5_19_micro_traces_evidence_lab` | ✅ | Dấu vết vi mô và dữ liệu định vị là bằng chứng. |
| 5-176 | 5 | `5.04#5` | 1 | 10.7 | `t50_a5_20_safe_english_town_hilltop_golden` | ✅ | Bản án khẳng định sự an toàn của xã hội. |
| 5-177 | 5 | `5.04#6` | 1 | 7.1 | `t50_a5_21_justice_light_sweeps_marshland` | ✅ | Ánh sáng công lý quét sạch bóng ma khỏi đầm lầy. |
| 5-178 | 5 | `5.05#1` | 1 | 10.4 | `t50_a5_22_three_red_flags_lanterns_dusk` | ✅ | Ba nguyên tắc cảnh báo đỏ. |
| 5-179 | 5 | `5.05#2` | 1 | 9.1 | `t50_a5_23_too_fast_romance_warning_door` | ✅ | Cảnh giác lời mời gọi tình cảm vội vàng. |
| 5-180 | 5 | `5.05#3 – 5.05#4` | 2 | 17.8 | `t50_a5_24_isolation_closed_room_exit_instinct` | ✅ | Không tự cô lập trong không gian khép kín. |
| 5-181 | 5 | `5.05#5` | 1 | 9.6 | `t50_a5_25_halo_charm_velvet_curtain_concept` | ✅ | Hiệu ứng hào quang che giấu toan tính (nhắc lại). |
| 5-182 | 5 | `5.05#6` | 1 | 9.9 | `t50_a5_26_trust_instinct_alarm_bell` | ✅ | Trực giác như chiếc chuông báo động sinh học. |
| 5-183 | 5 | `5.05#7` | 1 | 8.8 | `t50_a5_27_leave_at_once_open_exit_door` | ✅ | Hãy rời đi ngay khi cảm thấy rợn gáy. |
| 5-184 | 5 | `5.05#8` | 1 | 8.0 | `t50_a5_28_public_space_vigilance_riverside` | ✅ | Giữ cảnh giác ngay ở nơi công cộng yên bình. |
| 5-185 | 5 | `5.05#9` | 1 | 8.0 | `t50_a5_29_peaceful_scenery_long_tree_shadow` | ✅ | Đừng để cảnh yên ả làm tê liệt phản xạ. |
| 5-186 | 5 | `5.05#10 – 5.05#11` | 2 | 17.6 | `t50_a5_30_amber_eyes_studio_desk_lamp` | ✅ | Mục tiêu thắp sáng hiểu biết, không khơi sợ hãi. |
| 5-187 | 5 | `5.05#12` | 1 | 11.3 | `t50_a5_31_mask_of_evil_lighthouse_beacon` | ✅ | Ngọn hải đăng soi đường cho công lý. |
| 5-188 | 5 | `5.05#13` | 1 | 8.8 | `t50_a5_32_cherish_peace_family_sunset_lane` | ✅ | Trân trọng khoảnh khắc bình yên. |
| 5-189 | 5 | `5.05#14` | 1 | 5.7 | `t50_a5_33_studio_thank_you_microphone_glow` | ✅ | Lời cảm ơn khán giả. |
| 5-190 | 5 | `5.05#15` | 1 | 6.8 | `t50_a5_34_closing_card_amber_eyes_file_closed` | ✅ | Thẻ kết: đôi mắt hổ phách, hồ sơ khép lại. |
