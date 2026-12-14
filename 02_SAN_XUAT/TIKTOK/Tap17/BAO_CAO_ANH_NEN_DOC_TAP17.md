# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 17 (TikTok) — TURPIN FAMILY · 13 ĐỨA TRẺ TRONG NGỤC TÙ NGOẠI Ô

*Ngày bàn giao: 11/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái: **40/40 ảnh đã sinh + hậu kỳ + bàn giao** — bộ nền dọc cho 6 clip TikTok.*

> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, không có phân loại H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và báo cáo những gì đo được.

## 1. Kịch bản đã đọc — nguồn sự thật

| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |
|---|---|---:|---:|
| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap17/KE_HOACH_CLIP_TAP17.md` | 51 | **40** |
| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap17_EN/KE_HOACH_CLIP_TAP17_EN.md` | 51 | **40** |
| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap17_JA/KE_HOACH_CLIP_TAP17_JA.md` | 51 | **40** |

- **40 mã nền `t17_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên 3 file kế hoạch (VI/EN/JA): 40/40/40, khác biệt 0.
- ⇒ **40 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ.
- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP17.md`, đối chiếu lại bằng máy với `.work/_tk_src_t17.py`: **IDENTICAL**, khác biệt 0):

| Clip | Chủ đề | Số nền |
|---|---|---:|
| **TK1** | Cuộc gọi 911 rạng sáng từ “ngôi nhà kinh hoàng” | 9 |
| **TK2** | Vỏ bọc “gia đình kiểu mẫu” & Hiệu ứng Hào quang | 8 |
| **TK3** | Lệch pha thời gian & Những món đồ chơi chưa từng bóc | 7 |
| **TK4** | Hội chứng Điên cuồng đôi & Sự ấu trĩ hóa có chủ đích | 8 |
| **TK5** | Kế hoạch hai năm & Cú nhảy sinh tồn của Jordan | 9 |
| **TK6** | Bản án chung thân & Khép lại ngục tù ngoại ô | 8 |

## 2. Vì sao phải sinh thuần (text-to-image)

- Bộ nền 16:9 gốc của Tập 17 (`assets/bg/t17_*.png`) **không còn trên ổ đĩa** (`assets/bg/` không có file `t17_*`; `assets/bg/_raw/` cũng không có).
- ⇒ **40 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 khi có ảnh tham chiếu (H26).
- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap17.json` (80 mô tả/prompt EN) + `02_SAN_XUAT/Ho_So_Toi_Pham/Tap17/Danh_Sach_Anh_Tap17.md` → chuyển & gom lại cho khung dọc trong `.work/_tk_src_t17.py` (nguồn sự thật cho prompt).

## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)

| Tầng | Nội dung |
|---|---|
| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · David Fincher × truyện tranh tội phạm cũ |
| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |
| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng lưng** (V5) |
| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |

**Rà từ khoá gây chữ (§6.1) trước khi sinh** — mọi vật mang chữ được mô tả là **bề mặt trống** + mệnh đề `completely blank and unmarked with no writing at all`. Quét tự động bằng máy (regex có word-boundary) trên **cả 40 bối cảnh**: **0 từ khoá nghi chữ**.

| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |
|---|---|---|
| `tk17_dispatcher_headset_trembling_desk` | case sheet + bút | tờ case sheet **trắng trơn, không chữ**; cốc/bút không nhãn |
| `tk17_computer_engineer_desk_blueprints` | sơ đồ mạch + tài liệu + bản vẽ | sơ đồ **không nhãn**, bìa tài liệu **trơn**, bản vẽ **không ký tự** |
| `tk17_financial_collapse_bankruptcy_notices` | phong thư + tờ giấy + dây đỏ | phong thư **đóng, không ghi**, tờ giấy **trắng, không số** |
| `tk17_sandcastle_day_school_sign_closed` | đơn tư thục + con dấu đỏ | đơn **trắng trơn**, con dấu là **vệt mực đỏ trừu tượng không ký tự** |
| `tk17_two_year_escape_plan_secret_corner` | bút chì + mảnh giấy | mảnh giấy **trắng, không chữ** |
| `tk17_fourteen_felony_guilty_plea_docs` | văn bản tòa + bút | trang văn bản **trắng trơn, không ký tự, không chữ ký** |
| `tk17_district_attorney_indictment_press` | micro + hồ sơ + tờ rơi | micro **không logo**, hồ sơ **bìa trơn**, tờ giấy **trắng** |
| `tk17_compartmentalization_two_drawers_void` | ảnh gia đình trong ngăn kéo | ảnh **mờ, không chú thích, không số** |
| `tk17_evidence_photos_polaroid_clutch` | ảnh chụp trong nhà | ảnh **mờ trong bóng tối, không chú thích, không số** |
| `tk17_amber_eyes_closing_dossier_turpin` | tập hồ sơ + huy hiệu | bìa hồ sơ **trơn, không tiêu đề**, huy hiệu **không ký tự** |
| `tk17_inverted_day_night_clock_blinds` | mặt đồng hồ | mặt đồng hồ **chìm vào bóng tối, không số đọc được** |
| `tk17_dispatcher_lifeline_monitor_night` | màn hình GPS | màn hình **các khối sáng trừu tượng, không giao diện, không chữ** |
| `tk17_broadcast_interview_studio_hope` | micro phỏng vấn | micro **không logo, không nhãn** |
| `tk17_hoarded_unopened_toys_boxes` | hộp đồ chơi | hộp **không in, không chữ**; bao bì **trong suốt** |
| `tk17_complete_social_blindspot_concept` | lọ thuốc + bàn chải | lọ thuốc **không nhãn, không chữ** |
| `tk17_coercive_control_matrix_diagram` | lưới dây + ổ khóa + cổng | lưới dây **không nhãn, không ký tự** |

> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), không phải kết luận QC về ảnh đã sinh.

## 4. Hậu kỳ (giống Tập 08–16)

1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**
2. Giảm saturation 35 % · tăng contrast 15 %
3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · **vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)

## 5. Số đo thật — 40/40 ảnh

Đo lại trên **toàn bộ 40 ảnh đã hậu kỳ** bằng `.work/_tk_measure_t17.py` (GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):

| Chỉ số | Kết quả | Ngưỡng | Đạt |
|---|---:|---:|---|
| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **40/40** |
| hook mean (y 270–730) | 12.7 – 57.9 (TB 44.0) | ≤ 58 | **40/40** |
| sub mean (y 996–1254) | 3.9 – 71.2 (TB 47.6) | ≤ 72 | **40/40** |
| vệt ngang **trong vùng chữ** | 0.00 – 0.67 | ≤ 0,70 | **40/40** |

### 5.1 Bảng đo chi tiết 40 nền

| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |
|---|---:|---:|---:|---:|
| `tk17_amber_eyes_closing_dossier_turpin` | 49.1 | 23.1 | 0.25 | 0.57 (764) |
| `tk17_broadcast_interview_studio_hope` | 55.6 | 59.4 | 0.58 | 0.89 (1368) |
| `tk17_child_dignity_open_park_swing` | 43.2 | 14.0 | 0.13 | 0.20 (1314) |
| `tk17_clandestine_wifi_glow_wardrobe` | 22.3 | 69.5 | 0.37 | 0.30 (918) |
| `tk17_coercive_control_matrix_diagram` | 57.3 | 71.2 | 0.46 | 0.43 (858) |
| `tk17_community_vigilance_neighborhood_dawn` | 54.7 | 35.5 | 0.17 | 0.30 (924) |
| `tk17_compartmentalization_two_drawers_void` | 55.8 | 3.9 | 0.00 | 0.60 (942) |
| `tk17_complete_social_blindspot_concept` | 45.3 | 39.5 | 0.50 | 0.50 (858) |
| `tk17_computer_engineer_desk_blueprints` | 44.6 | 61.2 | 0.52 | 0.50 (816) |
| `tk17_courthouse_steps_shadow_justice` | 43.6 | 48.4 | 0.14 | 0.01 (1382) |
| `tk17_dark_house_twelve_siblings_void` | 56.0 | 30.5 | 0.46 | 0.43 (1387) |
| `tk17_deactivated_cellphone_clutched_hand` | 49.5 | 37.4 | 0.33 | 0.31 (842) |
| `tk17_dehumanization_living_props_shelf` | 37.8 | 62.0 | 0.62 | 0.59 (1091) |
| `tk17_deputy_campos_cruiser_fog_arrival` | 52.6 | 70.2 | 0.36 | 0.35 (929) |
| `tk17_disneyland_identical_shirts_facade` | 41.1 | 69.1 | 0.22 | 0.12 (1161) |
| `tk17_dispatcher_headset_trembling_desk` | 30.1 | 66.5 | 0.01 | 0.90 (897) |
| `tk17_dispatcher_lifeline_monitor_night` | 53.7 | 45.3 | 0.47 | 0.75 (836) |
| `tk17_district_attorney_indictment_press` | 54.6 | 45.6 | 0.34 | 0.31 (1079) |
| `tk17_escalation_ropes_to_iron_chains` | 57.9 | 42.5 | 0.31 | 0.68 (831) |
| `tk17_evidence_photos_polaroid_clutch` | 32.7 | 67.7 | 0.06 | 0.02 (998) |
| `tk17_financial_collapse_bankruptcy_notices` | 50.8 | 67.6 | 0.66 | 0.63 (889) |
| `tk17_folie_a_deux_entwined_shadows` | 39.5 | 26.9 | 0.52 | 0.46 (741) |
| `tk17_forgiveness_as_liberation_concept` | 12.7 | 68.0 | 0.04 | 0.85 (940) |
| `tk17_fourteen_felony_guilty_plea_docs` | 49.5 | 39.0 | 0.67 | 0.77 (782) |
| `tk17_gift_of_fear_protective_instinct` | 44.2 | 27.8 | 0.28 | 0.18 (789) |
| `tk17_hoarded_unopened_toys_boxes` | 54.1 | 31.9 | 0.01 | 0.10 (823) |
| `tk17_hospital_warm_meal_healing_bed` | 55.2 | 14.7 | 0.31 | 0.68 (935) |
| `tk17_house_of_horrors_dark_hallway` | 21.6 | 67.8 | 0.30 | 0.17 (1279) |
| `tk17_imminent_relocation_cardboard_threat` | 46.6 | 57.0 | 0.31 | 0.25 (1123) |
| `tk17_infantilization_concept_baby_crib_shadow` | 56.8 | 27.8 | 0.15 | 0.18 (865) |
| `tk17_inverted_day_night_clock_blinds` | 27.9 | 69.5 | 0.41 | 0.39 (1316) |
| `tk17_iron_chains_and_bedpost_shadows` | 36.6 | 71.2 | 0.35 | 0.29 (1118) |
| `tk17_jordan_turpin_spark_of_survival` | 35.6 | 29.0 | 0.19 | 0.09 (777) |
| `tk17_las_vegas_vow_renewal_glitz_shadow` | 39.8 | 13.4 | 0.31 | 0.29 (855) |
| `tk17_perris_suburban_mist_dawn` | 56.4 | 37.2 | 0.11 | 0.16 (925) |
| `tk17_sandcastle_day_school_sign_closed` | 30.9 | 65.8 | 0.00 | 0.59 (1317) |
| `tk17_stunted_adult_victims_tragedy` | 42.5 | 49.7 | 0.28 | 0.30 (811) |
| `tk17_suburban_facade_curtain_drawn` | 32.7 | 69.4 | 0.17 | 0.39 (936) |
| `tk17_two_year_escape_plan_secret_corner` | 46.4 | 69.0 | 0.30 | 0.38 (1268) |
| `tk17_window_escape_sill_shadow` | 40.9 | 38.2 | 0.49 | 0.47 (699) |

### 5.2 Quan sát kỹ thuật để anh QC đối chiếu (KHÔNG phải kết luận đạt/không đạt)

Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có dải sáng nằm ngoài vùng đặt chữ:

| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |
|---|---:|---:|---|
| `tk17_broadcast_interview_studio_hope` | 0.89 | 1368 | — cần anh soi ở bản sáng 2,0× |
| `tk17_dispatcher_headset_trembling_desk` | 0.90 | 897 | — cần anh soi ở bản sáng 2,0× |
| `tk17_dispatcher_lifeline_monitor_night` | 0.75 | 836 | — cần anh soi ở bản sáng 2,0× |
| `tk17_forgiveness_as_liberation_concept` | 0.85 | 940 | — cần anh soi ở bản sáng 2,0× |
| `tk17_fourteen_felony_guilty_plea_docs` | 0.77 | 782 | — cần anh soi ở bản sáng 2,0× |

⇒ Các vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ không ảnh hưởng vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang lạ) là **việc anh QC quyết định**, em chỉ ghi số đo và vị trí.

**Soi bằng mắt (bản sáng 2,0×) trên 20 nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã bàn giao (`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`):

