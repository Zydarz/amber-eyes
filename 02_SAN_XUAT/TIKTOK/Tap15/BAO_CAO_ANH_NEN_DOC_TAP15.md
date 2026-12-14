# BAO CAO ANH NEN DOC 9:16 · TAP 15 (TikTok) — JODI ARIAS · BPD & JEALOUS RAGE

*Ngày: 09/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái: **36/36 ảnh đã sinh + hậu kỳ + bàn giao** — đủ bộ nền dọc cho 6 clip (lịch sử allowance MiniMax: §6).*

> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, không có phân loại
> H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và báo cáo
> những gì đo được.

---

## 1. Kịch bản đã đọc — nguồn sự thật

| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |
|---|---|---:|---:|
| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap15/KE_HOACH_CLIP_TAP15.md` | 51 | **36** |
| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap15_EN/KE_HOACH_CLIP_TAP15_EN.md` | 51 | **36** |
| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap15_JA/KE_HOACH_CLIP_TAP15_JA.md` | 51 | **36** |

- **36 mã nền `t15_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên `SPEC_AUDIO_CLIP_TAP15.json` (VI/EN/JA): 36/36/36, khác biệt 0.
- ⇒ **36 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ (hiện đã sinh 36/36).
- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP15.md`, đối chiếu `SPEC_AUDIO_CLIP_TAP15.json`):

  | Clip | Chủ đề | Số nền |
  |---|---|---:|
  | **TK1** | Bi an chiec may giat & du lieu ky thuat so | 7 |
  | **TK2** | Ba can xang xuyen sa mac & bay ngoai pham | 8 |
  | **TK3** | Hieu ung Hao quang & Bystander Guilt | 8 |
  | **TK4** | Roi loan ranh gioi (BPD) & con cuong noi bi ruong bo | 8 |
  | **TK5** | Ba lan doi loi khai & tro ao thuat phong tham van | 8 |
  | **TK6** | Mat na sup do & tu thuong hai benh ly | 5 |

## 2. Vì sao phải sinh thuần (text-to-image)

- Bộ nền 16:9 gốc của Tập 15 (`assets/bg/t15_*.png`) **không còn trên ổ đĩa** (`assets/bg/` không có file `t15_*`; `assets/bg/_raw/` cũng không có).
- ⇒ **36 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 khi có ảnh tham chiếu (H26).
- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap15.json` (150 prompt EN của bộ nền Tập 15) — 36/36 có mô tả; bản dịch/nhóm lại sang khung dọc nằm ở `.work/_tk_src_t15.py` (nguồn sự thật cho prompt).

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
| `tk15_jodi_arias_a2_10_bpd` | pin-board + route maps có chữ | thẻ trắng + bản đồ không tên địa danh |
| `tk15_jodi_arias_a2_11_abandonment` | wall map có tên đường | bản đồ chỉ còn đường nét không chữ |
| `tk15_b41_jodi_arias_a2_11_abandonment` | wall map có tên đường | bản đồ chỉ còn đường nét không chữ |
| `tk15_cancun_plane_tickets_unopened_mail` | airline envelopes + itinerary brochures | phong bì kín + tờ giấy gấp trống |
| `tk15_jodi_arias_a3_03_arizona` | legal paperwork + handwritten notes | bìa folder trống + giấy gấp trắng |
| `tk15_b63_cognitive_dissonance_scriptu` | religious scripture books | sách bìa vải trống, không ký tự |
| `tk15_jodi_arias_a2_03_mirror` | ảnh phục hồi có nhãn | phong hình trống + cuộn film không nhãn |
| `tk15_b62_jodi_arias_a2_02_photographs` | memory card có số | thẻ nhớ trơn, không chữ |
| `tk15_b25_darryl_brewer_garage_gas_can` | chai nhuộm có nhãn | chai trơn không nhãn |
| `tk15_jodi_arias_a4_12_desert` | news vans có logo | xe tin tức trơn, không logo |
| `tk15_b18_jodi_arias_a4_09_interrogati` | cửa + biển số phòng | cửa thép trơn, không biển |
| `tk15_b17_interstate_highway_gas_stop_` | biển đường xa | không biển, chỉ đường trống |

## 4. Hậu kỳ (giống Tập 08–14)

1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**
2. Giảm saturation 35 % · tăng contrast 15 %
3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · **vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)

