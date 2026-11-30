# BÁO CÁO TẬP 37 — RÀ SOÁT 122 ẢNH & MỞ RỘNG LÊN 165 ẢNH (30/11/2026)

> Dành cho người dùng QC. **Chưa sinh ảnh nào** (theo yêu cầu). Hồ sơ: *Nguyễn Đức Anh — thảm án Bùi Chu, Đồng Nai 2026* (kịch bản `kichban_tap37_19112026.md`, 221 câu).
> Bản `bg_jobs` trước khi vá: `.work/_cu/bg_jobs_tap37_truoc_165_20261130.json` · Ảnh bị loại (chuyển, không xoá): `.work/_cu/bg_old_20261130/t37_rejected/` · Nhật ký vá: `.work/_t37_patch_log.json`.

## 1. Tóm tắt

| Hạng mục | Trước | Sau |
|---|---:|---:|
| Số job = shot = ảnh | 122 | **165** |
| Ảnh đã có file hợp lệ | 122 | **107** |
| Ảnh **cần sinh** | 0 | **58** (43 ảnh mới + 15 ảnh loại sinh lại cùng tên) |
| Câu / ảnh | 1,81 | **1,34** |
| Shot > 15 s (ước) | 71 | 41 |
| Shot > 30 s (H22) | **2** (`a3_13` 33 s; `a4_04` 31 s) | **0** (dài nhất 22 s) |
| Cổng `qc_bg_mapping 37` | ĐẠT | **ĐẠT** (M1 mã sai 0 · M5 câu chưa phủ 0 · M4 165/165) |
| `map_shot_anh --check 37` | ĐẠT | lỗi mapping 0 · ảnh lặp 0 · **chỉ thiếu 58 file** (chưa sinh) |
| `scan_bg_content` (>75 từ / V9 / chữ) | — | 0 / 0 / 0 |

## 2. Kết quả rà soát 122 ảnh hiện có

Cách làm: dựng **8 tờ montage** (16 ảnh/tờ) soi toàn bộ 122 ảnh, rồi **phóng to** 20 ảnh nghi ngờ (chữ, biển số, mặt, vật gợi tự sát, lệch lời). Tiêu chí: H26 (không chữ) · H1 (người chỉ là bóng) · V9/K4 · H3 (khớp lời) · H19 (không trừu tượng).

- **GIỮ: 107 ảnh** (trong đó 7 ảnh giữ có lưu ý nhỏ ở mục 2.2).
- **LOẠI: 15 ảnh** (mục 2.1) — đã chuyển khỏi `assets/bg/`, job giữ nguyên tên, **prompt đã viết lại** để sinh lại.

### 2.1. 15 ảnh LOẠI
| # | Ảnh | Câu | Lý do loại |
|---|---|---|---|
| 1 | `t37_a1_15_village_alley_predawn_windows_lighting` | `1.05#2` | Chữ trên biển hiệu cửa tiệm (bên phải, đọc được như "…BAKERY…") — vi phạm H26 |
| 2 | `t37_a1_19_psychologist_silhouette_frosted_glass_desk` | `1.06#1` | Sách/trang giấy trên bàn có chữ Hán giả — vi phạm H26 (prompt đã ghi "blank" nhưng FLUX vẫn vẽ chữ) |
| 3 | `t37_a2_04_national_holiday_dusk_red_flags_street` | `2.02#6` | Biển/áp phích có chữ (Hán + Latin), băng-rôn góc phải; **mặt người đi xe máy lộ rõ** — vi phạm H26 + H1 |
| 4 | `t37_a2_10_silhouette_pointing_down_dark_road_doorway` | `2.03#3` | Biển hiệu trên cột và bảng bên trái có chữ; nhãn chai trên kệ — vi phạm H26 |
| 5 | `t37_a2_12_two_riders_motorbike_alley_mouth_night` | `2.03#8` | **Biển số xe đọc được ("FLY5 1300")** — vi phạm H26 |
| 6 | `t37_a2_15_friend_alone_on_porch_phone_dark` | `2.03#12` | Gần như đen kịt, không nhận ra bóng người ngồi bậc thềm cầm điện thoại — không khớp lời (H3) |
| 7 | `t37_a2_19_head_profile_silhouette_smoky_frontal_lobe` | `2.04#7` | Chỉ có khói xoắn, **không có hình đầu người** như prompt — cảnh trừu tượng, không khớp lời (H19) |
| 8 | `t37_a3_22_craftsman_workbench_worn_boots_door` | `3.05#2` | **Vòng dây treo trên tường trái giống thòng lọng** — gợi hình tự sát (V9/K4), không dùng được |
| 9 | `t37_a3_25_ambulance_misty_lane_rear_open_lights` | `3.05#6` | Mặt sau xe van có chữ ("KAMER/HAMER") — vi phạm H26 |
| 10 | `t37_a4_17_young_silhouette_rain_window_survivor_guilt` | `4.04#14` | Hình **một đứa trẻ trai** nhỏ — lệch lời (nhân vật là thiếu nữ 17 tuổi, người sống sót) và không nên vẽ trẻ em ở cảnh chấn thương (H1) |
| 11 | `t37_a4_19_courthouse_exterior_morning_crowd_steps` | `4.05#1` | **Đám đông lộ mặt rõ**, dày đặc — vi phạm H1 (người thật chỉ hiện dạng bóng) |
| 12 | `t37_a5_05_crowd_outside_courthouse_dusk_relief` | `5.02#8` | **Đám đông lộ mặt rõ** ở tiền cảnh — vi phạm H1 |
| 13 | `t37_a5_10_local_police_post_gate_warm_light_dusk` | `5.03#7` | **Chữ "POLICE POST" lộ ở mép trên** + bảng nhỏ trên cánh cửa — vi phạm H26 |
| 14 | `t37_a5_14_abandoned_bottle_glass_table_late_night` | `5.04#6` | Nhãn chai có chữ ("WATER/MAKER") và mã vạch trên chai nằm ngang — vi phạm H26 |
| 15 | `t37_a5_15_keys_on_table_silhouettes_guiding_friend` | `5.04#8` | Hình **hai người nam–nữ ôm/nắm tay** cạnh xe máy — lệch lời (bạn bè kéo người say khỏi nguồn hung khí) và dễ gây hiểu nhầm |

### 2.2. Ảnh GIỮ có lưu ý nhỏ (người dùng quyết định khi QC)
| Ảnh | Lưu ý |
|---|---|
| `t37_a1_09_emergency_lights_wet_lane_dawn` | biển hiệu nhỏ mờ bên phải (đỏ), khó đọc ở kích thước video |
| `t37_a1_11_investigator_doorway_overturned_chairs` | đồng hồ treo tường nhỏ, không đọc được số |
| `t37_a2_11_friends_patting_shoulder_at_table` | nhãn chai trên kệ nền rất nhỏ, mờ |
| `t37_a4_02_escort_police_headquarters_dawn_back` | huy hiệu tròn trên tam giác mái toà nhà (biểu tượng, không phải chữ) |
| `t37_a4_20_dock_railing_silhouette_empty_wheelchair` | dáng người từ phía sau nhìn như không đầu (đang cúi đầu) — chấp nhận được, nên cân nhắc |
| `t37_a5_04_wooden_gavel_sound_block_lamp` | chữ rất nhỏ khắc trên dải búa, gần như không đọc được |
| `t37_a2_25_motorbike_parked_far_silhouette_enters_alley` | biển số là hình chữ nhật trắng trơn, không chữ — đạt |

