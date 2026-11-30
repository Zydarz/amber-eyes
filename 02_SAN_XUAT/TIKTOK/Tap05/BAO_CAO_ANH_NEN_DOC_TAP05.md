# BÁO CÁO ẢNH NỀN DỌC — CLIP TIKTOK TẬP 05 (BẢN 2 — KỊCH BẢN MỚI 27/11/2026)

*Ngày: 30/11/2026 · Bộ ảnh: `assets/bg/tk05_*.png` (**35 nền dọc 9:16**)*
*Kế hoạch: `02_SAN_XUAT/TIKTOK/Tap05/KE_HOACH_CLIP_TAP05.md` (VN bản 2, 50 câu) · `Tap05_EN/` · `Tap05_JA/`*
*Bản báo cáo cũ (24/11, 34 nền cho kịch bản cũ 54 câu): xem git history — commit `9c2646d` · ảnh cũ đã sao lưu ở `.work/_cu/bg_old_tk05_20261130_1230/`*

---

## 1. Tóm tắt

| Hạng mục | Số đo thật |
|---|---|
| Số nền dọc | **35** — 21 nền AI mới (MiniMax) · 1 nền crop mới (tòa án) · 13 nền giữ bản cũ (MiniMax hết allowance) |
| Kích thước | **1080×1920 — 35/35 đúng**, sai số 0 |
| Phủ shot | VI **50/50** (31 nền duy nhất) · EN **54/54** (34 nền) · JA **54/54** (34 nền) — **thiếu file 0** |
| H22 (mỗi nền ≤ 3 shot / ≤ 30 s, tính theo clip) | **0 vi phạm** ở cả VI / EN / JA |
| Vùng chữ hook (y 270–730, x 120–780) | TB **42,7** (ngưỡng ≤ 58) · **0 ảnh** vượt |
| Vùng chữ phụ đề (y 996–1254, x 120–780) | TB **58,6** (ngưỡng ≤ 72) · **0 ảnh** vượt |
| Vệt sáng ngang trong vùng chữ | **0 ảnh** (ngưỡng 0,70) |
| Dòng `provenance.json` | **35** — đủ trường `cong_cu / ngay / dieu_khoan / kiem_tra_thuong_mai` |
| Chi phí | **0 đồng** (MiniMax qua allowance gói, không bật credit auto-consumption) |

### Điểm khác biệt so với bộ cũ (24/11)

1. **Không còn chữ AI vẽ trong ảnh** (H26). Bộ cũ có nền `newspaper_classified_494` in rõ *"Rex it will be ok"*, `church_website_search` là trang web, `metadata_screen` là màn hình có chữ, `book_manuscript_desk` là chữ viết tay. Bộ mới **bỏ hẳn vật mang chữ khỏi khung** (màn hình → mặt sau laptop / dải sáng không ký tự; giấy → mặt phẳng trắng trơn; bảng tin → bảng gỗ trống; thước dây → mặt thước quay ngược).
2. **Ảnh AI mới thay đúng chủ thể theo câu thoại** (H3): mỗi nền có prompt riêng theo đúng lời đang đọc, không dùng lại prompt chung.
3. **Bổ sung 1 nền mới cho 2 shot của kịch bản mới**: `tk05_wichita_courtroom_verdict` (bàn thẩm phán) cho `TK5.01#2` *"Ngày 18 tháng 8 năm 2005, tại tòa án thành phố Wichita"* và `TK5.01#3` *"Dennis Rader nhận 10 bản án tù chung thân…"*. Trước đó 2 shot này dùng `shattered_mask_confession` / `narcissistic_throne` — **sai nghĩa**. Đã vá cả `KE_HOACH_CLIP_TAP05.md` (cột Nền) và `SPEC_AUDIO_CLIP_TAP05.json` (trường `bg`), backup ở `.work/_cu/tk05_remap_20261130_1232/`.

---

## 2. Quy trình đã chạy (tái lập được)

