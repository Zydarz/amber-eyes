# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 14 (TikTok) — BETTY BRODERICK

*Ngày: 08/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái tại lúc viết: **6/36 ảnh đã sinh xong** · 30 ảnh còn lại đang chờ allowance MiniMax*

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
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thời**: mean hook ≤ 58 · mean sub ≤ 72 ·
   **không dòng nào > 70 % pixel vượt ngưỡng sáng 120** (đo bằng GRAYSCALE L)

## 5. Số đo thật

### 5.1 Ảnh đã sinh (22/36)

Đo trên **22 ảnh đã hậu kỳ** (đo bằng GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):

| Nền | Kích thước gốc → chuẩn | hook mean | sub mean | vệt ngang |
|---|---|---:|---:|---:|
| `tk14_c03_young_dan_med_books_studying` | 1536×2720 → 1080×1920 | 58,0 | 44,8 | 0,64 |
| `tk14_c04_betty_teaching_kindergarten_classroom` | 1536×2720 → 1080×1920 | 52,9 | 45,0 | 0,53 |
| `tk14_cornell_harvard_diplomas` | 1536×2720 → 1080×1920 | 26,4 | 71,1 | 0,40 |
| `tk14_early_struggles_sewing_machine` | 1536×2720 → 1080×1920 | 53,9 | 37,7 | 0,08 |
| `tk14_luxury_sedans_driveway` | 1536×2720 → 1080×1920 | 56,6 | 38,4 | 0,02 |
| `tk14_tupperware_avon_sales_struggle` | 1536×2720 → 1080×1920 | 40,5 | 51,8 | 0,18 |
| `tk14_b1_san_diego_coastal_fog_morning` | 1536×2720 → 1080×1920 | 55,5 | 34,5 | 0,00 |
| `tk14_b3_shattered_hourglass_flowing_sand` | 1536×2720 → 1080×1920 | 45,4 | 43,8 | 0,63 |
| `tk14_bar_association_president_office` | 1536×2720 → 1080×1920 | 35,0 | 14,0 | 0,15 |
| `tk14_boiling_rage_darkened_room` | 1536×2720 → 1080×1920 | 47,5 | 13,1 | 0,32 |
| `tk14_coercive_control_invisible_cage` | 1536×2720 → 1080×1920 | 53,0 | 27,9 | 0,08 |
| `tk14_crested_stationery_threatening_letters` | 1536×2720 → 1080×1920 | 24,3 | 66,3 | 0,00 |
| `tk14_fine_deduction_ledger` | 1536×2720 → 1080×1920 | 56,0 | 24,5 | 0,68 |
| `tk14_gaslighting_accusations_living_room` | 1536×2720 → 1080×1920 | 32,0 | 49,8 | 0,10 |
| `tk14_gaslighting_whispers_corridor` | 1536×2720 → 1080×1920 | 54,5 | 33,8 | 0,05 |
| `tk14_legal_brief_restraining_orders` | 1536×2720 → 1080×1920 | 27,0 | 30,0 | 0,58 |
| `tk14_san_diego_bar_association_gala` | 1536×2720 → 1080×1920 | 38,0 | 54,5 | 0,38 |
| `tk14_silent_dinner_table_suspicion` | 1536×2720 → 1080×1920 | 9,9 | 45,7 | 0,49 |
| `tk14_temporary_rental_isolation` | 1536×2720 → 1080×1920 | 25,4 | 58,2 | 0,05 |
| `tk14_unanswered_rotary_phone` | 1536×2720 → 1080×1920 | 48,5 | 41,2 | 0,41 |
| `tk14_vulnerable_narcissist_mask` | 1536×2720 → 1080×1920 | 36,5 | 47,6 | 0,43 |
| `tk14_young_secretary_reception_desk` | 1536×2720 → 1080×1920 | 49,5 | 2,9 | 0,22 |

- Kích thước đúng **22/22** · ngưỡng vùng chữ đạt **22/22** · vệt ngang vượt ngưỡng **0**
- Đo thêm trên ảnh gốc (trước hậu kỳ): **0 ảnh** có dòng sáng ngang (> 55 % pixel > 140)

**Quan sát kỹ thuật để anh QC đối chiếu** (không phải kết luận đạt/không đạt):
- `tk14_early_struggles_sewing_machine`: có 2 đường ngang sáng nhạt ở khoảng 8 % và 17 % chiều cao
  (đo bằng mắt trên contact sheet; ngưỡng máy 55 % pixel > 140 **không** bắt ⇒ nằm dưới ngưỡng đo).
- `tk14_cornell_harvard_diplomas`: có 2 vệt sáng chéo kiểu luồng sáng bên trong khung tranh — là hiệu
  ứng ánh sáng trong cảnh, không phải dải ngang.
- Cả 22 ảnh: người trong ảnh **chỉ hiện dạng bóng lưng**, không lộ mặt/mắt.