**Nhận xét chung về 107 ảnh giữ:** phong cách noir đồng nhất, bóng người không lộ mặt, cảnh đúng bối cảnh (làng xứ đạo, quán nhậu Hố Nai, phòng thẩm vấn, phòng xử án); các đoạn bạo lực đều đã dời sang ẩn dụ (đồ vật, ánh sáng, bóng). Không có ảnh vẽ nạn nhân.

## 3. 43 ảnh MỚI (tách shot để khớp lời hơn)
Cách thêm: tách các shot 2–3 câu có nội dung khác nhau thành 2 shot; **ảnh cũ giữ cho nửa câu hợp nhất**, nửa còn lại có prompt mới. Tên mới thêm hậu tố `a` (chèn trước) hoặc `b/c` (chèn sau) vào số thứ tự cũ để không đụng tên ảnh đang có. Đồng thời tách luôn 2 shot > 30 s.

| # | Ảnh mới | Câu | ≈ s | Cảnh |
|---|---|---|---:|---|
| 1 | `t37_a1_01b_closed_blank_dossier_on_dark_desk` | `1.02#2` | 9 | Hồ sơ vụ án khép kín trên bàn tối dưới ngọn đèn đơn. |
| 2 | `t37_a1_02b_dark_roots_creeping_under_sunlit_lawn` | `1.02#4` | 9 | Mặt cắt đất: rễ đen âm thầm bén dưới bãi cỏ nắng yên bình. |
| 3 | `t37_a1_07a_dark_yard_corner_beyond_reach_of_light` | `1.02#11` | 8 | Góc sân tối nằm ngoài tầm ánh sáng — điểm mù an ninh thôn dã. |
| 4 | `t37_a1_09a_flashlight_beam_tracing_wet_ground_dawn` | `1.04#1` | 7 | Chùm đèn pin lần theo dấu vết trên nền đất ướt lúc rạng sáng. |
| 5 | `t37_a1_12b_silhouette_watching_lit_house_through_fence_slats` | `1.04#8` | 7 | Bóng người rình quan sát ngôi nhà sáng đèn qua khe hàng rào. |
| 6 | `t37_a1_15a_sleeping_village_lane_still_midnight` | `1.05#1` | 7 | Con ngõ làng say ngủ trong im lặng trước tai họa. |
| 7 | `t37_a1_17b_gate_with_flowerpot_and_childs_bicycle_peaceful` | `1.05#6` | 9 | Cổng nhà hiền lành với chậu hoa và chiếc xe đạp trẻ con. |
| 8 | `t37_a1_19b_glass_of_water_filled_to_the_brim_under_lamp` | `1.06#2` | 8 | Ly nước đầy tới miệng — xung động tích lũy qua tháng năm. |
| 9 | `t37_a1_20a_tall_chair_throne_casting_huge_shadow` | `1.06#3` | 8 | Chiếc ghế cao như ngai in bóng khổng lồ lên tường — ảo tưởng quyền lực. |
| 10 | `t37_a1_23b_small_cracked_crown_on_dark_table` | `1.06#9` | 4 | Chiếc vương miện nhỏ nứt vỡ trên bàn tối — tổn thương ái kỷ. |
| 11 | `t37_a1_24b_empty_central_chair_in_spotlight_dethroned` | `1.06#11` | 7 | Chiếc ghế trung tâm bỏ trống dưới đèn rọi — bị phế truất. |
| 12 | `t37_a2_07b_storm_swirling_inside_glass_bottle_amber` | `2.02#11` | 5 | Cơn bão xoáy trong chai thủy tinh — oán hận biến thành ảo tưởng bạo lực. |
| 13 | `t37_a2_08b_dark_road_out_of_town_single_red_taillight` | `2.02#13` | 7 | Con đường rời thị trấn tối, một đèn hậu đỏ xa dần — lời đe dọa tìm tới tận nhà. |
| 14 | `t37_a2_09a_sleepless_silhouette_staring_at_ceiling_night` | `2.03#1` | 9 | Bóng người trằn trọc nhìn trần nhà — ký ức cắn rứt từng đêm. |
| 15 | `t37_a2_10b_far_dark_village_one_lit_house_from_porch` | `2.03#4` | 8 | Xóm tối ở xa, một ngôi nhà sáng đèn nhìn từ hiên quán. |
| 16 | `t37_a2_12a_insistent_silhouette_gesturing_to_friend_beside_parked_bike` | `2.03#7` | 7 | Bóng người nằng nặc đòi bạn chở đi bên chiếc xe máy đỗ. |
| 17 | `t37_a2_15b_bent_figure_carrying_huge_stone_through_fog` | `2.03#13` | 7 | Bóng người còng lưng vác tảng đá khổng lồ qua sương — bản án lương tâm. |
| 18 | `t37_a2_19b_two_shadows_merged_on_wall_large_swallowing_small` | `2.04#8` | 8 | Hai cái bóng hòa vào nhau, bóng lớn nuốt bóng nhỏ — người yêu là phần mở rộng của bản ngã. |
| 19 | `t37_a2_20b_friends_walking_away_into_fog_leaving_empty_chair` | `2.04#10` | 11 | Những người bạn quay lưng đi vào sương, bỏ lại chiếc ghế trống. |
| 20 | `t37_a2_20c_taut_rope_fraying_strands_under_tension` | `2.04#11` | 9 | Sợi dây căng đứt dần từng tao — quả bom tâm lý đếm ngược. |
| 21 | `t37_a2_21b_figure_sitting_up_in_bed_wide_awake_night_window` | `2.05#2` | 8 | Bóng người bật dậy ngồi trên giường, tỉnh táo giữa đêm. |
| 22 | `t37_a2_24b_motorbike_wheel_spinning_blur_closeup_night` | `2.05#8` | 7 | Bánh xe máy quay mờ cận cảnh — từng vòng bánh củng cố quyết tâm. |
| 23 | `t37_a3_01a_thick_fog_over_sleeping_village_rooftops_4am` | `3.02#1` | 9 | Màn sương đặc phủ mái nhà xóm đạo say ngủ lúc rạng sáng. |
| 24 | `t37_a3_05a_firm_closed_door_seen_from_outside_untouched` | `3.02#7` | 10 | Cánh cửa chắc chắn đóng kín nhìn từ ngoài — mục tiêu bất khả xâm phạm. |
| 25 | `t37_a3_11b_silhouette_frozen_at_crossroads_between_two_roads_one_lamp` | `3.03#6 → 3.03#7` | 14 | Bóng người đứng sững ở ngã tư hai con đường dưới một ngọn đèn — không thể quay về tay trắng. |
| 26 | `t37_a3_13a_row_of_plain_pawns_on_dark_board_looming_hand_shadow` | `3.03#10 → 3.03#11` | 18 | Hàng quân cờ trơn trên bàn tối, bóng bàn tay trùm lên — người khác chỉ là vật thể thay thế. |
| 27 | `t37_a3_14b_corrugated_tin_roof_between_two_houses_crouching_silhouette_moon` | `3.04#2` | 7 | Mái tôn giữa hai ngôi nhà, bóng người khom mình dưới trăng. |
| 28 | `t37_a4_04a_magnifier_over_blank_folder_interrogation_lamp` | `4.02#5` | 10 | Kính lúp trên tập hồ sơ trắng trong phòng thẩm vấn — cuộc giải phẫu tâm lý. |
| 29 | `t37_a4_04b_crowd_silhouettes_in_rain_looking_up_at_lit_window` | `4.02#6` | 10 | Đám đông bóng đen dưới mưa ngước nhìn ô cửa sáng — dư luận day dứt. |
| 30 | `t37_a4_09a_slumped_silhouette_head_on_table_shoulders_shaking_lamp` | `4.03#9 → 4.03#10` | 15 | Bóng người gục đầu xuống bàn, đôi vai run lên dưới ngọn đèn. |
| 31 | `t37_a4_11a_empty_courtroom_dock_hard_spotlight_on_floor` | `4.04#2` | 17 | Chỗ bị cáo trống trong phòng xử dưới ánh đèn rọi gắt. |
| 32 | `t37_a4_15a_hand_gripping_rope_over_dark_water_white_knuckles` | `4.04#10` | 10 | Bàn tay bám sợi dây trên mặt nước đen — bản năng sinh tồn ích kỷ. |
| 33 | `t37_a4_17b_long_hallway_of_identical_doors_fading_in_mist` | `4.04#15` | 8 | Hành lang dài với những cánh cửa giống hệt chìm trong sương — ác mộng dai dẳng, rối loạn căng thẳng sau sang chấn. |
| 34 | `t37_a4_19b_packed_courtroom_benches_seen_from_behind_dark_silhouettes` | `4.05#2` | 8 | Khán phòng chật kín, các bóng đen nhìn từ phía sau, không thấy mặt. |
| 35 | `t37_a4_20b_empty_wheelchair_by_window_folded_blanket_morning_light` | `4.05#4` | 11 | Chiếc xe lăn trống bên cửa sổ, tấm chăn gấp, ánh sáng ban mai — nỗi mất mát của người cha. |
| 36 | `t37_a5_02a_three_empty_chairs_in_a_row_silent_room_window_light` | `5.02#3` | 11 | Ba chiếc ghế trống xếp hàng trong căn phòng lặng — ba sinh mạng vô tội. |
| 37 | `t37_a5_05b_tip_of_iceberg_above_dark_water` | `5.02#9` | 8 | Đỉnh tảng băng nhô trên mặt nước tối — công lý chỉ là giải pháp ở phần ngọn. |
| 38 | `t37_a5_09b_two_empty_chairs_facing_across_school_desk_dusk` | `5.03#6` | 5 | Hai chiếc ghế trống đối diện nhau qua bàn học lúc chạng vạng — đừng coi là chuyện trẻ con. |
| 39 | `t37_a5_10b_hand_stopping_rolling_stone_on_slope_last_moment` | `5.03#8` | 6 | Bàn tay chặn viên đá đang lăn trên dốc vào phút cuối — can thiệp sớm trước khi quá muộn. |
| 40 | `t37_a5_11b_bird_flying_free_from_open_cage_under_lit_porch` | `5.04#2` | 6 | Con chim bay tự do khỏi chiếc lồng mở dưới hiên sáng — tình yêu lành mạnh tôn trọng tự do. |
| 41 | `t37_a5_14b_dark_swirling_liquid_spilling_shadow_in_clear_glass` | `5.04#7` | 7 | Chất lỏng xoáy tối trong ly trong suốt tỏa bóng — xung động đen bộc lộ trong cơn say. |
| 42 | `t37_a5_15b_lit_phone_held_in_dark_room_calling_family_blank_screen` | `5.04#9` | 8 | Bóng người cầm điện thoại sáng trong phòng tối, gọi báo cho gia đình — phòng ngừa. |
| 43 | `t37_a5_16a_farmer_silhouette_closing_gate_latch_at_dusk` | `5.04#10` | 10 | Bóng người nông dân cài then cổng lúc chạng vạng — loại bỏ tâm lý chủ quan. |