| Nền | Bề mặt cần soi |
|---|---|
| `tk17_dispatcher_headset_trembling_desk` | case sheet + bút + cốc |
| `tk17_computer_engineer_desk_blueprints` | sơ đồ mạch + tài liệu + bản vẽ |
| `tk17_financial_collapse_bankruptcy_notices` | phong thư + tờ giấy + dây đỏ |
| `tk17_sandcastle_day_school_sign_closed` | đơn tư thục + con dấu đỏ |
| `tk17_two_year_escape_plan_secret_corner` | bút chì + mảnh giấy |
| `tk17_fourteen_felony_guilty_plea_docs` | văn bản tòa + bút |
| `tk17_district_attorney_indictment_press` | họp báo + micro + hồ sơ |
| `tk17_compartmentalization_two_drawers_void` | ảnh gia đình trong ngăn kéo |
| `tk17_evidence_photos_polaroid_clutch` | ảnh chụp trong nhà |
| `tk17_amber_eyes_closing_dossier_turpin` | tập hồ sơ + huy hiệu |
| `tk17_inverted_day_night_clock_blinds` | mặt đồng hồ + rèm che |
| `tk17_dispatcher_lifeline_monitor_night` | màn hình GPS |
| `tk17_broadcast_interview_studio_hope` | micro phỏng vấn |
| `tk17_hoarded_unopened_toys_boxes` | hộp đồ chơi |
| `tk17_complete_social_blindspot_concept` | lọ thuốc + bàn chải |
| `tk17_dark_house_twelve_siblings_void` | nhà kín rèm |
| `tk17_house_of_horrors_dark_hallway` | hành lang + rác + cửa |
| `tk17_iron_chains_and_bedpost_shadows` | xích + ổ khóa |
| `tk17_escalation_ropes_to_iron_chains` | dây thừng + xích + ổ khóa |
| `tk17_coercive_control_matrix_diagram` | lưới dây + ổ khóa |

### 5.3 Các quan sát em ghi lại để anh quyết định (KHÔNG phải kết luận)

Em **không** tự kết luận vi phạm, **không** xoá ảnh, **không** sửa prompt, **không** sinh lại — anh soi rồi quyết định; nếu anh loại nền nào, báo em tên.

### A. Mặt lộ rõ (V5/H1) — soi thấy 2 nền

| Nền | Vùng (toạ độ 1080×1920) | Cái quan sát được (bản sáng 2,4–3,2×) | File bằng chứng |
|---|---|---|---|
| `tk17_compartmentalization_two_drawers_void` | ảnh gia đình trong ngăn kéo · x ≈ 250–560, y ≈ 700–900 | Trong khung ảnh có **4 người với khuôn mặt vẽ rõ** (mắt, mũi, miệng, cằm) — người đàn ông đứng mặc vest và một người lớn ngồi kế bên. Đây là **khuôn mặt vẽ, không phải bóng lưng** | `assets/bg/tk17_compartmentalization_two_drawers_void.png` — crop (250,700)–(560,900) |
| `tk17_gift_of_fear_protective_instinct` | 2 đứa trẻ giữa khung · x ≈ 480–900, y ≈ 620–1080 | **Cả hai đứa trẻ đều có khuôn mặt nghiêng vẽ rõ** — thấy mũi, môi, cằm, hốc mắt của đứa lớn, và mũi/môi/cằm của đứa nhỏ. Không phải bóng lưng thuần | `assets/bg/tk17_gift_of_fear_protective_instinct.png` — crop (480,620)–(900,1080) |

### B. Ký tự giả / vết giống chữ (H26) — soi thấy 8 nền