| Bước | Lệnh | Kết quả |
|---|---|---|
| 1 | `py -3 .work/_tk_scan_new_t05.py` | Quét 3 kế hoạch → VN 50 shot / 30 nền · EN 54 / 34 · JA 54 / 34 |
| 2 | `py -3 .work/_tk_src_t05_v2.py` | Danh sách **35 cảnh** + prompt 4 tầng (H21) + câu cấm chữ theo từng cảnh |
| 3 | `py -3 .work/_tk_gen_bg_t05_v2.py 5` | Sinh MiniMax (upload ref 16:9 → `generate_image` 9:16 area 2K → tải) — lô 1–2 **8/8**, lô 3 chạm **402** |
| 4 | `py -3 .work/_tk_gen_loop_t05.py 2 14` | Vòng lặp lô **2 ảnh + tự retry** — **13/13** ảnh thành công → tổng **21 ảnh AI mới** |
| 5 | `py -3 .work/_tk_postprocess_t05_v2.py` | Cánh 9:16 → LANCZOS 1080×1920 + grade noir (sat 0,65 · contrast 1,15) + vignette 45 % + hạt phim 35 mm + tối vùng chữ (đo bằng **L**) → 21 nền mới, backup ảnh cũ `.work/_cu/bg_old_tk05_20261130_1230/` |
| 6 | `py -3 .work/_tk_crop_court_t05.py` | Nền tòa án (crop 9:16 từ `assets/bg/_raw/t5_sedgwick_courtroom.png`, ép cửa sổ vào bàn thẩm phán) |
| 7 | `py -3 .work/_tk_patch_remap_t05.py` | Vá plan + spec cho 2 shot TK5 · **KẾT QUẢ: ĐẠT** (4/4 dòng verify) |
| 8 | `py -3 .work/_tk_verify_final_t05_v2.py` | 35 nền · 35/35 đúng kích thước · 0 vượt ngưỡng · phủ shot 3 ngôn ngữ · **H22 0 vi phạm** · provenance 35 dòng |
| 9 | `py -3 .work/_tk_measure_bg_t05_v2.py` | Montage QC 3 tờ: `.work/qc_montage/tk05_bg_v2_sheet1..3.jpg` |

---

## 3. Danh sách 35 nền dọc và nguồn

### 3.1. AI mới — MiniMax 9:16 (21 nền)

| # | Nền dọc | Ảnh 16:9 tham chiếu | Dùng ở shot (VN bản 2) |
|---:|---|---|---|
| 1 | `tk05_handwritten_note_floppy` | `t5_handwritten_note_floppy.jpg` | TK1 #1 #2 |
| 2 | `tk05_newspaper_classified_494` | `t5_newspaper_classified_494.jpg` | TK1 #3 |
| 3 | `tk05_purple_floppy_disk` | `t5_purple_floppy_disk.png` | TK1 #4 |
| 4 | `tk05_digital_forensics_lab` | `t5_digital_forensics_lab.png` | TK1 #5 |
| 5 | `tk05_metadata_screen` | `t5_metadata_screen.png` | TK1 #6 |
| 6 | `tk05_church_website_search` | `t5_church_website_search.png` | TK1 #7 |
| 7 | `tk05_interrogation_confrontation` | `t5_interrogation_confrontation.png` | TK1 #8 #9 |
| 8 | `tk05_amber_eyes_dossier_05` | `t5_amber_eyes_dossier_05.png` | TK1 #10 · TK2 #10 · TK3 #10 · TK4 #10 · TK5 #10 (CTA) |
| 9 | `tk05_fear_of_oblivion` | `t5_fear_of_oblivion.png` | TK2 #1 · TK5 #7 |
| 10 | `tk05_detective_war_room` | `t5_detective_war_room.png` | TK2 #2 |
| 11 | `tk05_book_manuscript_desk` | `t5_book_manuscript_desk.png` | TK2 #3 |
| 12 | `tk05_narcissist_mirror_shadow` | `t5_narcissist_mirror_shadow.png` | TK2 #4 #5 |
| 13 | `tk05_btk_signature_letter` | `t5_btk_signature_letter.png` | TK2 #6 |
| 14 | `tk05_factor_x_shadow` | `t5_factor_x_shadow.png` | TK2 #7 |
| 15 | `tk05_projection_mask` | `t5_projection_mask.png` | TK2 #8 · TK5 #4 |
| 16 | `tk05_two_faces_silhouette` | `t5_two_faces_silhouette.jpg` | TK2 #9 · TK3 #1 |
| 17 | `tk05_rader_house_park_city` | `t5_rader_house_park_city.png` | TK3 #6 · TK4 #2 |
| 18 | `tk05_lutheran_church_exterior` | `t5_lutheran_church_exterior.png` | TK3 #2 |
| 19 | `tk05_scout_camp_campfire` | `t5_scout_camp_campfire.png` | TK3 #3 |
| 20 | `tk05_compliance_truck_street` | `t5_compliance_truck_street.png` | TK3 #4 |
| 21 | `tk05_compliance_measuring_tape` | `t5_compliance_measuring_tape.png` | TK3 #5 |