## 4. CHI TIẾT 58 ảnh cần sinh — lời đọc · cảnh · prompt
Mỗi mục: **lời đọc nguyên văn** để bạn đối chiếu khớp lời (H3), rồi prompt gửi FLUX.

## 4.1. Ảnh LOẠI — prompt viết lại (sinh lại cùng tên)

### LOẠI 01 · `t37_a1_15_village_alley_predawn_windows_lighting`
- **Câu:** `1.05#2` (≈8 s)
- **Lời đọc:** Khoảng bốn giờ sáng hôm đó, tiếng la hét thất thanh từ phía căn nhà của anh Nguyễn Viết Quang khiến cả con hẻm bừng tỉnh.
- **Cảnh:** Cả con hẻm bừng tỉnh, ô cửa sáng đèn dần.
- **Prompt:** Village alley before sunrise with windows lighting up one by one along both sides of a narrow lane, tiny neighbor silhouettes in doorways waking, dim blue dawn, plain unmarked walls, no shop fronts, no signs, no writing.
- **Prompt cũ (ảnh bị loại):** Village alley before sunrise, windows lighting up one by one, neighbors as silhouettes in doorways waking, Binh Minh commune.

### LOẠI 02 · `t37_a1_19_psychologist_silhouette_frosted_glass_desk`
- **Câu:** `1.06#1` (≈7 s)
- **Lời đọc:** Dưới góc độ tâm lý học hành vi, không có tội ác nào xảy ra một cách hoàn toàn ngẫu nhiên hay đột ngột.
- **Cảnh:** Bóng chuyên gia sau cửa kính mờ, ngọn đèn bàn và sổ trắng.
- **Prompt:** Psychologist silhouette seated at a bare desk beside a window in a dim consulting room, a single lamp, an empty chair opposite, plain walls, nothing on the desk, no books, no documents, no writing.
- **Prompt cũ (ảnh bị loại):** A psychologist's silhouette standing behind a frosted glass desk in a dim consulting room, a closed hardcover book and an open notebook whose pages are completely blank, a desk lamp glow, an empty chair on the other side, bare walls, no documents, no writing, no text.

### LOẠI 03 · `t37_a2_04_national_holiday_dusk_red_flags_street`
- **Câu:** `2.02#6` (≈10 s)
- **Lời đọc:** Chiều tối ngày mùng hai tháng chín năm hai nghìn không trăm hai mươi sáu, một ngày nghỉ lễ trong không khí náo nức của đất nước, cơn bão ngầm bắt đầu thành hình.
- **Cảnh:** Chiều tối ngày nghỉ lễ náo nức, cờ đỏ treo dọc phố.
- **Prompt:** Vietnamese town street at dusk on a national holiday, plain red cloth flags with a single star hanging from the houses, a few distant motorbikes as tiny dark silhouettes seen from behind, warm fading light, no shops, no banners, no lanterns, no signs, no faces, no writing.
- **Prompt cũ (ảnh bị loại):** Vietnamese town street at dusk on a national holiday, plain red flags hanging from houses, families on motorbikes in the distance, festive but fading light.

### LOẠI 04 · `t37_a2_10_silhouette_pointing_down_dark_road_doorway`
- **Câu:** `2.03#3` (≈7 s)
- **Lời đọc:** Nó nói nếu nó không có được tình yêu này, thì không một ai trên đời này có quyền chạm vào cô ấy.
- **Cảnh:** Bóng người chỉ tay ra con đường tối qua ngưỡng cửa quán.
- **Prompt:** Silhouette standing in the open doorway of a small eatery at night, one arm stretched toward a dark road outside, thin mist, plain unmarked walls and shutters, a threat implied, no signs, no shelves, no bottles, no writing.
- **Prompt cũ (ảnh bị loại):** Silhouette in the open doorway of an eatery pointing toward a dark road outside, thin mist, threatening intent implied.

### LOẠI 05 · `t37_a2_12_two_riders_motorbike_alley_mouth_night`
- **Câu:** `2.03#8` (≈10 s)
- **Lời đọc:** Một người bạn trong nhóm đã chở nó tới gần khu vực ấp Bùi Chu, nhưng thấy nó đứng tần ngần nhìn vào hẻm với vẻ mặt kỳ lạ nên đã kéo nó lại.
- **Cảnh:** Hai bóng trên xe máy dừng ở đầu hẻm tối.
- **Prompt:** Two silhouettes on a motorbike stopped at the mouth of a dark alley at night, seen from the side, one turning to look in, tall banana plants, a single streetlamp, the rear of the bike hidden in deep shadow, no number plate visible, no signs, no writing.
- **Prompt cũ (ảnh bị loại):** Two silhouettes on a motorbike stopped at the mouth of a dark alley at night in Dong Nai, one looking in, hesitant, tall banana plants.