| Nền | Vùng | Cái quan sát được | Mức |
|---|---|---|---|
| `tk17_sandcastle_day_school_sign_closed` | con dấu tròn đỏ trên tờ đơn · x ≈ 465–575, y ≈ 1215–1290 | **Con dấu có ký tự giả vòng quanh vàng dấu** (đọc gần giống `…87…` / `…SEI…`) + vài nét ở giữa, trên nền giấy trắng nên lộ rõ | **Rõ** |
| `tk17_jordan_turpin_spark_of_survival` | bìa sách trên bàn · x ≈ 560–880, y ≈ 880–1030 | **Bìa sách có các hàng nét ngang giống chữ viết tay** (nhiều dòng, đều đặn) — không đọc được chữ nào nhưng rõ là nét chữ AI vẽ | **Rõ** |
| `tk17_dispatcher_lifeline_monitor_night` | màn hình phía bên phải · x ≈ 930–1080, y ≈ 900–1200 | Màn hình nhỏ ngoài cùng bên phải có **một bảng nét cong vặn giống ký tự**. Các màn hình lớn giữa khung chỉ có sơ đồ đường nét trừu tượng. Vùng này **nằm ngoài vùng đặt chữ an toàn** (x 120–780) | Rõ (ngoài vùng chữ) |
| `tk17_inverted_day_night_clock_blinds` | tờ giấy trên sàn · x ≈ 660–800, y ≈ 1650–1730 | Tờ giấy có **vài nét ngang giống dòng chữ viết tay** (không đọc được ký tự nào) | Thấp |
| `tk17_computer_engineer_desk_blueprints` | sơ đồ trên bàn vẽ | Sơ đồ gồm **đường nét + nét gạch ngang đều** (như nét kẻ trong bản vẽ kỹ thuật), không có ký tự; thước bên trái chỉ có vạch chấm | Thấp |
| `tk17_escalation_ropes_to_iron_chains` | vết bong tróc trên tường · nửa trên khung | Vết bong tróc có vài nét cong, **vài nét thoáng giống chữ cái**; hai ổ khóa giữa dưới **chỉ có vạch chéo dọc, không chữ** | Thấp |
| `tk17_folie_a_deux_entwined_shadows` | vết bong tróc trên tường · x ≈ 700–1080, y ≈ 700–1300 | Vết bong tróc tường có vài nét thoáng giống chữ cái; **cả 3 nhân vật là bóng lưng đen tuyệt đối, không mặt** | Thấp |
| `tk17_las_vegas_vow_renewal_glitz_shadow` | ô cửa sổ sáng · x ≈ 400–700, y ≈ 500–1200 | Ở thumbnail trông như biển hiệu neon có chữ, nhưng **phóng 2,6× thì ra là các vệt sáng dọc + nước mưa chảy**, không có ký tự nào | Không phải chữ |
| `tk17_suburban_facade_curtain_drawn` | mặt bãi cỏ · x ≈ 120–1080, y ≈ 1330–1620 | Ở thumbnail trông như chữ viết trên cỏ, phóng 3,6× thì ra là **lá cây rơi + cống thoát nước**, không có ký tự | Không phải chữ |

### C. Đã soi và thấy SẠCH — không thấy ký tự, không thấy mặt