## 5. Số đo thật — 36/36 ảnh

Đo lại trên **toàn bộ 36 ảnh đã hậu kỳ** bằng `.work/_tk_measure_t15.py` (GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):

| Chỉ số | Kết quả | Ngưỡng | Đạt |
|---|---:|---:|---:|
| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **36/36** |
| hook mean (y 270–730) | 6.2 – 57.6 (TB 40.7) | ≤ 58 | **36/36** |
| sub mean (y 996–1254) | 20.3 – 71.8 (TB 49.3) | ≤ 72 | **36/36** |
| vệt ngang **trong vùng chữ** | 0.00 – 0.70 | ≤ 0,70 | **36/36** |

### 5.1 Bảng đo chi tiết 36 nền

| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |
|---|---:|---:|---:|---:|
| `tk15_b03_washing_machine_running_dark` | 52.5 | 27.8 | 0.00 | 0.40 (203) |
| `tk15_b10_two_guilt_polarities_scales` | 47.5 | 63.8 | 0.70 | 0.45 (1071) |
| `tk15_b17_interstate_highway_gas_stop_` | 41.1 | 65.7 | 0.28 | 0.35 (858) |
| `tk15_b18_jodi_arias_a4_09_interrogati` | 57.2 | 28.0 | 0.00 | 0.59 (1473) |
| `tk15_b25_darryl_brewer_garage_gas_can` | 18.9 | 60.6 | 0.65 | 0.72 (885) |
| `tk15_b26_darryl_brewer_garage_gas_can` | 14.3 | 67.5 | 0.08 | 0.66 (1372) |
| `tk15_b30_jodi_arias_a4_09_interrogati` | 40.8 | 51.4 | 0.49 | 0.52 (1429) |
| `tk15_b41_jodi_arias_a2_11_abandonment` | 53.6 | 69.2 | 0.30 | 0.61 (831) |
| `tk15_b54_jodi_arias_a5_08_arizona` | 56.4 | 37.7 | 0.00 | 1.00 (845) |
| `tk15_b62_jodi_arias_a2_02_photographs` | 24.7 | 68.5 | 0.58 | 0.78 (795) |
| `tk15_b63_cognitive_dissonance_scriptu` | 25.3 | 71.8 | 0.34 | 0.30 (757) |
| `tk15_b66_slashed_car_tires_curbside` | 55.3 | 20.3 | 0.33 | 0.23 (936) |
| `tk15_b67_borderline_splitting_black_w` | 57.1 | 57.6 | 0.32 | 0.48 (919) |
| `tk15_bystander_guilt_whispers_livingroom` | 37.5 | 24.3 | 0.09 | 0.13 (986) |
| `tk15_cancun_plane_tickets_unopened_mail` | 57.0 | 41.0 | 0.50 | 0.74 (919) |
| `tk15_darryl_brewer_garage_gas_cans` | 51.7 | 61.5 | 0.56 | 0.71 (875) |
| `tk15_interstate_highway_gas_stop_midnight` | 41.4 | 21.3 | 0.08 | 0.10 (895) |
| `tk15_jodi_arias_a1_07_interrogation` | 36.3 | 23.9 | 0.26 | 0.23 (599) |
| `tk15_jodi_arias_a1_08_mesa` | 40.4 | 71.3 | 0.62 | 0.54 (1077) |
| `tk15_jodi_arias_a1_09_arizona` | 48.8 | 50.1 | 0.43 | 0.40 (1067) |
| `tk15_jodi_arias_a1_11_camera` | 49.3 | 28.1 | 0.22 | 0.22 (187) |
| `tk15_jodi_arias_a2_03_mirror` | 24.3 | 65.2 | 0.00 | 0.73 (924) |
| `tk15_jodi_arias_a2_04_interrogation` | 32.3 | 69.3 | 0.42 | 0.39 (1348) |
| `tk15_jodi_arias_a2_05_mesa` | 19.2 | 68.0 | 0.59 | 0.45 (839) |
| `tk15_jodi_arias_a2_07_desert` | 52.6 | 65.2 | 0.65 | 0.39 (1023) |
| `tk15_jodi_arias_a2_10_bpd` | 34.7 | 45.0 | 0.44 | 0.53 (1336) |
| `tk15_jodi_arias_a2_11_abandonment` | 53.7 | 32.6 | 0.03 | 0.59 (819) |
| `tk15_jodi_arias_a3_03_arizona` | 13.1 | 67.2 | 0.50 | 0.38 (1074) |
| `tk15_jodi_arias_a3_04_desert` | 56.1 | 43.6 | 0.05 | 0.66 (813) |
| `tk15_jodi_arias_a3_06_gascan` | 30.3 | 37.6 | 0.58 | 0.78 (1400) |
| `tk15_jodi_arias_a3_07_bpd` | 6.2 | 22.3 | 0.18 | 0.46 (790) |
| `tk15_jodi_arias_a3_08_abandonment` | 53.8 | 69.3 | 0.49 | 0.70 (844) |
| `tk15_jodi_arias_a4_10_mesa` | 37.2 | 24.2 | 0.70 | 0.48 (834) |
| `tk15_jodi_arias_a4_12_desert` | 52.9 | 64.3 | 0.51 | 0.42 (961) |
| `tk15_slashed_car_tires_curbside` | 33.4 | 37.3 | 0.19 | 0.11 (921) |
| `tk15_trauma_bonding_push_pull_tangle` | 57.6 | 52.0 | 0.49 | 0.39 (924) |