### LOẠI 06 · `t37_a2_15_friend_alone_on_porch_phone_dark`
- **Câu:** `2.03#12` (≈11 s)
- **Lời đọc:** Nếu như đêm hôm ấy tôi quyết liệt hơn, nếu như tôi giữ nó lại bằng mọi giá hoặc gọi một cuộc điện thoại báo cho gia đình bên kia cảnh giác, thì bi kịch đã không xảy ra.
- **Cảnh:** Người bạn ngồi một mình ở hiên, điện thoại tối, ân hận.
- **Prompt:** Silhouette of a young man sitting alone on a porch step at night, head bowed, a dark phone faintly lit in his hands, a low wall and porch light behind him, shoulders and bowed head clearly visible, deep regret, no writing.
- **Prompt cũ (ảnh bị loại):** Silhouette of a young man sitting alone on a porch step at night holding a dark phone, head bowed, regret.

### LOẠI 07 · `t37_a2_19_head_profile_silhouette_smoky_frontal_lobe`
- **Câu:** `2.04#7` (≈7 s)
- **Lời đọc:** Men rượu làm tê liệt vùng vỏ não trước trán, nơi chịu trách nhiệm kiểm soát xung động và phán đoán hậu quả xã hội.
- **Cảnh:** Chân dung bóng đầu người, vùng trán mờ tan như khói.
- **Prompt:** Clear side-profile silhouette of a human head in light grey against a dark background, the forehead region dissolving into drifting dark smoke, the profile outline clearly visible, impaired impulse control, no text.
- **Prompt cũ (ảnh bị loại):** Human head profile silhouette with the forehead region dissolving into dark smoke, concept of impaired impulse control, black background.

### LOẠI 08 · `t37_a3_22_craftsman_workbench_worn_boots_door`
- **Câu:** `3.05#2` (≈7 s)
- **Lời đọc:** Anh Quang là một người thợ hiền lành, chăm chỉ, quanh năm chỉ biết làm lụng nuôi vợ và hai đứa con nhỏ dại.
- **Cảnh:** Bàn thợ với dụng cụ cũ, đôi ủng mòn nơi cửa.
- **Prompt:** Craftsman workbench with worn hand tools and a pair of work boots at the door of a modest home, a warm lamp on the bench, wooden fence and a small house behind, plain bare door and walls, nothing hanging from the ceiling or walls, no ropes, no cords, no writing, nobody present.
- **Prompt cũ (ảnh bị loại):** Craftsman workbench with worn hand tools and a pair of work boots at the door of a modest home, warm lamp, nobody present.

### LOẠI 09 · `t37_a3_25_ambulance_misty_lane_rear_open_lights`
- **Câu:** `3.05#6` (≈10 s)
- **Lời đọc:** Khi nhìn thấy người cha được cáng ra xe cấp cứu với thân thể chi chít ba mươi mốt vết thương, miệng vẫn thều thào gọi tên vợ con, không ai kìm được nước mắt.
- **Cảnh:** Xe cấp cứu trong sương ngõ, đèn quay, dân làng đứng xa.
- **Prompt:** Rear of a plain pale van parked in heavy morning mist on a narrow wet lane with red lamps glowing, the whole rear door and bumper completely smooth and blank with no emblem, no lettering, no plate, bare trees fading into fog, cold blue-grey light, no people.
- **Prompt cũ (ảnh bị loại):** Rear of a plain white van with red warning lamps glowing in heavy morning mist on a narrow wet lane, completely plain bodywork, bare trees fading into fog, cold blue-grey light, cinematic still, film grain

### LOẠI 10 · `t37_a4_17_young_silhouette_rain_window_survivor_guilt`
- **Câu:** `4.04#14` (≈10 s)
- **Lời đọc:** Còn cô bạn gái trẻ tuổi phải gánh chịu Hội chứng tội lỗi của người sống sót, với nỗi ám ảnh rằng gia đình người hàng xóm đã phải chết thay cho mình.
- **Cảnh:** Bóng người trẻ bên cửa sổ mưa, nỗi ám ảnh người sống sót.
- **Prompt:** Silhouette of a young woman seen from behind standing at a rain-streaked window at night, long hair, shoulders drawn in, face never visible, cold light, heavy survivor's guilt, no child, no writing.
- **Prompt cũ (ảnh bị loại):** Small young silhouette at a rain-streaked window looking out at night, heavy trauma, cold light.

### LOẠI 11 · `t37_a4_19_courthouse_exterior_morning_crowd_steps`
- **Câu:** `4.05#1` (≈10 s)
- **Lời đọc:** Ngày mùng sáu tháng mười năm hai nghìn không trăm hai mươi sáu, Tòa án nhân dân tỉnh Đồng Nai đã mở phiên tòa xét xử sơ thẩm công khai vụ án Nguyễn Đức Anh.
- **Cảnh:** Tòa án tỉnh buổi sáng, đám đông bóng người trên bậc thềm.
- **Prompt:** Wide stone courthouse steps empty in morning haze, tall columns cropped at the top of the frame, cold overcast light, no people, no signs, no writing.
- **Prompt cũ (ảnh bị loại):** Crowd of people in dark coats climbing wide stone steps in morning haze, tight framing on steps and shoulders only, upper facade cropped out of picture, cold overcast light, cinematic still, film grain

### LOẠI 12 · `t37_a5_05_crowd_outside_courthouse_dusk_relief`
- **Câu:** `5.02#8` (≈9 s)
- **Lời đọc:** Bản án nghiêm khắc ấy nhận được sự đồng thuận tuyệt đối của dư luận xã hội và làm vơi đi phần nào nỗi căm phẫn của những người ở lại.
- **Cảnh:** Đám đông bóng người ngoài tòa, nhẹ nhõm trong hoàng hôn.
- **Prompt:** Stone building at dusk with a narrow shaft of warm light from its doorway falling across empty steps, a few tiny dark silhouettes far away seen strictly from behind, relief and weariness, tight cinematic framing, no faces, no signs, no writing.
- **Prompt cũ (ảnh bị loại):** Dense crowd of people gathered outside a plain stone building at dusk, tight framing on heads and shoulders, featureless stone wall behind, shaft of light between them, cinematic still, film grain

### LOẠI 13 · `t37_a5_10_local_police_post_gate_warm_light_dusk`
- **Câu:** `5.03#7` (≈12 s)
- **Lời đọc:** Việc can thiệp kịp thời từ gia đình và thông báo cho cơ quan công an địa phương chính là hành động cứu sống không chỉ những nạn nhân tiềm năng mà cứu chính tương lai của con em mình.
- **Cảnh:** Cổng đồn công an địa phương, ánh đèn ấm lúc chiều.
- **Prompt:** Small plain stone gatehouse with a double door and a warm lantern at dusk, iron fence on both sides, bare trees, completely unmarked facade with no signs, no lettering, no writing, empty yard.
- **Prompt cũ (ảnh bị loại):** Gate and entrance of a small local police post at dusk with warm lamplight, plain facade with no markings, empty yard.