| Nền | Ghi chú |
|---|---|
| `tk17_amber_eyes_closing_dossier_turpin` | Tập hồ sơ + huy hiệu lông + tách trà: **không chữ, không số** |
| `tk17_broadcast_interview_studio_hope` | Khung tranh trên tường **trống** (chỉ vạch dọc của khung); micro không logo |
| `tk17_child_dignity_open_park_swing` | Xích đu + cây, không chữ |
| `tk17_clandestine_wifi_glow_wardrobe` | Đầu người trong tủ **bóng lưng đen tuyệt đối, không mặt**; quần áo không chữ |
| `tk17_coercive_control_matrix_diagram` | Lưới dây + ổ khóa + cổng: **không nhãn** |
| `tk17_complete_social_blindspot_concept` | Bàn chải + lọ thuốc không nhãn: **không chữ** |
| `tk17_courthouse_steps_shadow_justice` | Cột đá + bậc thềm: **không chữ, không biển hiệu** |
| `tk17_dark_house_twelve_siblings_void` | Nhà kín rèm: **không chữ, không số** |
| `tk17_deactivated_cellphone_clutched_hand` | Màn hình điện thoại **nứt nhưng trắng trơn, không chữ** |
| `tk17_dehumanization_living_props_shelf` | Hình nân gỗ trống: **không khuôn mặt, không chữ** |
| `tk17_deputy_campos_cruiser_fog_arrival` | Xe tuần tra: **không nhãn, không số, không logo** |
| `tk17_disneyland_identical_shirts_facade` | Áo đồng phục giống nhau: **không in chữ** |
| `tk17_district_attorney_indictment_press` | Bục + micro: **tờ giấy trắng trơn, không chữ** |
| `tk17_dispatcher_headset_trembling_desk` | Tờ case sheet **trắng trơn, không nét chữ**; cốc không nhãn; bút không chữ |
| `tk17_evidence_photos_polaroid_clutch` | Người đội mũ, **mặt chìm trong bóng, không nét mặt**; ảnh trong tay **không có nội dung đọc được** |
| `tk17_financial_collapse_bankruptcy_notices` | Phong thư + tờ giấy + dây đỏ: **không ghi chữ** |
| `tk17_fourteen_felony_guilty_plea_docs` | Trang văn bản có **vết mực loang hình vân tay, không ký tự**; bút không chữ |
| `tk17_forgiveness_as_liberation_concept` | Mắt xích đứt trên sàn đá: **không chữ** |
| `tk17_fourteen_felony_guilty_plea_docs` | (xem trên) |
| `tk17_hoarded_unopened_toys_boxes` | Hộp đồ chơi: **không in, không chữ** |
| `tk17_hospital_warm_meal_healing_bed` | Khung tranh trên tường **trống**; khay cơm/ly nước/chăn **không nhãn**; người bên giường **bóng lưng đen, không mặt** |
| `tk17_house_of_horrors_dark_hallway` | Hành lang rác + cửa: **không chữ** |
| `tk17_imminent_relocation_cardboard_threat` | Thùng carton + băng keo: **không in, không chữ** |
| `tk17_infantilization_concept_baby_crib_shadow` | Hai người lớn cúi over nôi: **bóng lưng đen tuyệt đối, không mặt**; nôi không chữ |
| `tk17_iron_chains_and_bedpost_shadows` | Xích + ổ khóa trên thân giường: **chỉ vạch chéo dọc, không chữ** |
| `tk17_jordan_turpin_spark_of_survival` | Ngọn nến + đồng hồ bỏ túi: **không chữ** (riêng bìa sách xem mục B) |
| `tk17_las_vegas_vow_renewal_glitz_shadow` | Ô cửa sổ sáng: **không ký tự** (xem mục B) |
| `tk17_perris_suburban_mist_dawn` | Phố ngoại ô: **không chữ** |
| `tk17_sandcastle_day_school_sign_closed` | Phần đơn giấy **trắng trơn** (riêng con dấu xem mục B) |
| `tk17_stunted_adult_victims_tragedy` | Nệm + rèm: **không chữ** |
| `tk17_two_year_escape_plan_secret_corner` | Mảnh giấy trên sàn **trắng**, bút chì không chữ |
| `tk17_community_vigilance_neighborhood_dawn` | Phố ngoại ô bình minh: **không chữ**; người đi bộ **bóng lưng** |
| `tk17_window_escape_sill_shadow` | Nhân vật **bóng lưng hoàn toàn** (không mặt, không mắt); kính vỡ **không có chữ** |

### D. Một quan sát về KỊCH BẢN (không phải về ảnh)

- `KE_HOACH_CLIP_TAP17.md` — dòng **`TK6.01#4`** đang đọc *"Trong phiên tòa, nhiều người con đã dũng cảm đứng lên đối diện cha mẹ để khép lại quá khứ tăm tối"* nhưng cột nền lại trỏ **`t17_hospital_warm_meal_healing_bed`** (cảnh bệnh viện). Lệch nội dung nằm ở **kịch bản**, không phải ở ảnh — em sinh ảnh theo đúng tên nền trong bảng. Anh quyết định có cần đổi cột nền của dòng đó không; em không tự sửa kịch bản.

Tóm lại: **toàn bộ 40 ảnh** đã được soi; **2 nền có mặt lộ rõ** và **3 nền có ký tự giả rõ** là những chỗ em thấy được — phần đánh giá H26/H1/V5 là của anh.

### 5.4 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc đã sinh | **40/40** |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t17/` · 40 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk17_*.png` — 40 file 1080×1920 |
| Dòng `provenance.json` | **40** dòng `assets/bg/tk17_*.png` (**40 có `prompt`**, **40 có `kich_thuoc_goc`**)

## 6. Allowance MiniMax — lịch sử nạp credit

MiniMax trả lỗi **402** khi hết plan allowance:

> *"image generation needs at least 100 credits, or the equivalent plan allowance, available before it starts (1 paid image). This amount is reserved in advance so the finished images can be paid for, for a smoother experience … credit auto-consumption is turned off on this account; tell the user to turn on credit auto-consumption in Settings > Usage & model > Credits, or wait for the plan allowance to reset"*

