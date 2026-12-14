# BÁO CÁO ẢNH NỒN DỌC 9:16 · TẬP 14 (TikTok) — BETTY BRODERICK

*Ngày: 08/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái: **36/36 ảnh đã sinh + hậu kỳ + bàn giao** · allowance MiniMax đã mở lại lúc ~17:00, vòng nền tự sinh nốt 14 ảnh còn lại rồi tự dừng.*

> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, không có phân loại
> H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và báo cáo
> những gì đo được.

---

## 1. Kịch bản đã đọc — nguồn sự thật

| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |
|---|---|---:|---:|
| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap14/KE_HOACH_CLIP_TAP14.md` | 50 | **36** |
| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap14_EN/KE_HOACH_CLIP_TAP14_EN.md` | 50 | **36** |
| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap14_JA/KE_HOACH_CLIP_TAP14_JA.md` | 50 | **36** |

- **36 mã nền `t14_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên
  `SPEC_AUDIO_CLIP_TAP14.json` (VI/EN/JA): 36/36/36, khác biệt 0.
- ⇒ **36 nền này dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ.
- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP14.md`, đối chiếu `SPEC_AUDIO_CLIP_TAP14.json`):
  - **TK1** (16 năm hy sinh) — 9 nền
  - **TK2** (Gaslighting) — 6 nền
  - **TK3** (Cuộc chiến pháp lý) — 9 nền
  - **TK4** (Rạng sáng 5/11/1989) — 6 nền
  - **TK5** (Lời khai của con gái) — 6 nền
  - **TK6** (Bẫy đóng vai nạn nhân) — 7 nền

## 2. Vì sao phải sinh thuần (text-to-image)

- Bộ nền 16:9 gốc của Tập 14 (`assets/bg/t14_*.png`) **không còn trên ổ đĩa**
  (`assets/bg/` không có file `t14_*`; `assets/bg/_raw/` cũng không có).
- ⇒ **36 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc
  `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16
  khi có ảnh tham chiếu (H26).
- **Đường dự phòng 0 credit (crop 9:16 từ ảnh 16:9 gốc) KHÔNG dùng được cho Tập 14** vì không có
  ảnh gốc — đây là khác biệt so với Tập 03/04 (có `assets/bg/_raw/t3_*`, `t4_*`).
- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap14.json` (147 prompt của bộ nền Tập 14) — 36/36 có mô tả.

## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)

| Tầng | Nội dung |
|---|---|
| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · David Fincher × truyện tranh tội phạm cũ |
| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |
| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng lưng** (V5) |
| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |

**Rà từ khoá gây chữ (§6.1) trước khi sinh** — đã gỡ khỏi prompt mọi vật mang chữ, chuyển sang bề mặt
trống + mệnh đề `completely blank and unmarked with no writing at all`:

| Nền | Gỡ gốc | Thay bằng |
|---|---|---|
| `tk14_c04_betty_teaching_kindergarten_classroom` | slate chalkboard | worn empty slate board |
| `tk14_early_struggles_sewing_machine` | lesson-plan sheets | plain blank folded paper sheets |
| `tk14_c03_young_dan_med_books_studying` | open notebook with blank pages | closed plain notebook |
| `tk14_cornell_harvard_diplomas` | framed academic diplomas | framed display panels, plain empty faces |
| `tk14_crested_stationery_threatening_letters` | legal letters + gold crest band | official envelopes + plain foil band, no crest |
| `tk14_legal_brief_restraining_orders` | court documents, restraining-order papers | plain bound folders + folded blank papers |
| `tk14_fine_deduction_ledger` | accounting ledger, bank slips | open account book (empty columns), blank slips |
| `tk14_b5_leather_bound_journal_fountain_pen` | journal | leather-bound notebook |
| `tk14_b4_police_station_lobby_glass_counter` | signage area | wall panels |
| `tk14_surrender_police_headquarters` | signs | plain facade |
| `tk14_luxury_sedans_driveway` | licence plates | plain front plates |
| `tk14_eroding_confidence_mirror` | unlabelled bottles | plain bottles |

## 4. Hậu kỳ (giống Tập 08–13)

1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**
2. Giảm saturation 35 % · tăng contrast 15 %
3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 ·
   **vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)

## 5. Số đo thật — 36/36 ảnh

Đo lại trên **toàn bộ 36 ảnh đã hậu kỳ** bằng `.work/_tk_measure_t14.py` (GRAYSCALE L, vùng chữ
an toàn TikTok x 120–780):

| Chỉ số | Kết quả | Ngưỡng | Đạt |
|---|---:|---:|---:|
| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **36/36** |
| hook mean (y 270–730) | 9,9 – 58,0 (TB 42,1) | ≤ 58 | **36/36** |
| sub mean (y 996–1254) | 2,9 – 71,1 (TB 44,7) | ≤ 72 | **36/36** |
| vệt ngang **trong vùng chữ** | 0,00 – 0,68 | ≤ 0,70 | **36/36** |

### 5.1 Bảng đo chi tiết 36 nền

| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |
|---|---:|---:|---:|---:|
| `tk14_b1_san_diego_coastal_fog_morning` | 55,5 | 34,5 | 0,00 | 1,00 (784) |
| `tk14_b1_solitary_figure_coastal_cliff` | 36,3 | 66,0 | 0,00 | 0,74 (924) |
| `tk14_b2_cardboard_moving_boxes_empty_room` | 23,6 | 66,6 | 0,00 | 0,38 (1331) |
| `tk14_b3_shattered_hourglass_flowing_sand` | 45,4 | 43,8 | 0,63 | 0,62 (877) |
| `tk14_b4_bank_of_tv_news_cameras_tripods` | 48,3 | 53,6 | 0,43 | 0,42 (1242) |
| `tk14_b4_handprint_fogged_prison_glass` | 56,4 | 56,6 | 0,68 | 0,82 (789) |
| `tk14_b4_oak_witness_box_empty_microphone` | 46,2 | 47,7 | 0,57 | 0,98 (932) |
| `tk14_b4_police_station_lobby_glass_counter` | 40,4 | 44,0 | 0,56 | 0,55 (815) |
| `tk14_b5_leather_bound_journal_fountain_pen` | 38,4 | 69,6 | 0,24 | 0,80 (804) |
| `tk14_b5_stone_bench_blooming_cliff_garden` | 57,6 | 53,2 | 0,60 | 0,60 (905) |
| `tk14_bar_association_president_office` | 35,0 | 14,0 | 0,15 | 0,38 (984) |
| `tk14_boiling_rage_darkened_room` | 47,5 | 13,1 | 0,32 | 0,42 (840) |
| `tk14_c03_young_dan_med_books_studying` | 58,0 | 44,8 | 0,64 | 0,59 (1030) |
| `tk14_c04_betty_teaching_kindergarten_classroom` | 52,9 | 45,0 | 0,53 | 0,42 (991) |
| `tk14_coercive_control_invisible_cage` | 53,0 | 27,9 | 0,08 | 0,08 (1424) |
| `tk14_cornell_harvard_diplomas` | 26,4 | 71,1 | 0,40 | 0,50 (918) |
| `tk14_crested_stationery_threatening_letters` | 24,3 | 66,3 | 0,00 | 0,82 (868) |
| `tk14_daughter_kim_witness_stand` | 21,8 | 39,4 | 0,30 | 0,47 (1354) |
| `tk14_early_struggles_sewing_machine` | 53,9 | 37,7 | 0,08 | 0,19 (922) |
| `tk14_eroding_confidence_mirror` | 55,0 | 35,0 | 0,25 | 0,27 (789) |
| `tk14_fine_deduction_ledger` | 56,0 | 24,5 | 0,68 | 0,54 (834) |
| `tk14_gaslighting_accusations_living_room` | 32,0 | 49,8 | 0,10 | 0,10 (576) |
| `tk14_gaslighting_whispers_corridor` | 54,5 | 33,8 | 0,05 | 0,22 (806) |
| `tk14_lajolla_coastal_twilight` | 55,0 | 38,5 | 0,00 | 0,58 (909) |
| `tk14_legal_brief_restraining_orders` | 27,0 | 30,0 | 0,58 | 0,56 (842) |
| `tk14_luxury_sedans_driveway` | 56,6 | 38,4 | 0,02 | 0,37 (836) |
| `tk14_san_diego_bar_association_gala` | 38,0 | 54,5 | 0,38 | 0,33 (922) |
| `tk14_silent_dinner_table_suspicion` | 9,9 | 45,7 | 0,49 | 0,09 (806) |
| `tk14_stolen_key_unlocked_door` | 32,3 | 29,2 | 0,23 | 0,21 (1043) |
| `tk14_surrender_police_headquarters` | 57,4 | 61,5 | 0,51 | 0,34 (1454) |
| `tk14_temporary_rental_isolation` | 25,4 | 58,2 | 0,05 | 0,09 (943) |
| `tk14_toxic_ties_severed_chain` | 19,8 | 71,1 | 0,50 | 0,52 (927) |
| `tk14_tupperware_avon_sales_struggle` | 40,5 | 51,8 | 0,18 | 0,13 (874) |
| `tk14_unanswered_rotary_phone` | 48,5 | 41,2 | 0,41 | 0,22 (989) |
| `tk14_vulnerable_narcissist_mask` | 36,5 | 47,6 | 0,43 | 0,54 (856) |
| `tk14_young_secretary_reception_desk` | 49,5 | 2,9 | 0,22 | 0,52 (945) |

### 5.2 Quan sát kỹ thuật để anh QC đối chiếu (KHÔNG phải kết luận đạt/không đạt)

Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có
dải sáng nằm ngoài vùng đặt chữ:

| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |
|---|---:|---:|---|
| `tk14_b1_san_diego_coastal_fog_morning` | 1,00 | 784 | Dải sáng ngang ở vùng đường chân trời (nằm **dưới** vùng hook, **trên** vùng sub) |
| `tk14_b4_oak_witness_box_empty_microphone` | 0,98 | 932 | Vệt sáng ngang trên mặt bục gỗ, dưới vùng hook |
| `tk14_b4_handprint_fogged_prison_glass` | 0,82 | 789 | Vệt sáng ở mặt kính sương mờ |
| `tk14_crested_stationery_threatening_letters` | 0,82 | 868 | Vệt sáng trên mặt phong bì |
| `tk14_b5_leather_bound_journal_fountain_pen` | 0,80 | 804 | Vệt sáng trên bìa da sổ |
| `tk14_b1_solitary_figure_coastal_cliff` | 0,74 | 924 | Vệt sáng nhẹ ở vách đá |

⇒ Cả 6 vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ không ảnh hưởng
vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang lạ) là **việc anh QC
quyết định**, em chỉ ghi số đo và vị trí.

**Soi bằng mắt (bản sáng 2,0×) trên 12 nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã bàn giao
(`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`):

| Nền | Quan sát ở bản sáng 2,0× |
|---|---|
| `tk14_c04_betty_teaching_kindergarten_classroom` | Bảng trên tường trống, không thấy chữ; giấy trên bàn là các nét vẽ hình thang |
| `tk14_cornell_harvard_diplomas` | 2 khung tranh **mặt trống trắng**, không chữ; tờ giấy trên bàn có các nét vẽ gợi dòng nhưng không đọc thành chữ |
| `tk14_b4_police_station_lobby_glass_counter` | Quầy kính trống, tường trơn, không biển chữ |
| `tk14_surrender_police_headquarters` | Mặt tiền dốc sáng trơn, không chữ |
| `tk14_eroding_confidence_mirror` | Lọ chai trơn, không nhãn; gương không phản chiếu chữ |
| `tk14_b5_leather_bound_journal_fountain_pen` | Bìa da sổ trống; lá nền bên cạnh là mảng màu xanh lá, không ký tự |
| `tk14_crested_stationery_threatening_letters` | Phong bì trắng + dải vàng **trơn**, không có huy hiệu hay chữ |
| `tk14_legal_brief_restraining_orders` | Xấp giấy trắng, không có dòng chữ đọc được |
| `tk14_fine_deduction_ledger` | Sổ mở chỉ có **đường kẻ ngang** (dòng kẻ sổ), không có ký tự |
| `tk14_c03_young_dan_med_books_studying` | Sách mở chỉ có đường kẻ ngang, không có ký tự |
| `tk14_b4_oak_witness_box_empty_microphone` | Bục gỗ trống, micro không có nhãn |
| `tk14_daughter_kim_witness_stand` | Ghế và bục gỗ trống, không chữ |

**Người trong ảnh:** trên contact sheet 36 (bản sáng 2,0×) và 3 bảng zoom, **toàn bộ nhân vật đều chỉ hiện
dạng bóng lưng** — không quan sát thấy khuôn mặt hay mắt lộ rõ ở 36 ảnh này.

### 5.3 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc | **36/36** |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t14/` · 36 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk14_*.png` — 36 file 1080×1920 |
| Dòng `provenance.json` | **36** dòng `assets/bg/tk14_*.png` (**36/36 có `prompt`**, 36/36 có `kich_thuoc_goc`) |
| Backup | `.work/_cu/tk14_img_20261208_1721/` · `.work/_cu/tk14_provenance_20261208_1721/` |

## 6. Ghi chú về allowance MiniMax (đã tự khỏi)

Trong lúc sinh, MiniMax trả **402** nhiều vòng: *"image generation needs at least 100 credits, or the
equivalent plan allowance, available before it starts"*. Allowance xả theo **burst** — quan sát được:
burst 07:31 (**6 ảnh**) → 402 khoảng 5 giờ → burst 12:17 (**16 ảnh**) → 402 khoảng 5 giờ → burst
~17:00 (**14 ảnh còn lại, xong lúc 17:07**).

- Script `_tk_gen_bg_t14.py` có **batch thích ứng**: gặp 402 tự hạ batch 4 → 2 → 1 để dùng hết credit dư,
  và **tự phục hồi về 4** ngay khi allowance mở ⇒ mỗi burst dùng được tối đa credit.
- Vòng nền chạy ở **tiến trình tách rời** (`Start-Process`, PID 20372, log `.work/_tk_gen_t14_loop.log`),
  tự dò lại mỗi 4 phút, và **tự dừng khi đủ 36** (`=== DA DU 36/36 nen ===` lúc 17:07).
- **Đường thay thế đã probe và BÁO LOẠI — Cloudflare Workers AI FLUX** (probe 15:20, 6 model):

| Model | Kết quả |
|---|---|
| `@cf/black-forest-labs/flux-1-schnell` | HTTP 400 — *Additional or unevaluated properties '/width, /height' not allowed* |
| `flux-1-dev` · `flux-1.1-pro` · `flux-2-klein-4B/8B/9B` | HTTP 400 — *No route for that URI* (model không tồn tại trên account này) |

⇒ Cloudflare FLUX **từ chối tham số width/height** ⇒ không sinh được 9:16 (chỉ text2img 1024×1024).
**MiniMax là engine duy nhất cho nền dọc 9:16** — đúng quy ước kênh.

## 7. File bàn giao

Thư mục `02_SAN_XUAT/TIKTOK/Tap14/QC_NEN_9x16/`:

| File | Nội dung |
|---|---|
| `tk14_<ten>.png` × **36** | 36 nền dọc 1080×1920 — bản bàn giao để anh QC |
| `Contact_sheet_36.png` | montage 36 ô (ô 384 px) — bản gốc |
| `Contact_sheet_36_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `Zoom_1of3_tren_bright.png` | 12 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |
| `Zoom_vung_giua_bright.png` | cùng 12 nền — cắt vùng giữa, sáng 2,0× |
| `Zoom_1of3_duoi_bright.png` | cùng 12 nền — cắt 1/3 dưới, sáng 2,0× |
| `DANH_SACH_NEN_TAP14.md` | danh sách 36 nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |

| File | Nội dung |
|---|---|
| `assets/bg/tk14_<ten>.png` | 36 nền dọc 1080×1920 — file dùng lúc dựng video |
| `.work/_tk_src_t14.py` | 36 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t14.py` | script sinh MiniMax (batch thích ứng) |
| `.work/_tk_postprocess_t14.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t14.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk_gen_t14_watchdog.py` | start/status tiến trình sinh tách rời |
| `.work/_tk_measure_t14.py` | đo lại 36 ảnh (hook / sub / vệt ngang) |
| `.work/_tk_text_zoom_t14.py` | dựng 3 bảng zoom soi chữ (12 nền rủi ro) |
| `.work/_tk14_desc_36.json` | 36 mô tả cảnh gốc (VI) kèm act + mã câu |

## 8. Việc còn lại

1. **Anh QC 36 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng kiểm tra.
2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ anh
   duyệt trước.
3. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit
   tài liệu + script.