### LOẠI 14 · `t37_a5_14_abandoned_bottle_glass_table_late_night`
- **Câu:** `5.04#6` (≈9 s)
- **Lời đọc:** Thứ hai, tuyệt đối không bao giờ bình thường hóa những lời đe dọa bạo lực trong bất kỳ hoàn cảnh nào, kể cả khi đối phương đang say rượu.
- **Cảnh:** Chai và ly bỏ lại trên bàn khuya, lời nói trong cơn say.
- **Prompt:** Plain dark glass bottle with a completely smooth unlabeled glass surface and an empty glass on a wooden table beside a warm lamp late at night, bare room, a window of dark clouds behind, no label, no markings, no writing.
- **Prompt cũ (ảnh bị loại):** Abandoned bottle and glass on a table late at night, empty room, amber lamp, ominous.

### LOẠI 15 · `t37_a5_15_keys_on_table_silhouettes_guiding_friend`
- **Câu:** `5.04#8` (≈12 s)
- **Lời đọc:** Những người bạn, người thân khi nghe thấy người khác tuyên bố muốn giết người trả thù phải có trách nhiệm can thiệp quyết liệt, tách đối tượng khỏi nguồn hung khí và báo ngay cho gia đình nạn nhân để phòng ngừa.
- **Cảnh:** Chùm chìa khóa xe trên bàn, bóng bạn dìu người sang ghế.
- **Prompt:** Motorbike keys lying on a table while one silhouette gently takes them away and a second silhouette sits slumped on a sofa, both seen from the side with faces hidden, a friend taken away from danger, warm lamp, no couple pose, no writing.
- **Prompt cũ (ảnh bị loại):** Motorbike keys on a table, two silhouettes gently guiding a third silhouette to a sofa, prevention and care.


## 4.2. Ảnh MỚI

### MỚI 01 · `t37_a1_01b_closed_blank_dossier_on_dark_desk`
- **Câu:** `1.02#2` (≈9 s)
- **Lời đọc:** Hồ sơ vụ án Nguyễn Đức Anh là một trong những minh chứng điển hình cho sự sụp đổ của các rào cản đạo đức và nhận thức con người.
- **Cảnh:** Hồ sơ vụ án khép kín trên bàn tối dưới ngọn đèn đơn.
- **Prompt:** Thick closed case dossier with a completely blank cover resting on a dark desk beneath a single lamp, thin dust in the light, a plain wall behind, no writing, no people.

### MỚI 02 · `t37_a1_02b_dark_roots_creeping_under_sunlit_lawn`
- **Câu:** `1.02#4` (≈9 s)
- **Lời đọc:** Thế nhưng, chính trong sự chủ quan và thiếu cảnh giác ấy, cái ác đã âm thầm bén rễ và chuẩn bị cho một sự bùng nổ không thể đảo ngược.
- **Cảnh:** Mặt cắt đất: rễ đen âm thầm bén dưới bãi cỏ nắng yên bình.
- **Prompt:** Cutaway of a calm sunlit village lawn with dark thick roots creeping silently through the soil beneath it, a cool contrast between the bright surface and the black underground, no people, no writing.

### MỚI 03 · `t37_a1_07a_dark_yard_corner_beyond_reach_of_light`
- **Câu:** `1.02#11` (≈8 s)
- **Lời đọc:** Khái niệm điểm mù an ninh thôn dã chính là chiếc bẫy tâm lý nguy hiểm nhất ru ngủ sự cảnh giác của mỗi mái ấm.
- **Cảnh:** Góc sân tối nằm ngoài tầm ánh sáng — điểm mù an ninh thôn dã.
- **Prompt:** Dark back corner of a village yard beyond the reach of any lamp, a bare plaster wall and a gap in the wooden fence, cold mist, an unguarded blind spot, no people, no signs, no writing.

### MỚI 04 · `t37_a1_09a_flashlight_beam_tracing_wet_ground_dawn`
- **Câu:** `1.04#1` (≈7 s)
- **Lời đọc:** Hiện trường ban đầu bao giờ cũng kể cho chúng ta những câu chuyện trung thực nhất nếu biết cách lắng nghe từng dấu vết.
- **Cảnh:** Chùm đèn pin lần theo dấu vết trên nền đất ướt lúc rạng sáng.
- **Prompt:** Narrow flashlight beam tracing marks on damp ground at dawn, scattered pale leaves and puddles, long shadows, the first honest clues of a scene, no people, no writing.

### MỚI 05 · `t37_a1_12b_silhouette_watching_lit_house_through_fence_slats`
- **Câu:** `1.04#8` (≈7 s)
- **Lời đọc:** Hắn đã dành rất nhiều thời gian để theo dõi thói quen sinh hoạt và lịch trình của đối tượng mà hắn nhắm tới.
- **Cảnh:** Bóng người rình quan sát ngôi nhà sáng đèn qua khe hàng rào.
- **Prompt:** Faceless silhouette watching a lit village house through the gaps of a wooden fence at night, patient stillness, one warm window across a dark lane, no signs, no writing.

### MỚI 06 · `t37_a1_15a_sleeping_village_lane_still_midnight`
- **Câu:** `1.05#1` (≈7 s)
- **Lời đọc:** Chúng tôi không thể nào ngờ rằng một tai họa kinh hoàng lại có thể giáng xuống mảnh đất Bùi Chu này.
- **Cảnh:** Con ngõ làng say ngủ trong im lặng trước tai họa.
- **Prompt:** Peaceful sleeping village lane at midnight, every house dark except one faint porch lamp, cool mist, utterly ordinary and still, no people, no signs, no writing.

### MỚI 07 · `t37_a1_17b_gate_with_flowerpot_and_childs_bicycle_peaceful`
- **Câu:** `1.05#6` (≈9 s)
- **Lời đọc:** Không ai hiểu nổi chuyện gì đang xảy ra, bởi gia đình anh Quang xưa nay vốn hiền lành và chưa từng to tiếng với bất kỳ ai trong xóm.
- **Cảnh:** Cổng nhà hiền lành với chậu hoa và chiếc xe đạp trẻ con.
- **Prompt:** Modest village house gate with a flowerpot and a small child's bicycle leaning on the fence in soft afternoon light, a peaceful household that never raised its voice, no people, no signs, no writing.

### MỚI 08 · `t37_a1_19b_glass_of_water_filled_to_the_brim_under_lamp`
- **Câu:** `1.06#2` (≈8 s)
- **Lời đọc:** Đằng sau mỗi hành vi bộc phát luôn là một quá trình tích lũy xung động tâm lý kéo dài qua nhiều tháng, thậm chí nhiều năm.
- **Cảnh:** Ly nước đầy tới miệng — xung động tích lũy qua tháng năm.
- **Prompt:** Clear glass of water filled exactly to the brim on a dark table beneath a lamp with a single drop about to fall, slow accumulation, no writing, no people.

### MỚI 09 · `t37_a1_20a_tall_chair_throne_casting_huge_shadow`
- **Câu:** `1.06#3` (≈8 s)
- **Lời đọc:** Cái tôi bị tổn thương, ảo tưởng quyền lực và thói quen kiểm soát cực đoan chính là mảnh đất màu mỡ nuôi dưỡng mầm mống lệch lạc.
- **Cảnh:** Chiếc ghế cao như ngai in bóng khổng lồ lên tường — ảo tưởng quyền lực.
- **Prompt:** Tall plain chair standing alone in a dim room casting an enormous shadow on the wall behind it like a throne, a bruised ego craving power, no people, no writing.

### MỚI 10 · `t37_a1_23b_small_cracked_crown_on_dark_table`
- **Câu:** `1.06#9` (≈4 s)
- **Lời đọc:** Khái niệm Tổn thương ái kỷ, xuất hiện chính tại thời điểm này.
- **Cảnh:** Chiếc vương miện nhỏ nứt vỡ trên bàn tối — tổn thương ái kỷ.
- **Prompt:** Small cracked golden crown lying on a dark table beside shattered glass fragments, narcissistic injury, soft rim light, no people, no writing.