| Lần gọi | Giờ | Thành công | Thất bại | Ghi chú |
|---|---|---:|---:|---|
| `_tk_img_receipt_t17_p_r01_c00.json` | 10/12 15:18:41 | 1 | 0 | — |
| `_tk_img_receipt_t17_a_r01_c00.json` | 10/12 15:19:56 | 4 | 0 | — |
| `_tk_img_receipt_t17_a_r01_c01.json` | 10/12 15:20:18 | 0 | 4 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r02_c00.json` | 10/12 15:30:21 | 0 | 2 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r03_c00.json` | 10/12 15:40:24 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r04_c00.json` | 10/12 15:50:27 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r05_c00.json` | 10/12 16:00:30 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r06_c00.json` | 10/12 16:10:32 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r07_c00.json` | 10/12 16:20:35 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_a_r08_c00.json` | 10/12 16:30:38 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r01_c00.json` | 11/12 10:10:24 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r01_c01.json` | 11/12 10:11:11 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r01_c02.json` | 11/12 10:11:57 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r01_c03.json` | 11/12 10:12:51 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r01_c04.json` | 11/12 10:13:12 | 0 | 4 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r02_c00.json` | 11/12 10:23:21 | 0 | 2 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r03_c00.json` | 11/12 10:33:28 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r04_c00.json` | 11/12 10:43:37 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r05_c00.json` | 11/12 10:53:43 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r06_c00.json` | 11/12 11:03:51 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r07_c00.json` | 11/12 11:13:58 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r08_c00.json` | 11/12 11:24:05 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r09_c00.json` | 11/12 11:34:12 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan allowance, available b |
| `_tk_img_receipt_t17_b_r10_c00.json` | 11/12 11:44:39 | 1 | 0 | — |
| `_tk_img_receipt_t17_b_r10_c01.json` | 11/12 11:45:33 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r10_c02.json` | 11/12 11:46:23 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r10_c03.json` | 11/12 11:47:09 | 4 | 0 | — |
| `_tk_img_receipt_t17_b_r10_c04.json` | 11/12 11:47:41 | 3 | 0 | — |
| `_tk_img_receipt_t17_b_r11_c00.json` | 11/12 11:58:21 | 0 | 0 | None |
| `_tk_img_receipt_t17_b_r12_c00.json` | 11/12 12:08:54 | 3 | 0 | — |

- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 10 phút, **không đổi engine** (đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số `width/height`, Kaggle KHÔNG dùng cho nền mới).
- Toàn bộ **40/40** nền trong bộ kế hoạch đã có ảnh; không còn nền nào thiếu.

## 7. File bàn giao

Thư mục `02_SAN_XUAT/TIKTOK/Tap17/QC_NEN_9x16/`:

| File | Nội dung |
|---|---|
| `tk17_<ten>.png` × **40** | 40 nền dọc 1080×1920 — bản bàn giao để anh QC |
| `Contact_sheet_40.png` | montage 40 ô (ô 384 px) — bản gốc |
| `Contact_sheet_40_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `Zoom_1of3_tren_bright.png` | 20 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |
| `Zoom_vung_giua_bright.png` | cùng 20 nền — cắt vùng giữa, sáng 2,0× |
| `Zoom_1of3_duoi_bright.png` | cùng 20 nền — cắt 1/3 dưới, sáng 2,0× |
| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 5 nền rủi ro nhất (màn hình / văn bản / đơn tư thục / đồng hồ / ảnh chụp) |
| `DANH_SACH_NEN_TAP17.md` | danh sách 40 nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |

| File | Nội dung |
|---|---|
| `assets/bg/tk17_<ten>.png` | 40 nền dọc 1080×1920 — file dùng lúc dựng video |
| `.work/_tk_src_t17.py` | 40 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t17.py` | script sinh MiniMax (batch thích ứng 402) |
| `.work/_tk_postprocess_t17.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t17.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk_measure_t17.py` | đo lại 40 ảnh (hook / sub / vệt ngang) |
| `.work/_tk_text_zoom_t17.py` | dựng 3 bảng zoom soi chữ |
| `.work/_tk_zoom_detail_t17.py` | dựng bảng soi chi tiết 3,0× cho 5 nền rủi ro nhất |
| `.work/_tk17_measure_40.json` | số đo thô từng ảnh |

## 8. Việc còn lại

1. **Anh QC 40 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng kiểm tra.
2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ anh duyệt trước.
3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk17_*.png` + SPEC_AUDIO_CLIP_TAP17.json của VI/EN/JA trỏ đúng tên ảnh).
4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit tài liệu + script.