### 3.2. Mới — crop dự phòng 9:16 (1 nền)

| # | Nền dọc | Ảnh gốc | Ghi chú |
|---:|---|---|---|
| 22 | `tk05_wichita_courtroom_verdict` | `t5_sedgwick_courtroom.png` | Bàn thẩm phán, ép cửa sổ 9:16 vào vùng bàn (dùng cho TK5 #2 #3) |

### 3.3. Giữ bản cũ — MiniMax hết allowance (13 nền)

| # | Nền dọc | Nguồn bản cũ | Dùng ở shot (VN / EN / JA) |
|---:|---|---|---|
| 23 | `tk05_concrete_wall_divide` | crop 16:9 | TK3 #7 |
| 24 | `tk05_family_dinner_warmth` | crop 16:9 | TK3 #8 · TK4 #4 #5 |
| 25 | `tk05_kerri_rawson_tears` | crop 16:9 | TK4 #1 #3 |
| 26 | `tk05_highway_takedown_arrest` | crop 16:9 | TK4 #6 |
| 27 | `tk05_shattered_mask_confession` | crop 16:9 | TK3 #9 · TK4 #7 |
| 28 | `tk05_narcissistic_throne` | crop 16:9 | TK4 #8 |
| 29 | `tk05_darkened_house_exterior` | crop 16:9 | TK4 #9 · TK5 #6 |
| 30 | `tk05_solitary_confinement_cell` | crop 16:9 | TK5 #1 #5 |
| 31 | `tk05_redflag_rule_control` | crop 16:9 | EN/JA TK5 #3 #4 |
| 32 | `tk05_redflag_shallow_affect` | crop 16:9 | EN/JA TK5 #5 #6 |
| 33 | `tk05_redflag_secret_trophies` | crop 16:9 | EN/JA TK5 #7 #8 |
| 34 | `tk05_redflag_narcissistic_hubris` | crop 16:9 | EN/JA TK5 #9 #10 |
| 35 | `tk05_closing_desk` | crop 16:9 | TK5 #8 #9 |

---

## 4. Bẫy gặp được và cách xử lý

| # | Bẫy | Cách xử lý |
|---|---|---|
| **B1** | **MiniMax chạm trần allowance (402)** — lô 7 ảnh chỉ được 3/7 rồi bị chặn: *"the plan allowance cannot cover this image generation and credit auto-consumption is turned off… at least 100 credits of balance are required"* | **KHÔNG tự bật credit auto-consumption** (tiền của anh). Chuyển sang lô nhỏ 2 ảnh + tự retry: lô nhỏ **vẫn chạy được** khi lô lớn bị chặn ⇒ đã sinh được **21 ảnh**. 13 ảnh còn lại giữ bản cũ để không chặn dựng video |
| **B2** | **"No text" trong prompt không đủ** — MiniMax vẽ màn hình web có chữ, bảng tin, chữ viết tay | Áp **4 bước**: gỡ chữ khỏi prompt → mô tả bề mặt trắng trơn → câu phủ định mạnh → **đưa vật mang chữ ra khỏi khung** (màn hình → mặt sau laptop / dải sáng không ký tự; giấy → mặt phẳng trắng; bảng tin → tường trơn; thước dây → mặt thước quay ngược) |
| **B3** | MiniMax thêm `" (1)"` vào tên file khi tên đã tồn tại trên Drive | Chuẩn hoá tên khi tải về (`re.sub(r"\s\(\d+\)$", "")`) ⇒ tên file trong `assets/bg/` luôn `tk05_<ten>.png`, khớp plan/spec |
| **B4** | `upload_temp_url` hết hạn sau 1 giờ | Upload **ngay trước mỗi lô**, song song 6 luồng (upload là bước chậm nhất) |
| **B5** | Đo vùng chữ bằng RGB-average lúc crop nhưng QC đo bằng luminance **L** | Hậu kỳ mới đo bằng **L** ngay trong lúc tối (`darken_bands_strict`) — lệch 0 với QC |
| **B6** | `best_window` tự chọn cửa sổ 9:16 "nhiều nét nhất" → chọn nhầm **ghế** thay vụ **bàn thẩm phán** | Ép cửa sổ theo vị trí chủ thể (`centre = 0,575` chiều ngang) cho nền tòa án |
| **B7** | Có tài liệu chưa đồng bộ: **EN/JA còn là kịch bản cũ (20/11, 54 câu)**, chỉ VN là bản mới (27/11, 50 câu) | Không sửa kịch bản EN/JA (việc của anh). 4 nền `redflag_*` chỉ EN/JA dùng ⇒ vẫn sinh/giữ để không thiếu nền |

---

## 5. QC bằng mắt (H1 / H2 / H19 / H20) — **người dùng thực hiện**

Đo tự động đã đạt 35/35, nhưng **soi mắt là việc của anh** (H2/H19: cổng đo không phân biệt được nền nào khớp lời).

Montage để soi: `.work/qc_montage/tk05_bg_v2_sheet1.jpg` · `sheet2.jpg` · `sheet3.jpg` (35 ô, 4 cột × 4 hàng/tờ). Ảnh gốc 1080×1920 nằm ở `assets/bg/tk05_*.png`.

**Gợi ý thứ tự soi (nhóm rủi ro cao trước):**
1. **Nền AI mới có vật dễ sinh chữ**: `tk05_purple_floppy_disk` (nhãn đĩa), `tk05_newspaper_classified_494` (mặt kính lúp trên giấy), `tk05_detective_war_room` (streak 0,69 — sát ngưỡng), `tk05_rader_house_park_city` (0,67), `tk05_metadata_screen` (0,64).
2. **Nền có người**: `tk05_interrogation_confrontation` (2 bóng người đối diện) · `tk05_two_faces_silhouette` (2 bóng cùng một người) — phải **không lộ mặt** (H1).
3. **Nền crop mới**: `tk05_wichita_courtroom_verdict` — kiểm tra ấn tượng của bàn thẩm phán có đủ "nặng" cho câu *"10 bản án tù chung thân"* không.
4. **13 nền giữ bản cũ** (mục 3.3) — là bản crop 16:9 cũ, chủ thể có thể bị cắt; nếu anh thấy chưa ổn thì báo tên, em sinh lại khi MiniMax mở allowance.

---

## 6. Việc còn lại

1. **13 nền chưa sinh lại bằng AI** (mục 3.3) — MiniMax đang bị chặn allowance. Khi anh bật *Settings → Usage & model → Credits → credit auto-consumption* (phải là **credit đã mua** ≥ 100) hoặc allowance gói reset, chạy:
   `py -3 .work/_tk_gen_loop_t05.py 2 14` → `py -3 .work/_tk_postprocess_t05_v2.py` → `py -3 .work/_tk_verify_final_t05_v2.py`
   (script tự bỏ qua ảnh đã có, chạy lại được nhiều lần).
2. **Soi mắt 35 nền** (mục 5).
3. **EN/JA còn là kịch bản cũ** — cần viết lại theo bản VN mới rồi cập nhật `SPEC_AUDIO_CLIP_TAP05_EN/JA.json`; hiện tại 4 nền `redflag_*` chỉ dùng cho EN/JA, nếu kịch bản mới không dùng tới thì sẽ thành ảnh thừa (H22) — cần gỡ khỏi jobs khi chốt.
4. **Dựng 5 clip 9:16** — bước 4 của `KE_HOACH_CLIP_TAP05.md` (cần 50 file WAV theo `SPEC_AUDIO_CLIP_TAP05.json`; kịch bản đang ở trạng thái *chờ duyệt*).
5. **Không commit media** (L10): 35 ảnh `assets/bg/tk05_*.png` bị `.gitignore` loại — chỉ commit tài liệu + script.

---

## 7. Script đã tạo (`.work/`)

`_tk_src_t05_v2.py` (35 cảnh + prompt) · `_tk_gen_bg_t05_v2.py` (sinh MiniMax) · `_tk_gen_loop_t05.py` (lô nhỏ + retry) · `_tk_postprocess_t05_v2.py` (hậu kỳ + provenance) · `_tk_crop_court_t05.py` (nền crop tòa án) · `_tk_patch_remap_t05.py` (vá plan + spec) · `_tk_verify_final_t05_v2.py` (cổng cuối) · `_tk_measure_bg_t05_v2.py` (đo + montage) · `_tk_scan_new_t05.py` (quét plan)