### MỚI 11 · `t37_a1_24b_empty_central_chair_in_spotlight_dethroned`
- **Câu:** `1.06#11` (≈7 s)
- **Lời đọc:** Kẻ ái kỷ không chấp nhận sự thật rằng mình bị phế truất khỏi vị trí trung tâm trong thế giới của người khác.
- **Cảnh:** Chiếc ghế trung tâm bỏ trống dưới đèn rọi — bị phế truất.
- **Prompt:** Empty chair at the center of a dark room under a harsh spotlight with a ring of shadowy lesser chairs around it, dethroned from the center of the world, no people, no writing.

### MỚI 12 · `t37_a2_07b_storm_swirling_inside_glass_bottle_amber`
- **Câu:** `2.02#11` (≈5 s)
- **Lời đọc:** Những lời oán hận dần biến chất thành những ảo tưởng bạo lực rùng rợn.
- **Cảnh:** Cơn bão xoáy trong chai thủy tinh — oán hận biến thành ảo tưởng bạo lực.
- **Prompt:** Dark storm swirling violently inside a clear glass bottle on a bar table with a few tiny lightning flashes, resentment turning violent in the mind, amber backlight, no people, no label, no writing.

### MỚI 13 · `t37_a2_08b_dark_road_out_of_town_single_red_taillight`
- **Câu:** `2.02#13` (≈7 s)
- **Lời đọc:** Hắn công khai tuyên bố sẽ tìm đến tận nhà để dạy cho cô bạn gái một bài học đắt giá bằng máu.
- **Cảnh:** Con đường rời thị trấn tối, một đèn hậu đỏ xa dần — lời đe dọa tìm tới tận nhà.
- **Prompt:** Long dark road leading out of a small town at night with a single red taillight shrinking in the distance, a threat to go to her door, wet asphalt, no plates, no people, no signs.

### MỚI 14 · `t37_a2_09a_sleepless_silhouette_staring_at_ceiling_night`
- **Câu:** `2.03#1` (≈9 s)
- **Lời đọc:** Tôi chính là người ngồi cạnh Đức Anh trong suốt buổi chiều hôm ấy, và ký ức đó đang trở thành cơn ác mộng cắn rứt tôi từng đêm.
- **Cảnh:** Bóng người trằn trọc nhìn trần nhà — ký ức cắn rứt từng đêm.
- **Prompt:** Silhouette of a young man lying awake in bed at night staring at the ceiling, a thin stripe of streetlight across the blanket, haunted regret, face hidden, no writing.

### MỚI 15 · `t37_a2_10b_far_dark_village_one_lit_house_from_porch`
- **Câu:** `2.03#4` (≈8 s)
- **Lời đọc:** Nó thậm chí còn tuyên bố sẽ tìm đến tận nhà để kết thúc tất cả, khiến gia đình cô ấy phải ân hận suốt đời.
- **Cảnh:** Xóm tối ở xa, một ngôi nhà sáng đèn nhìn từ hiên quán.
- **Prompt:** Dark village seen far down a road from a porch at night with a single lit house in the distance, an intent to arrive at her door, thin mist, no people, no signs, no writing.

### MỚI 16 · `t37_a2_12a_insistent_silhouette_gesturing_to_friend_beside_parked_bike`
- **Câu:** `2.03#7` (≈7 s)
- **Lời đọc:** Khoảng mười giờ đêm, nó nằng nặc đòi chở đi có việc riêng, nói dối là đi đòi một món nợ nhỏ.
- **Cảnh:** Bóng người nằng nặc đòi bạn chở đi bên chiếc xe máy đỗ.
- **Prompt:** Silhouette gesturing insistently toward a friend beside a parked motorbike outside a late-night eatery, warm light behind them, faces hidden, the bike's rear in shadow, no plates, no signs, no writing.

### MỚI 17 · `t37_a2_15b_bent_figure_carrying_huge_stone_through_fog`
- **Câu:** `2.03#13` (≈7 s)
- **Lời đọc:** Nỗi ân hận này sẽ theo chúng tôi suốt cả cuộc đời như một bản án lương tâm không bao giờ gột rửa nổi.
- **Cảnh:** Bóng người còng lưng vác tảng đá khổng lồ qua sương — bản án lương tâm.
- **Prompt:** Bent faceless figure carrying a huge stone on his back through dense fog along an empty road, a sentence of conscience, heavy posture, no writing.

### MỚI 18 · `t37_a2_19b_two_shadows_merged_on_wall_large_swallowing_small`
- **Câu:** `2.04#8` (≈8 s)
- **Lời đọc:** Đối tượng nhìn nhận bạn gái cũ không phải như một con người độc lập, mà là một phần mở rộng của chính bản ngã mình.
- **Cảnh:** Hai cái bóng hòa vào nhau, bóng lớn nuốt bóng nhỏ — người yêu là phần mở rộng của bản ngã.
- **Prompt:** Two shadows merged on a bare wall, a large dark one swallowing a small one beside it, lit by one lamp, a possessive extension of the self, no figures, no writing.

### MỚI 19 · `t37_a2_20b_friends_walking_away_into_fog_leaving_empty_chair`
- **Câu:** `2.04#10` (≈11 s)
- **Lời đọc:** Sự can ngăn hời hợt của nhóm bạn, dù xuất phát từ thiện ý, vô tình đã tạo ra một khoảng trống an ninh chết người để đối tượng tự do hành động sau khi họ rời đi.
- **Cảnh:** Những người bạn quay lưng đi vào sương, bỏ lại chiếc ghế trống.
- **Prompt:** Group of friend silhouettes walking away into fog leaving an empty chair by a lit doorway, a thin gap left behind, faces hidden, no signs, no writing.

### MỚI 20 · `t37_a2_20c_taut_rope_fraying_strands_under_tension`
- **Câu:** `2.04#11` (≈9 s)
- **Lời đọc:** Họ chỉ can ngăn ở phần ngọn bằng lời nói, mà không nhận thức được mức độ nguy hiểm cực hạn của một quả bom tâm lý đang đếm ngược.
- **Cảnh:** Sợi dây căng đứt dần từng tao — quả bom tâm lý đếm ngược.
- **Prompt:** Thick rope pulled taut with its strands fraying one by one near the breaking point in dim light, a psychological countdown, no figures, no writing.

### MỚI 21 · `t37_a2_21b_figure_sitting_up_in_bed_wide_awake_night_window`
- **Câu:** `2.05#2` (≈8 s)
- **Lời đọc:** Sau khi người bạn quay xe ra về, Nguyễn Đức Anh đã lập tức bật dậy khỏi giường trong trạng thái hoàn toàn tỉnh táo về mục tiêu.
- **Cảnh:** Bóng người bật dậy ngồi trên giường, tỉnh táo giữa đêm.
- **Prompt:** Silhouette abruptly sitting up on the edge of a rumpled bed at night, wide awake, a pale window behind him, face hidden, sharp purposeful posture, no writing.

### MỚI 22 · `t37_a2_24b_motorbike_wheel_spinning_blur_closeup_night`
- **Câu:** `2.05#8` (≈7 s)
- **Lời đọc:** Thế nhưng đối với Nguyễn Đức Anh, từng vòng quay bánh xe lại là một bước củng cố quyết tâm trả thù đen tối.
- **Cảnh:** Bánh xe máy quay mờ cận cảnh — từng vòng bánh củng cố quyết tâm.
- **Prompt:** Close-up of a motorbike wheel spinning in a motion blur on wet asphalt at night with a smear of red light, determination in every rotation, no plates, no people.

