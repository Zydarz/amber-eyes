# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 16 (TikTok) — JOHN LIST · BREEZE KNOLL

*Ngày: 09/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái: **44/44 ảnh đã sinh + hậu kỳ + bàn giao** — bộ nền dọc cho 6 clip TikTok.*

> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, không có phân loại H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và báo cáo những gì đo được.

## 1. Kịch bản đã đọc — nguồn sự thật

| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |
|---|---|---:|---:|
| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap16/KE_HOACH_CLIP_TAP16.md` | 51 | **44** |
| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap16_EN/KE_HOACH_CLIP_TAP16_EN.md` | 51 | **44** |
| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap16_JA/KE_HOACH_CLIP_TAP16_JA.md` | 51 | **44** |

- **44 mã nền `t16_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên 3 file kế hoạch (VI/EN/JA): 44/44/44, khác biệt 0.
- ⇒ **44 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ.
- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP16.md`):

| Clip | Chủ đề | Số nền |
|---|---|---:|
| **TK1** | Ngôi nhà sáng đèn suốt một tháng & thảm kịch Breeze Knoll | 9 |
| **TK2** | Chiếc kéo cắt mặt trong album ảnh & kịch bản đào tẩu | 8 |
| **TK3** | Cơn ác mộng tài chính & bức thư thú tội 5 trang | 8 |
| **TK4** | Bẫy tâm lý OCPD & ngụy biện đạo đức | 9 |
| **TK5** | Bức tượng sáp lão hóa 18 năm của Frank Bender | 8 |
| **TK6** | Cuộc gọi định mệnh từ hàng xóm & 5 án chung thân | 8 |

## 2. Vì sao phải sinh thuần (text-to-image)

- Bộ nền 16:9 gốc của Tập 16 (`assets/bg/t16_*.png`) **không còn trên ổ đĩa** (`assets/bg/` không có file `t16_*`; `assets/bg/_raw/` cũng không có).
- ⇒ **44 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 khi có ảnh tham chiếu (H26).
- Mô tả cảnh gốc lấy từ `02_SAN_XUAT/Ho_So_Toi_Pham/Tap16/Danh_Sach_Anh_Tap16.md` (147 ảnh nền 16:9 của Tập 16, mô tả tiếng Việt) + `.work/bg_jobs_tap16.json` (83 mô tả/prompt EN) → chuyển & gom lại cho khung dọc trong `.work/_tk_src_t16.py` (nguồn sự thật cho prompt).

## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)

| Tầng | Nội dung |
|---|---|
| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · David Fincher × truyện tranh tội phạm cũ |
| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |
| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng lưng** (V5) |
| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |

**Rà từ khoá gây chữ (§6.1) trước khi sinh** — mọi vật mang chữ được mô tả là **bề mặt trống** + mệnh đề `completely blank and unmarked with no writing at all`:

| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |
|---|---|---|
| `tk16_a1_c07_snow_covered_porch_unread_mail` | báo + thư từ chồng trên bậc | phong bì & mặt báo **trống, không nội dung, không địa chỉ, không tem** |
| `tk16_a1_c04_unemployment_bank_deficit_letters` | thư sa thải + giấy báo nợ | phong bì nguyên vẹn **không ghi**, mặt giấy **trắng trơn** |
| `tk16_accountant_ledger_red_deficit_ink` | sổ kế toán có con số mực đỏ | cột kẻ ngang + **vệt mực đỏ** (không ký tự, không số đọc được) |
| `tk16_a1_c06_patricia_theater_script_bedroom` | tập kịch bản | bìa sách vải **trống, không tiêu đề** |
| `tk16_a1_c11_confession_letter_five_pages_pastor` | thư thú tội 5 trang | tờ giấy **trắng, không chữ, không ký tự** |
| `tk16_a2_c06_vintage_radio_humming_hymns` | đài radio có thang sóng | mặt đài **trơn, không tên đài, không số** |
| `tk16_a2_c13_cognitive_dissonance_moral_trap` | sách + chìa khóa két | bìa sách **trơn**, chìa khóa **không chữ** |
| `tk16_a3_c08_selfish_preservation_masked_piety` | ghi chú + vé đào tẩu | tiền & vé **không chữ, không số, không chân dung** |
| `tk16_a2_c11_detectives_studying_ocpd_profile` | hồ sơ tính cách | tập giấy **trắng trơn, không tiêu đề** |
| `tk16_a4_c03_richard_walter_profiler_notes` | bản ghi chép tâm lý | trang giấy **trắng, không heading** |
| `tk16_a4_c01_yellowed_mugshot_challenge` | ảnh chụp hồ sơ | ảnh **phai, mờ, không chú thích, không số hồ sơ** |
| `tk16_vintage_crt_television_broadcast_amw` | màn hình tivi | màn hình **không đồ hoạ, không logo, không phụ đề** |
| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | màn hình phát sóng | hình **grainy, nét sóng tĩnh, không chữ, không logo** |
| `tk16_richmond_accounting_office_desk_arrest` | máy tính + giấy cuộn | máy **trơn, không số, không logo**; cuộn giấy **trắng** |
| `tk16_a4_c11_fingerprint_card_matching_records` | thẻ vân tay | thẻ **trơn, không tên, không số** |
| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | bia đá | bia **không khắc, không tên, không số, không ngày** |
| `tk16_a1_c10_ballroom_sleeping_bags_tiffany_skylight` | túi ngủ có nhãn | túi ngủ **không nhãn, không tem** |

> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), không phải kết luận QC về ảnh đã sinh.

## 4. Hậu kỳ (giống Tập 08–15)

1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**
2. Giảm saturation 35 % · tăng contrast 15 %
3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · **vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)

## 5. Số đo thật — 44/44 ảnh

Đo lại trên **toàn bộ 44 ảnh đã hậu kỳ** bằng `.work/_tk_measure_t16.py` (GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):

| Chỉ số | Kết quả | Ngưỡng | Đạt |
|---|---:|---:|---|
| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **44/44** |
| hook mean (y 270–730) | 13.2 – 58.0 (TB 37.9) | ≤ 58 | **44/44** |
| sub mean (y 996–1254) | 8.0 – 71.8 (TB 53.1) | ≤ 72 | **44/44** |
| vệt ngang **trong vùng chữ** | 0.00 – 0.70 | ≤ 0,70 | **44/44** |

### 5.1 Bảng đo chi tiết 44 nền

| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |
|---|---:|---:|---:|---:|
| `tk16_a1_c01_breeze_knoll_victorian_facade` | 57.2 | 28.0 | 0.05 | 0.20 (942) |
| `tk16_a1_c02_john_list_conservative_suit_silhouette` | 57.8 | 32.5 | 0.38 | 0.31 (495) |
| `tk16_a1_c04_unemployment_bank_deficit_letters` | 57.3 | 56.9 | 0.62 | 0.52 (849) |
| `tk16_a1_c05_john_pretending_train_commute` | 55.8 | 44.8 | 0.28 | 0.50 (834) |
| `tk16_a1_c06_patricia_theater_script_bedroom` | 19.9 | 66.3 | 0.19 | 0.03 (1015) |
| `tk16_a1_c07_snow_covered_porch_unread_mail` | 40.4 | 68.4 | 0.47 | 0.83 (1333) |
| `tk16_a1_c08_police_flashlight_entering_window` | 23.3 | 70.0 | 0.57 | 0.50 (1213) |
| `tk16_a1_c09_freezing_corridor_silent_mansion` | 26.8 | 44.2 | 0.27 | 0.26 (1171) |
| `tk16_a1_c10_ballroom_sleeping_bags_tiffany_skylight` | 18.2 | 71.8 | 0.33 | 0.26 (953) |
| `tk16_a1_c11_confession_letter_five_pages_pastor` | 56.9 | 8.0 | 0.01 | 0.81 (814) |
| `tk16_a1_c12_chevrolet_impala_abandoned_airport` | 30.8 | 45.2 | 0.57 | 0.86 (796) |
| `tk16_a2_c01_detectives_dusting_empty_frames` | 13.2 | 37.7 | 0.46 | 0.43 (1191) |
| `tk16_a2_c02_family_album_cutout_faces` | 57.1 | 70.2 | 0.52 | 0.64 (917) |
| `tk16_a2_c03_sharp_scissors_cut_photos_floor` | 38.6 | 70.3 | 0.46 | 0.64 (1427) |
| `tk16_a2_c06_vintage_radio_humming_hymns` | 14.3 | 45.4 | 0.13 | 0.11 (1090) |
| `tk16_a2_c07_thermostat_cranked_freezing_cold` | 57.1 | 40.9 | 0.14 | 0.36 (961) |
| `tk16_a2_c11_detectives_studying_ocpd_profile` | 29.8 | 57.7 | 0.69 | 0.44 (1145) |
| `tk16_a2_c13_cognitive_dissonance_moral_trap` | 26.2 | 70.6 | 0.67 | 0.48 (1167) |
| `tk16_a3_c02_ocpd_versus_ocd_distorted_mirror` | 44.8 | 27.9 | 0.70 | 0.19 (781) |
| `tk16_a3_c04_chasm_between_perfection_ruin` | 27.0 | 68.2 | 0.23 | 0.78 (1452) |
| `tk16_a3_c07_moral_disengagement_scales_sin` | 57.6 | 26.2 | 0.18 | 0.63 (803) |
| `tk16_a3_c08_selfish_preservation_masked_piety` | 35.6 | 60.5 | 0.68 | 0.53 (902) |
| `tk16_a3_c09_cognitive_compartmentalization_cabinet` | 24.7 | 71.1 | 0.32 | 0.27 (1091) |
| `tk16_a4_c01_yellowed_mugshot_challenge` | 15.2 | 67.2 | 0.05 | 0.42 (1347) |
| `tk16_a4_c02_frank_bender_sculpting_studio` | 35.4 | 70.7 | 0.63 | 0.44 (1294) |
| `tk16_a4_c03_richard_walter_profiler_notes` | 34.3 | 65.7 | 0.00 | 0.94 (825) |
| `tk16_a4_c04_clay_bust_aging_features_glasses` | 56.5 | 37.9 | 0.43 | 0.42 (599) |
| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | 16.3 | 69.3 | 0.52 | 0.45 (1116) |
| `tk16_a4_c06_wanda_flannery_watching_tv_shock` | 18.5 | 70.7 | 0.35 | 0.25 (1351) |
| `tk16_a4_c09_telephone_call_hotline_tip` | 54.8 | 16.7 | 0.40 | 0.63 (898) |
| `tk16_a4_c11_fingerprint_card_matching_records` | 32.3 | 64.5 | 0.66 | 0.85 (925) |
| `tk16_a5_c01_sentencing_five_life_terms` | 21.7 | 55.0 | 0.65 | 0.54 (868) |
| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | 47.4 | 63.4 | 0.28 | 0.20 (1111) |
| `tk16_accountant_ledger_red_deficit_ink` | 31.8 | 64.9 | 0.00 | 0.89 (811) |
| `tk16_amber_eyes_closing_dossier_list` | 50.1 | 36.5 | 0.24 | 0.24 (949) |
| `tk16_breeze_knoll_grand_ballroom_empty` | 16.0 | 27.4 | 0.38 | 0.34 (330) |
| `tk16_carved_family_album_empty_silhouettes` | 40.5 | 61.4 | 0.63 | 0.48 (916) |
| `tk16_chevrolet_impala_airport_parking_snow` | 55.9 | 52.8 | 0.55 | 0.73 (760) |
| `tk16_colorado_neighbor_whispering_telephone` | 22.6 | 69.3 | 0.43 | 0.30 (1174) |
| `tk16_frank_bender_sculpting_clay_tools` | 58.0 | 56.8 | 0.61 | 0.25 (1151) |
| `tk16_lutheran_cross_austere_study_wall` | 32.7 | 60.7 | 0.35 | 0.33 (790) |
| `tk16_richmond_accounting_office_desk_arrest` | 57.8 | 51.9 | 0.28 | 0.41 (186) |
| `tk16_vintage_crt_television_broadcast_amw` | 50.4 | 54.7 | 0.38 | 0.27 (951) |
| `tk16_westfield_residential_avenue_spring` | 50.4 | 35.2 | 0.04 | 0.02 (1139) |

### 5.2 Quan sát kỹ thuật để anh QC đối chiếu (KHÔNG phải kết luận đạt/không đạt)

Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có dải sáng nằm ngoài vùng đặt chữ:

| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |
|---|---:|---:|---|
| `tk16_a1_c07_snow_covered_porch_unread_mail` | 0.83 | 1333 | — cần anh soi ở bản sáng 2,0× |
| `tk16_a1_c11_confession_letter_five_pages_pastor` | 0.81 | 814 | — cần anh soi ở bản sáng 2,0× |
| `tk16_a1_c12_chevrolet_impala_abandoned_airport` | 0.86 | 796 | — cần anh soi ở bản sáng 2,0× |
| `tk16_a3_c04_chasm_between_perfection_ruin` | 0.78 | 1452 | — cần anh soi ở bản sáng 2,0× |
| `tk16_a4_c03_richard_walter_profiler_notes` | 0.94 | 825 | — cần anh soi ở bản sáng 2,0× |
| `tk16_a4_c11_fingerprint_card_matching_records` | 0.85 | 925 | — cần anh soi ở bản sáng 2,0× |
| `tk16_accountant_ledger_red_deficit_ink` | 0.89 | 811 | — cần anh soi ở bản sáng 2,0× |
| `tk16_chevrolet_impala_airport_parking_snow` | 0.73 | 760 | — cần anh soi ở bản sáng 2,0× |

⇒ Các vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ không ảnh hưởng vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang lạ) là **việc anh QC quyết định**, em chỉ ghi số đo và vị trí.

**Soi bằng mắt (bản sáng 2,0×) trên 16 nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã bàn giao (`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`):

| Nền | Bề mặt cần soi |
|---|---|
| `tk16_a1_c07_snow_covered_porch_unread_mail` | phong bì + báo + thư trên bậc |
| `tk16_a1_c04_unemployment_bank_deficit_letters` | phong bì sa thải + thư nợ |
| `tk16_accountant_ledger_red_deficit_ink` | sổ kế toán + bút máy |
| `tk16_a1_c06_patricia_theater_script_bedroom` | tập kịch bản + radio |
| `tk16_a1_c11_confession_letter_five_pages_pastor` | thư 5 trang + kính lúp |
| `tk16_a2_c06_vintage_radio_humming_hymns` | mặt đài radio |
| `tk16_a2_c13_cognitive_dissonance_moral_trap` | cân + sách + chìa khóa két |
| `tk16_a3_c08_selfish_preservation_masked_piety` | ghi chú + vé + bàn thờ |
| `tk16_a2_c11_detectives_studying_ocpd_profile` | hồ sơ + kính lúp |
| `tk16_a4_c03_richard_walter_profiler_notes` | bản ghi chép tâm lý |
| `tk16_a4_c01_yellowed_mugshot_challenge` | ảnh lưu trữ + hộp thư |
| `tk16_vintage_crt_television_broadcast_amw` | màn hình CRT |
| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | màn hình phát sóng |
| `tk16_richmond_accounting_office_desk_arrest` | máy cộng + giấy + còng tay |
| `tk16_a4_c11_fingerprint_card_matching_records` | thẻ vân tay |
| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | bia đá |


### 5.2b Các quan sát em ghi lại để anh quyết định (KHÔNG phải kết luận)

Em **không** tự kết luận vi phạm, **không** xoá ảnh, **không** sửa prompt, **không** sinh lại — anh soi rồi quyết định; nếu anh loại nền nào, báo em tên.

| Nền | Vùng | Cái quan sát được (bản sáng 2,0–3,0×) | File bằng chứng |
|---|---|---|---|
| `tk16_a4_c04_clay_bust_aging_features_glasses` | tượng đất sét, giữa khung | **Bức tượng có khuôn mặt vẽ rõ** (mống mắt, sống mũi, miệng, nếp nhăn) + cặp kính gọng — đây là chủ thể của cảnh TK5 nên em vẫn mô tả khuôn mặt; anh quyết định có chấp nhận không | `assets/bg/tk16_a4_c04_clay_bust_aging_features_glasses.png` |
| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | màn hình CRT + dải dưới màn hình | Màn hình **sáng trắng ở vùng soi 3×** (không đọc được chữ); ngay dưới màn hình có một **dải ô nhỏ đều đặn** giống hàng nút điều khiển — em không soi được đó là chữ | `Zoom_chi_tiet_bright.png` |
| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | hình trên màn hình (bản gốc) | Màn hình có **hình bức tượng màu trắng, mờ trong nét sóng tĩnh** (đúng thiết kế trong prompt) | `Contact_sheet_44.png` ô 25 |
| `tk16_a1_c11_confession_letter_five_pages_pastor` | mảnh giấy trên bàn | Tờ giấy **trắng trơn, không thấy nét chữ**; chỉ có nếp gấp | `Zoom_chi_tiet_bright.png` |
| `tk16_accountant_ledger_red_deficit_ink` | trang sổ | **Cột kẻ dọc + vệt mực đỏ**, không có ký tự hay số đọc được (đúng thiết kế) | `Zoom_chi_tiet_bright.png` |
| `tk16_a4_c01_yellowed_mugshot_challenge` | ảnh lưu trữ | Ảnh **phai mờ, chỉ còn một mảng tối dạng chân dung, không thấy mặt rõ**; có vệt nâu ố (foxing) đúng tuổi già | `Zoom_chi_tiet_bright.png` |
| `tk16_a2_c02_family_album_cutout_faces` | 4 khung chân dung trong album | **Cả 4 khung đều có khuôn mặt bị khoét thành lỗ đen** — đúng ý đồ bối cảnh | `assets/bg/tk16_a2_c02_family_album_cutout_faces.png` |
| `tk16_vintage_crt_television_broadcast_amw` | màn hình tivi trong phòng | Màn hình **trắng xanh không có hình, không có chữ** | `Zoom_vung_giua_bright.png` |
| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | bia đá + tường nhà tù | Bia đá **trắng trơn, không khắc tên/số**; tường nhà tù phía sau có vệt gạch dọc đều (gạch, không phải chữ) | `Zoom_vung_giua_bright.png` |
| `tk16_a1_c07_snow_covered_porch_unread_mail` | ván hiên + chồng báo | Ván hiên có **vân sọc dọc**; chồng báo/thư nằm ngoài khung soi này (x ≈ 850–1080) — anh soi ở `Zoom_1of3_duoi_bright.png` | `Zoom_chi_tiet_bright.png` |

Ngoài ra, trên contact sheet 44: toàn bộ nhân vật hiện dạng **bóng lưng** (không thấy mắt, không thấy mặt), các vật mang chữ đã được mô tả bề mặt trống trong prompt và hiện đúng như thiết kế — **việc đánh giá H26/H1/V5 là của anh**.

### 5.3 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc đã sinh | **44/44** |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t16/` · 44 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk16_*.png` — 44 file 1080×1920 |
| Dòng `provenance.json` | **44** dòng `assets/bg/tk16_*.png` (**44 có `prompt`**, **44 có `kich_thuoc_goc`**)

## 6. Allowance MiniMax — lịch sử nạp credit

MiniMax trả lỗi **402** khi hết plan allowance:

> *"image generation needs at least 100 credits, or the equivalent plan allowance, available before it starts (1 paid image). This amount is reserved in advance so the finished images can be paid for, for a smoother experience … credit auto-consumption is turned off on this account; tell the user to turn on credit auto-consumption in Settings > Usage & model > Credits, or wait for the plan allowance to reset"*

| Lần gọi | Giờ | Thành công | Thất bại | Ghi chú |
|---|---|---:|---:|---|
| `_tk_img_receipt_t16_a_r01_c00.json` | 09/12 21:22:02 | 4 | 0 | — |
| `_tk_img_receipt_t16_a_r01_c01.json` | 09/12 21:23:12 | 4 | 0 | — |
| `_tk_img_receipt_t16_a_r01_c02.json` | 09/12 21:24:32 | 4 | 0 | — |
| `_tk_img_receipt_t16_a_r01_c03.json` | 09/12 21:25:10 | 0 | 4 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_a_r02_c00.json` | 09/12 21:35:15 | 0 | 2 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_a_r03_c00.json` | 09/12 21:45:21 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r01_c00.json` | 09/12 21:45:53 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r02_c00.json` | 09/12 21:51:00 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r03_c00.json` | 09/12 21:56:06 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r04_c00.json` | 09/12 22:01:24 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c01.json` | 09/12 22:01:45 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c02.json` | 09/12 22:02:08 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c03.json` | 09/12 22:02:28 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c04.json` | 09/12 22:02:51 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c05.json` | 09/12 22:03:11 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c06.json` | 09/12 22:03:31 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c07.json` | 09/12 22:03:51 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c08.json` | 09/12 22:04:20 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c09.json` | 09/12 22:04:40 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c10.json` | 09/12 22:05:01 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c11.json` | 09/12 22:05:21 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c12.json` | 09/12 22:05:52 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c13.json` | 09/12 22:06:20 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c14.json` | 09/12 22:06:51 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c15.json` | 09/12 22:07:33 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c16.json` | 09/12 22:07:55 | 1 | 0 | — |
| `_tk_img_receipt_t16_b_r04_c17.json` | 09/12 22:08:23 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r05_c00.json` | 09/12 22:13:36 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r06_c00.json` | 09/12 22:18:50 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r07_c00.json` | 09/12 22:24:19 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r08_c00.json` | 09/12 22:29:31 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r09_c00.json` | 09/12 22:34:40 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r10_c00.json` | 09/12 22:39:47 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_b_r11_c00.json` | 09/12 22:44:55 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_c_r01_c00.json` | 09/12 22:45:14 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_c_r02_c00.json` | 09/12 22:50:19 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_c_r03_c00.json` | 09/12 22:55:23 | 0 | 1 | image generation needs at least 100 credits, or the equivalent plan al |
| `_tk_img_receipt_t16_c_r04_c00.json` | 09/12 23:00:39 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c01.json` | 09/12 23:01:06 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c02.json` | 09/12 23:01:24 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c03.json` | 09/12 23:01:45 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c04.json` | 09/12 23:02:11 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c05.json` | 09/12 23:02:36 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c06.json` | 09/12 23:02:56 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c07.json` | 09/12 23:03:14 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c08.json` | 09/12 23:03:34 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c09.json` | 09/12 23:03:55 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c10.json` | 09/12 23:04:17 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c11.json` | 09/12 23:04:36 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c12.json` | 09/12 23:04:59 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c13.json` | 09/12 23:05:19 | 1 | 0 | — |
| `_tk_img_receipt_t16_c_r04_c14.json` | 09/12 23:05:40 | 1 | 0 | — |

- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 5–10 phút, **không đổi engine** (đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số `width/height`, Kaggle KHÔNG dùng cho nền mới).
- Toàn bộ **44/44** nền trong bộ kế hoạch đã có ảnh; không còn nền nào thiếu.

## 7. File bàn giao

Thư mục `02_SAN_XUAT/TIKTOK/Tap16/QC_NEN_9x16/`:

| File | Nội dung |
|---|---|
| `tk16_<ten>.png` × **44** | 44 nền dọc 1080×1920 — bản bàn giao để anh QC |
| `Contact_sheet_44.png` | montage 44 ô (ô 384 px) — bản gốc |
| `Contact_sheet_44_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `Zoom_1of3_tren_bright.png` | 16 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |
| `Zoom_vung_giua_bright.png` | cùng 16 nền — cắt vùng giữa, sáng 2,0× |
| `Zoom_1of3_duoi_bright.png` | cùng 16 nền — cắt 1/3 dưới, sáng 2,0× |
| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 5 nền rủi ro nhất (màn hình / thư / sổ / ảnh lưu trữ / hiên) |
| `DANH_SACH_NEN_TAP16.md` | danh sách 44 nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |

| File | Nội dung |
|---|---|
| `assets/bg/tk16_<ten>.png` | 44 nền dọc 1080×1920 — file dùng lúc dựng video |
| `.work/_tk_src_t16.py` | 44 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t16.py` | script sinh MiniMax (batch thích ứng 402) |
| `.work/_tk_postprocess_t16.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t16.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk_measure_t16.py` | đo lại 44 ảnh (hook / sub / vệt ngang) |
| `.work/_tk_text_zoom_t16.py` | dựng 3 bảng zoom soi chữ |
| `.work/_tk_zoom_detail_t16.py` | dựng bảng soi chi tiết 3,0× cho 5 nền rủi ro nhất |
| `.work/_tk16_measure_44.json` | số đo thô từng ảnh |

## 8. Việc còn lại

1. **Anh QC 44 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng kiểm tra.
2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ anh duyệt trước.
3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk16_*.png` + SPEC_AUDIO_CLIP_TAP16.json của VI/EN/JA trỏ đúng tên ảnh).
4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit tài liệu + script.