### 5.2 Quan sát kỹ thuật để anh QC đối chiếu (KHÔNG phải kết luận đạt/không đạt)

Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có
dải sáng nằm ngoài vùng đặt chữ:

| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |
|---|---:|---:|---|
| `tk15_b25_darryl_brewer_garage_gas_can` | 0.72 | 885 | — cần anh soi ở bản sáng 2,0× |
| `tk15_b54_jodi_arias_a5_08_arizona` | 1.00 | 845 | Dải sáng ngang ở đường chân trời bình minh (phía **trên** vùng hook) |
| `tk15_b62_jodi_arias_a2_02_photographs` | 0.78 | 795 | — cần anh soi ở bản sáng 2,0× |
| `tk15_cancun_plane_tickets_unopened_mail` | 0.74 | 919 | — cần anh soi ở bản sáng 2,0× |
| `tk15_darryl_brewer_garage_gas_cans` | 0.71 | 875 | — cần anh soi ở bản sáng 2,0× |
| `tk15_jodi_arias_a2_03_mirror` | 0.73 | 924 | — cần anh soi ở bản sáng 2,0× |
| `tk15_jodi_arias_a3_06_gascan` | 0.78 | 1400 | — cần anh soi ở bản sáng 2,0× |

⇒ Các vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ không ảnh hưởng
vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang lạ) là **việc anh QC
quyết định**, em chỉ ghi số đo và vị trí.

**Soi bằng mắt (bản sáng 2,0×) trên 12 nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã bàn giao
(`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`; lần này chỉ có 12/12 nền vì 0 nền rủi ro chưa sinh):

| Nền | Bề mặt cần soi |
|---|---|
| `tk15_b17_interstate_highway_gas_stop_` | biển đường xa + mặt nạ |
| `tk15_b18_jodi_arias_a4_09_interrogati` | cửa thép + song chấn |
| `tk15_b25_darryl_brewer_garage_gas_can` | chai nhuộm + màn hình điện thoại + can xăng |
| `tk15_b41_jodi_arias_a2_11_abandonment` | bản đồ tường + bàn làm việc |
| `tk15_b62_jodi_arias_a2_02_photographs` | thẻ nhớ + màn hình điện thoại |
| `tk15_b63_cognitive_dissonance_scriptu` | bìa + gáy sách + máy ghi âm |
| `tk15_cancun_plane_tickets_unopened_mail` | phong bì du lịch + tờ giấy + màn hình điện thoại |
| `tk15_jodi_arias_a2_03_mirror` | phong hình chung + cuộn film + phong hình chứng cứ |
| `tk15_jodi_arias_a2_10_bpd` | thẻ giấy trên bảng cork + bản đồ |
| `tk15_jodi_arias_a2_11_abandonment` | bản đồ tường lớn |
| `tk15_jodi_arias_a3_03_arizona` | folder + giấy trên bàn thẩm vấn |
| `tk15_jodi_arias_a4_12_desert` | thân xe tin tức + cột đá |

### 5.2b Ba vùng em soi thêm — bằng chứng để anh quyết định (KHÔNG phải kết luận)

Em soi thêm 3 vùng nghi ngờ và cắt lưu vào thư mục QC. **Em không kết luận vi phạm, không xoá, không sửa prompt, không sinh lại** — anh soi rồi quyết định:

| Nền | Vùng | Cái em quan sát được | File bằng chứng |
|---|---|---|---|
| `tk15_jodi_arias_a2_04_interrogation` | khung tranh treo trên tường, x ≈ 550–770, y ≈ 410–600 | **Khung ảnh gia đình có vẽ rõ hai khuôn mặt nhìn thẳng** (người nữ + người nam, kiểu chân dung) — vùng em quan sát có khuôn mặt, khác với phần còn lại của ảnh | `Zoom_khung_anh_tren_tuong_a204.png` |
| `tk15_jodi_arias_a1_09_arizona` | mép trái, x ≈ 0–40, y ≈ 700–900 | Một dải **vạch ngang đều tăm tắp dọc mép trái** (giống lá lam gạch / khe cửa sổ, cũng giống nét chữ nhỏ) — để anh soi xem là gì | `Zoom_mep_tra_a109.png` |
| `tk15_jodi_arias_a1_11_camera` | vùng sofa giữa khung | Người nữ ngồi giữa sofa **mặc áo sáng (màu kem/vàng nhạt)** — tông sáng lệch so với palette tro lạnh của cảnh; khuôn mặt em không soi được ở bản gốc | `Zoom_sofa_a111.png` |

**17 nền sinh ở đợt 2 (09/12 sáng)** — em cắt 5 vùng nghi ngờ, gộp trong `Zoom_vung_nghi_17_nen_moi_bright.jpg` (sáng 2,2×):

| Mã | Nền | Vùng | Cái em quan sát được |
|---|---|---|---|
| A | `tk15_b67_borderline_splitting_black_w` | bức tượng marble, x ≈ 300–520, y ≈ 480–900 | **Bức tượng có khuôn mặt vẽ rõ** (mống mắt, lông mày, sống mũi, miệng, cằm) — vùng em quan sát có mặt rõ; người đứng cạnh tượng thì là bóng lưng |
| B | `tk15_jodi_arias_a3_06_gascan` | cửa giữa khung, x ≈ 380–980, y ≈ 450–1150 | **Ba người đội mũ + một người cầm súng** đứng trong khung cửa; mặt tối không rõ, nhưng có **vũ khí** trong ảnh và nội dung lệch so với ý định “một bóng lưng trước gương” (H19) |
| C | `tk15_jodi_arias_a4_10_mesa` | toàn bộ 1/3 trên | **Không thấy chữ**; chỉ có vệt sáng dọc từ cửa sổ cao và một bóng người rất nhỏ ở giữa — em không thấy vấn đề gì ở vùng này |
| D | `tk15_slashed_car_tires_curbside` | người đứng ven đường, x ≈ 180–520, y ≈ 700–1300 | Người đứng **mặc áo khoác sáng (màu kem)** chứ không phải bóng lưng tối như các ảnh khác; mặt không thấy rõ (che mũ + bóng) |
| E | `tk15_trauma_bonding_push_pull_tangle` | sàn dưới, x ≈ 0–760, y ≈ 1150–1920 | **Mấy tờ giấy vương vãi trên sàn có nét gạch tay** (đọc như chữ viết tay ở mức nhỏ) + một chiếc chìa khóa và mảnh kính vỡ |
| F | `tk15_b63_cognitive_dissonance_scriptu` | bàn cạnh giường, x ≈ 300–700, y ≈ 480–780 | Sách bìa vải **trống, không ký tự** (đúng thiết kế); nhưng **máy ghi âm trông như đang lơ lửng** giữa không trung, không chạm mặt bàn — lệch bố cục, không phải lỗi chữ/mặt |
| G | `tk15_b10_two_guilt_polarities_scales` | sát đáy khung, y ≈ 1550–1920 | **Lá mùa vàng nâu ấm** ở sát đáy — tông ấm lệch palette tro lạnh của cảnh; nhân vật đội mũ là bóng lưng, không thấy mặt hay mắt; cân thang + lông vũ đúng ý đồ |

Lưu ý: em **không** tự kết luận vi phạm, không xoá ảnh, không sửa prompt, không sinh lại — anh soi rồi quyết định; nếu anh loại nền nào, báo em tên.