### MỚI 23 · `t37_a3_01a_thick_fog_over_sleeping_village_rooftops_4am`
- **Câu:** `3.02#1` (≈9 s)
- **Lời đọc:** Rạng sáng ngày mùng ba tháng chín năm hai nghìn không trăm hai mươi sáu, màn đêm tại ấp Bùi Chu đặc quánh trong sự im lìm của giấc ngủ say.
- **Cảnh:** Màn sương đặc phủ mái nhà xóm đạo say ngủ lúc rạng sáng.
- **Prompt:** Thick still fog over the rooftops of a sleeping village in the small hours, a few tiled roofs emerging from white, deep silence, no people, no lights, no signs.

### MỚI 24 · `t37_a3_05a_firm_closed_door_seen_from_outside_untouched`
- **Câu:** `3.02#7` (≈10 s)
- **Lời đọc:** Sau những phút loay hoay tìm cách phá cửa bất thành trước sự cảnh giác của gia đình cô gái, Nguyễn Đức Anh nhận ra mục tiêu ban đầu đã hoàn toàn bất khả xâm phạm.
- **Cảnh:** Cánh cửa chắc chắn đóng kín nhìn từ ngoài — mục tiêu bất khả xâm phạm.
- **Prompt:** Sturdy closed wooden door with a strong frame seen from outside at night, untouched and unyielding, a cold stripe of moonlight across its surface, no people, no writing.

### MỚI 25 · `t37_a3_11b_silhouette_frozen_at_crossroads_between_two_roads_one_lamp`
- **Câu:** `3.03#6 → 3.03#7` (≈14 s)
- **Lời đọc:** Trong trạng thái kích động cực hạn, ranh giới đạo đức của hắn hoàn toàn bị xóa sổ. Hắn không thể quay về tay trắng vì sự trở về đồng nghĩa với việc thừa nhận thất bại thảm hại trước bạn bè và chính bản thân.
- **Cảnh:** Bóng người đứng sững ở ngã tư hai con đường dưới một ngọn đèn — không thể quay về tay trắng.
- **Prompt:** Silhouette frozen at a crossroads lit by a single lamp between two dark roads, unable to go back empty-handed, thin mist, face hidden, no signs, no writing.

### MỚI 26 · `t37_a3_13a_row_of_plain_pawns_on_dark_board_looming_hand_shadow`
- **Câu:** `3.03#10 → 3.03#11` (≈18 s)
- **Lời đọc:** Trong mắt hắn lúc đó, gia đình bên cạnh chỉ là một công cụ thay thế để hắn giải phóng cơn uất hận dồn ứ. Họ chỉ đơn thuần là những vật thể thay thế, những phương tiện bi thảm để hắn trút bỏ sự căm phẫn và khẳng định quyền lực sinh sát của một con thú dữ cùng đường.
- **Cảnh:** Hàng quân cờ trơn trên bàn tối, bóng bàn tay trùm lên — người khác chỉ là vật thể thay thế.
- **Prompt:** Row of plain wooden pawn pieces on a dark board with the shadow of a large hand looming over them, people reduced to objects in a distorted mind, no figures, no writing.

### MỚI 27 · `t37_a3_14b_corrugated_tin_roof_between_two_houses_crouching_silhouette_moon`
- **Câu:** `3.04#2` (≈7 s)
- **Lời đọc:** Hắn men theo mái tôn sang nhà anh Nguyễn Viết Quang, cạy cửa tầng hai và lẻn xuống khu vực sinh hoạt bên dưới.
- **Cảnh:** Mái tôn giữa hai ngôi nhà, bóng người khom mình dưới trăng.
- **Prompt:** Corrugated tin roof sloping between two village houses under a pale moon with a crouching silhouette moving along it, wet sheen, face hidden, no signs, no writing.

### MỚI 28 · `t37_a4_04a_magnifier_over_blank_folder_interrogation_lamp`
- **Câu:** `4.02#5` (≈10 s)
- **Lời đọc:** Đây không chỉ là cuộc đấu tranh để làm rõ các tình tiết khách quan của vụ án, mà là một cuộc giải phẫu tâm lý sâu sắc về sự ăn năn muộn màng.
- **Cảnh:** Kính lúp trên tập hồ sơ trắng trong phòng thẩm vấn — cuộc giải phẫu tâm lý.
- **Prompt:** Magnifying glass resting over a completely blank case folder on a metal interrogation table beneath a hanging lamp, a psychological analysis, cold light, no people, no writing.

### MỚI 29 · `t37_a4_04b_crowd_silhouettes_in_rain_looking_up_at_lit_window`
- **Câu:** `4.02#6` (≈10 s)
- **Lời đọc:** Dư luận đặt ra một câu hỏi day dứt: Tại sao con người lại có thể hành động dã man đến như vậy, và liệu sự hối hận sau song sắt có phải là thật?
- **Cảnh:** Đám đông bóng đen dưới mưa ngước nhìn ô cửa sáng — dư luận day dứt.
- **Prompt:** Crowd of faceless silhouettes standing in the rain on a dark street looking up at a single lit window, a public weighed down by unanswered questions, backs to the camera, no signs, no writing.

### MỚI 30 · `t37_a4_09a_slumped_silhouette_head_on_table_shoulders_shaking_lamp`
- **Câu:** `4.03#9 → 4.03#10` (≈15 s)
- **Lời đọc:** Sự ngạo mạn và bình thản giả tạo biến mất hoàn toàn, nhường chỗ cho sự sụp đổ toàn diện của hệ thống phòng vệ tâm lý. Hắn gục đầu xuống bàn, hai vai run lên bần bật và những giọt nước mắt muộn màng bắt đầu tuôn rơi.
- **Cảnh:** Bóng người gục đầu xuống bàn, đôi vai run lên dưới ngọn đèn.
- **Prompt:** Slumped silhouette with his head down on a bare table under a single lamp, shoulders shaking, arrogance gone, face hidden, plain walls, no writing, no papers.

### MỚI 31 · `t37_a4_11a_empty_courtroom_dock_hard_spotlight_on_floor`
- **Câu:** `4.04#2` (≈17 s)
- **Lời đọc:** Chi tiết chấn động nhất trong phiên tòa ngày mùng sáu tháng mười năm hai nghìn không trăm hai mươi sáu là việc bị cáo Nguyễn Đức Anh trả lời to rõ ràng trước hội đồng xét xử: Tôi có uống rượu nhưng tôi không hề say, tôi hoàn toàn không mất năng lực nhận thức hành vi.
- **Cảnh:** Chỗ bị cáo trống trong phòng xử dưới ánh đèn rọi gắt.
- **Prompt:** Empty courtroom dock under a hard spotlight on the floor, wooden rail, dark benches behind, a solemn moment before a bold statement, no people, no signs, no writing.

### MỚI 32 · `t37_a4_15a_hand_gripping_rope_over_dark_water_white_knuckles`
- **Câu:** `4.04#10` (≈10 s)
- **Lời đọc:** Bản năng sinh tồn ích kỷ của cái tôi ái kỷ luôn tìm mọi cách trốn tránh cái chết, dù miệng nói hối hận nhưng thâm tâm vẫn muốn giữ lấy mạng sống của riêng mình.
- **Cảnh:** Bàn tay bám sợi dây trên mặt nước đen — bản năng sinh tồn ích kỷ.
- **Prompt:** Close view of a hand gripping a rope above black water with white knuckles, a selfish instinct to survive, cold light, no face, no writing.