### 5.2 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc | **22/36** (14 đang chờ allowance) |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t14/` · 22 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk14_*.png` — 22 file 1080×1920 |
| Dòng `provenance.json` | **22** dòng `assets/bg/tk14_*.png` (**22/22 có `prompt`**) |
| Backup | `.work/_cu/tk14_img_20261208_1317/` · `.work/_cu/tk14_provenance_20261208_1317/` |

## 6. Blocker: MiniMax hết allowance (402)

**Trạng thái 13:17: 54 lần gọi MiniMax (07:10 → 13:17) — 22 ảnh thành công, 40 lần bị 402.**
Allowance xả theo **burst**: lô 16 ảnh (12:17 → 12:38, 4 lô × 4) thành công rồi lại 402.
Thông điệp đổi dạng theo thời gian — đều chỉ ra cùng một nguyên nhân:

> *(lúc đầu)* *the plan allowance cannot cover this image generation and **credit auto-consumption is turned
> off** on this account; tell the user to **turn on credit auto-consumption in Settings > Usage & model >
> Credits**, or wait for the plan allowance to reset; **at least 100 credits of balance** are required… free
> check-in credits normally cannot be used for image or video generation… this generation is paid from
> **purchased credits**.*

> *(sau đó)* *image generation needs **at least 100 credits**, or the equivalent plan allowance, available
> before it starts (1 paid image). This amount is **reserved in advance** so the finished images can be paid
> for…*

**Đặc điểm allowance MiniMax (đo từ receipt Tập 13):** credit xả theo **burst** — lô 4 ảnh thành công
rồi `402` ngay lô kế tiếp (Tập 13: vòng `c_r08` được 5 lô × 4 = **20 ảnh**, lô thứ 6 hỏng).

**Cách gỡ:**
1. **Settings → Usage & model → Credits → bật credit auto-consumption** (phải là **credit đã mua**
   ≥ 100 — credit check-in miễn phí **không** dùng được cho sinh ảnh), **hoặc**
2. Chờ allowance reset.

> **Cập nhật 13:17:** allowance **đã tự mở lại** lúc 12:17 và sinh được 16 ảnh liên tiếp (4 lô × 4),
> rồi lại cạn. ⇒ **Không cần thao tác thủ công nếu chờ được** — vòng lặp tự bắt được mỗi khi
> allowance mở. Việc bật credit auto-consumption vẫn giúp chạy liên tục hơn (không phải chờ burst).

Script `_tk_gen_bg_t14.py` đã có **batch thích ứng**: gặp `402` sẽ **tự giảm batch** (4 → 2 → 1) để dùng
hết credit dư, rồi tự dò lại mỗi 4 phút ⇒ credit mở là chạy tiếp ngay, không cần làm gì thêm.
Đã thử batch 4 / 2 / 1 — cả 3 mức đều bị từ chối khi allowance cạn ⇒ xác nhận nguyên nhân là
allowance, không phải lỗi kỹ thuật hay lỗi prompt.

## 7. Cách chạy nốt (sẵn sàng, không cần viết lại)

```powershell
cd D:\TEST\Gax\amber-eyes
py -3 .work\_tk_gen_bg_t14.py 4 240 r3    # sinh nốt, tự dò lại khi hết allowance
py -3 .work\_tk_postprocess_t14.py         # -> assets/bg/tk14_*.png 1080x1920 + provenance.json
py -3 .work\_tk_deliver_t14.py             # -> 02_SAN_XUAT/TIKTOK/Tap14/QC_NEN_9x16/
```

Script tự bỏ qua ảnh đã có ⇒ **chạy lại được, không mất gì**.

## 8. File bàn giao (khi đủ 36)

| File | Nội dung |
|---|---|
| `assets/bg/tk14_<ten>.png` | 36 nền dọc 1080×1920 — file dùng lúc dựng video |
| `02_SAN_XUAT/TIKTOK/Tap14/QC_NEN_9x16/tk14_<ten>.png` | bản bàn giao để anh QC |
| `…/QC_NEN_9x16/Contact_sheet_36.png` | montage bản gốc (ô 384 px) |
| `…/QC_NEN_9x16/Contact_sheet_36_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `…/QC_NEN_9x16/DANH_SACH_NEN_TAP14.md` | danh sách 36 nền theo clip + đối chiếu nguồn |
| `.work/_tk_src_t14.py` | 36 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t14.py` | script sinh MiniMax (batch thích ứng) |
| `.work/_tk_postprocess_t14.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t14.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk14_desc_36.json` | 36 mô tả cảnh gốc (VI) kèm act + mã câu |

## 9. Việc còn lại

1. **Bật credit auto-consumption** (Settings → Usage & model → Credits) để sinh nốt 30 nền — hoặc
   chờ allowance reset.
2. Chạy 3 lệnh ở mục 7.
3. **Anh QC 36 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt.
4. Không commit media (L10): ảnh `assets/bg/` bị `.gitignore` loại — chỉ commit tài liệu + script.