Các quan sát còn lại trên contact sheet 36 (bản sáng 2,0×): toàn bộ nhân vật hiện dạng bóng lưng, không thấy mắt; các vật mang chữ đã được mô tả bề mặt trống trong prompt (bảng cork, bản đồ, folder, sách, phong bì) hiện đúng như thiết kế — **việc đánh giá H26/H1/V5 là của anh**.

### 5.3 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc đã sinh | **36/36** (0 nền còn lại chưa sinh — xem §6) |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t15/` · 36 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk15_*.png` — 36 file 1080×1920 |
| Dòng `provenance.json` | **36** dòng `assets/bg/tk15_*.png` (**36/36 có `prompt`**, **36/36 có `kich_thuoc_goc`**) |

## 6. Allowance MiniMax — lịch sử nạp credit

MiniMax trả lỗi **402** khi hết plan allowance:

> *"image generation needs at least 100 credits, or the equivalent plan allowance, available before it starts (1 paid image). This amount is reserved in advance … credit auto-consumption is turned off on this account; tell the user to turn on credit auto-consumption in Settings > Usage & model > Credits, or wait for the plan allowance to reset"*

| Đợt | Giờ | Kết quả |
|---|---|---|
| 1 | 08/12 22:49–22:52 | sinh liên tục **17 ảnh**, rồi 402 |
| 2 | 09/12 07:19–07:22 | allowance mở lại → sinh tiếp **17 ảnh** (tổng 34), rồi 402 lần nữa |
| 3 | 09/12 12:06–12:07 | allowance mở lần nữa → sinh nốt **2 ảnh cuối** ⇒ **36/36** |

- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 4–15 phút, **không đổi engine** (đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số `width/height`, Kaggle KHÔNG dùng cho nền mới).
- Toàn bộ **36/36** nền trong bộ kế hoạch đã có ảnh; không còn nền nào thiếu.

## 7. File bàn giao

Thư mục `02_SAN_XUAT/TIKTOK/Tap15/QC_NEN_9x16/`:

| File | Nội dung |
|---|---|
| `tk15_<ten>.png` × **36** | 36 nền dọc 1080×1920 — bản bàn giao để anh QC |
| `Contact_sheet_36.png` | montage 36 ô (ô 384 px) — bản gốc |
| `Contact_sheet_36_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `Zoom_1of3_tren_bright.png` | 12 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |
| `Zoom_vung_giua_bright.png` | cùng 12 nền — cắt vùng giữa, sáng 2,0× |
| `Zoom_1of3_duoi_bright.png` | cùng 12 nền — cắt 1/3 dưới, sáng 2,0× |
| `Zoom_khung_anh_tren_tuong_a204.png` | soi thêm: khung ảnh trên tường của `tk15_jodi_arias_a2_04_interrogation` (sáng 3,5×) |
| `Zoom_mep_tra_a109.png` | soi thêm: mép trái `tk15_jodi_arias_a1_09_arizona` (sáng 2,2×) |
| `Zoom_sofa_a111.png` | soi thêm: vùng sofa `tk15_jodi_arias_a1_11_camera` (sáng 2,2×) |
| `Zoom_vung_nghi_17_nen_moi_bright.jpg` | 5 vùng nghi ngờ ở 17 nền sinh đợt 2 (sáng 2,2×) |
| `DANH_SACH_NEN_TAP15.md` | danh sách 36 nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |

| File | Nội dung |
|---|---|
| `assets/bg/tk15_<ten>.png` | 36 nền dọc 1080×1920 — file dùng lúc dựng video |
| `.work/_tk_src_t15.py` | 36 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t15.py` | script sinh MiniMax (batch thích ứng 402) |
| `.work/_tk_postprocess_t15.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t15.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk_measure_t15.py` | đo lại 36 ảnh (hook / sub / vệt ngang) |
| `.work/_tk_text_zoom_t15.py` | dựng 3 bảng zoom soi chữ (12 nền rủi ro) |
| `.work/_tk15_desc_36.json` | 36 mô tả cảnh gốc (VI) kèm act + mã câu + lời đọc |

## 8. Việc còn lại

1. **Anh QC 36 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng kiểm tra.
2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ anh
   duyệt trước.
3. Bộ nền đã đủ 36/36 — dựng video được ngay; nếu sau này cần sinh thêm nền cho tập khác thì dùng lại `.work/_tk_gen_bg_t15.py` (script bỏ qua ảnh đã có).
4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit tài liệu + script.