### MỚI 33 · `t37_a4_17b_long_hallway_of_identical_doors_fading_in_mist`
- **Câu:** `4.04#15` (≈8 s)
- **Lời đọc:** Sự dằn vặt của người sống sót có thể dẫn đến trầm cảm nặng và rối loạn căng thẳng sau sang chấn kéo dài suốt nhiều năm.
- **Cảnh:** Hành lang dài với những cánh cửa giống hệt chìm trong sương — ác mộng dai dẳng, rối loạn căng thẳng sau sang chấn.
- **Prompt:** Long hallway lined with identical closed doors fading into mist, a recurring nightmare, cold blue light, no people, no numbers, no writing.

### MỚI 34 · `t37_a4_19b_packed_courtroom_benches_seen_from_behind_dark_silhouettes`
- **Câu:** `4.05#2` (≈8 s)
- **Lời đọc:** Khán phòng xử án chật kín người tham dự, bao trùm bởi bầu không khí u uất và những tiếng khóc nghẹn ngào của gia đình bị hại.
- **Cảnh:** Khán phòng chật kín, các bóng đen nhìn từ phía sau, không thấy mặt.
- **Prompt:** Courtroom packed with rows of dark silhouettes seen strictly from behind, heads bowed under cold overhead light, solemn grief, no faces visible, no signs, no writing.

### MỚI 35 · `t37_a4_20b_empty_wheelchair_by_window_folded_blanket_morning_light`
- **Câu:** `4.05#4` (≈11 s)
- **Lời đọc:** Người cha ấy ngồi đó với đôi mắt vô hồn, mang trên mình ba mươi mốt vết sẹo thể xác chằng chịt và một tâm hồn vĩnh viễn rách nát vì mất đi tất cả người thân yêu nhất.
- **Cảnh:** Chiếc xe lăn trống bên cửa sổ, tấm chăn gấp, ánh sáng ban mai — nỗi mất mát của người cha.
- **Prompt:** Empty wheelchair standing by a window with a folded blanket on its seat in pale morning light, a bare room, absent presence, no people, no writing.

### MỚI 36 · `t37_a5_02a_three_empty_chairs_in_a_row_silent_room_window_light`
- **Câu:** `5.02#3` (≈11 s)
- **Lời đọc:** Tội ác của bị cáo đã cướp đi sinh mạng của ba người vô tội, trong đó có hai trẻ em, và làm một người bị thương tật vĩnh viễn với tỷ lệ bảy mươi sáu phần trăm.
- **Cảnh:** Ba chiếc ghế trống xếp hàng trong căn phòng lặng — ba sinh mạng vô tội.
- **Prompt:** Three empty chairs in a row in a silent bare room lit by a pale window, three lives lost, no people, no objects, no writing.

### MỚI 37 · `t37_a5_05b_tip_of_iceberg_above_dark_water`
- **Câu:** `5.02#9` (≈8 s)
- **Lời đọc:** Thế nhưng, công lý trừng phạt dù nghiêm minh đến đâu cũng chỉ là giải pháp ở phần ngọn sau khi bi kịch đã xảy ra.
- **Cảnh:** Đỉnh tảng băng nhô trên mặt nước tối — công lý chỉ là giải pháp ở phần ngọn.
- **Prompt:** Tip of an iceberg above dark water with the vast mass hidden beneath, justice only the visible tip, cold dawn light, no figures, no writing.

### MỚI 38 · `t37_a5_09b_two_empty_chairs_facing_across_school_desk_dusk`
- **Câu:** `5.03#6` (≈5 s)
- **Lời đọc:** Đừng bao giờ coi đó là chuyện trẻ con cãi nhau rồi tự giải quyết.
- **Cảnh:** Hai chiếc ghế trống đối diện nhau qua bàn học lúc chạng vạng — đừng coi là chuyện trẻ con.
- **Prompt:** Two empty chairs facing each other across a plain wooden school desk at dusk, a quarrel never resolved by itself, soft window light, no people, no writing.

### MỚI 39 · `t37_a5_10b_hand_stopping_rolling_stone_on_slope_last_moment`
- **Câu:** `5.03#8` (≈6 s)
- **Lời đọc:** Sự can thiệp sớm từ pháp luật sẽ ngăn chặn kịp thời những bước chân lầm lạc trước khi quá muộn.
- **Cảnh:** Bàn tay chặn viên đá đang lăn trên dốc vào phút cuối — can thiệp sớm trước khi quá muộn.
- **Prompt:** A hand stopping a rolling stone on a slope at the last moment before it tumbles into a dark ravine, early intervention, cold light, no face, no writing.

### MỚI 40 · `t37_a5_11b_bird_flying_free_from_open_cage_under_lit_porch`
- **Câu:** `5.04#2` (≈6 s)
- **Lời đọc:** Thứ nhất, nhận diện sớm ranh giới giữa tình yêu lành mạnh và sự chiếm hữu ái kỷ độc hại.
- **Cảnh:** Con chim bay tự do khỏi chiếc lồng mở dưới hiên sáng — tình yêu lành mạnh tôn trọng tự do.
- **Prompt:** Bird flying free out of an open cage hanging beneath a warmly lit porch at dusk, respect for freedom in love, soft mist, no people, no writing.

### MỚI 41 · `t37_a5_14b_dark_swirling_liquid_spilling_shadow_in_clear_glass`
- **Câu:** `5.04#7` (≈7 s)
- **Lời đọc:** Lời nói trong cơn say chính là sự bộc lộ trần trụi nhất của những xung động đen tối bị dồn nén trong tiềm thức.
- **Cảnh:** Chất lỏng xoáy tối trong ly trong suốt tỏa bóng — xung động đen bộc lộ trong cơn say.
- **Prompt:** Clear glass with dark liquid swirling inside and a long shadow spilling across the table, buried impulses revealed, amber backlight, no label, no people, no writing.

### MỚI 42 · `t37_a5_15b_lit_phone_held_in_dark_room_calling_family_blank_screen`
- **Câu:** `5.04#9` (≈8 s)
- **Lời đọc:** Sự im lặng hay can ngăn hời hợt của bạn bè có thể biến chính họ thành những người mang chấn thương đạo đức suốt đời.
- **Cảnh:** Bóng người cầm điện thoại sáng trong phòng tối, gọi báo cho gia đình — phòng ngừa.
- **Prompt:** Silhouette holding a glowing phone with a completely blank screen in a dark room, calling to warn a family, tense and urgent, face hidden, no writing.

### MỚI 43 · `t37_a5_16a_farmer_silhouette_closing_gate_latch_at_dusk`
- **Câu:** `5.04#10` (≈10 s)
- **Lời đọc:** Thứ ba, người dân tại các vùng quê yên bình cần phải loại bỏ tâm lý chủ quan, xây dựng thói quen an ninh phòng thủ chủ động cho ngôi nhà của mình.
- **Cảnh:** Bóng người nông dân cài then cổng lúc chạng vạng — loại bỏ tâm lý chủ quan.
- **Prompt:** Farmer silhouette closing a wooden gate latch at dusk, village behind in warm lamplight, a habit of proactive security, face hidden, no signs, no writing.


## 5. Việc còn lại
1. **Người dùng đánh giá** mục 2 (ảnh loại/giữ) và mục 4 (58 prompt); ghi quyết định theo mã ảnh để tôi sửa đúng job.
2. **Sinh 58 ảnh** (Cloudflare, ≈ 6–7 phút) — **chưa làm**, chờ lệnh (tốn quota, L4). Sau khi sinh: soi 100 % ảnh mới (H2/H19/H26), chạy `map_shot_anh --check 37` phải ĐẠT.
3. `provenance.json`: 15 ảnh bị loại vẫn còn dòng cũ (giữ làm hồ sơ); khi sinh lại cùng tên sẽ ghi đè dòng.
4. Bảng shot `02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/Bang_Shot_Anh_Tap37.md` và `.work/shot_map_tap37.json` đã được sinh lại (165 shot).
