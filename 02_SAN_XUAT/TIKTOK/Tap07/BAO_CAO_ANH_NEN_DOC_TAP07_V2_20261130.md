# BÁO CÁO ẢNH NỀN DỌC (9:16) — CLIP TIKTOK TẬP 07 (KỊCH BẢN v2)

*Ngày: 30/11/2026 · Ngôn ngữ: **VI / EN / JA** (dùng chung một bộ nền cho cả 3 bản)*
*Kịch bản nguồn: `02_SAN_XUAT/TIKTOK/Tap07/KE_HOACH_CLIP_TAP07.md` (v2, 30/11/2026) + `_EN` + `_JA`*

---

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| Số clip TikTok | **5 clip** (TK1–TK5) × 3 ngôn ngữ = 150 shot |
| Nền 9:16 theo kế hoạch v2 | **26 mã** (VI 25 · EN 26 · JA 26) |
| Nền **mới sinh lượt này** | **12 ảnh** — 14 ảnh cũ (24/11) đã có sẵn |
| Tổng bộ nền `assets/bg/tk07_*.png` | **26/26** — kích thước 1080×1920, **0 sai kích thước** |
| QC đo tự động (grayscale L) | **12/12 đạt**, 0 vi phạm (hook ≤ 58 · sub ≤ 72 · vệt sáng ≤ 0,70) |
| QC soi mắt | **12/12 nền mới đã soi 100 %** (H2/H19) — sạch chữ, đúng chủ đề |
| Token trong kế hoạch v2 | VI/EN/JA: **0 token thiếu file** |
| Ảnh thừa trên đĩa (H22a) | **0** — 26/26 nền đều được dùng trong kế hoạch v2 |

---

## 2. Việc phát sinh: kịch bản v2 dùng 12 nền chưa có

Bảng shot v1 (24/11) dùng 28 nền; kịch bản v2 (30/11) viết lại còn **26 nền**, trong đó **12 mã chưa có file**:

| # | Mã nền dọc mới | Ảnh 16:9 gốc (`assets/bg/_raw/`) | Engine | Dùng ở shot (kế hoạch v2) |
|---|---|---|---|---|
| 1 | `tk07_baseball_field_charity_empty` | t7_baseball_field_charity_empty.png | MiniMax | TK3.01#8, TK3.01#9 |
| 2 | `tk07_clinical_depression_shadow` | t7_clinical_depression_shadow.png | MiniMax | TK3.01#5 |
| 3 | `tk07_drama_masks_digital_glitch` | t7_drama_masks_digital_glitch.jpg | MiniMax | TK3.01#1, TK3.01#6 |
| 4 | `tk07_psychological_coercion_chess` | t7_psychological_coercion_chess.jpg | MiniMax | TK3.01#7 |
| 5 | `tk07_confession_text_timestamp` | t7_confession_text_timestamp.png | MiniMax | TK4.01#1, TK4.01#2, TK4.01#6 |
| 6 | `tk07_witness_trembling_phone` | t7_witness_trembling_phone.png | MiniMax | TK4.01#3 |
| 7 | `tk07_incoming_call_timer_40min` | t7_incoming_call_timer_40min.jpg | MiniMax | TK4.01#4, TK4.01#7 |
| 8 | `tk07_two_phone_screens_contrast` | t7_two_phone_screens_contrast.png | MiniMax | TK4.01#5, TK4.01#9 |
| 9 | `tk07_bristol_county_indictment_stamp` | t7_bristol_county_indictment_stamp.jpg | MiniMax | TK4.01#8 |
| 10 | `tk07_vintage_tv_glee_glow` | t7_vintage_tv_glee_glow.jpg | **Cloudflare FLUX** | TK3.01#2, TK3.01#4 |
| 11 | `tk07_digital_lighthouse_beacon_wide` | t7_digital_lighthouse_beacon.png | **Cloudflare FLUX** | TK5.01#7 |
| 12 | `tk07_closing_rose_closed_dossier` | t7_closing_dossier_white_rose.png | **Cloudflare FLUX** | TK5.01#10 (EN), TK3.01#10 (JA) |

> **MiniMax thật** = sinh dọc 9:16 mới bằng MiniMax image-generation, dùng ảnh 16:9 của tập làm **ảnh tham chiếu** (giữ đúng bảng màu + nét mực của tập).
> **Cloudflare FLUX** = sinh **text-to-image** bằng Cloudflare Workers AI FLUX (không nhận ảnh tham chiếu) — dùng khi MiniMax hết allowance. Vẫn giữ cùng kiến trúc prompt 4 tầng + hậu kỳ noir của kênh.

---

## 3. Quy trình chống chữ (H26) — bỏ hẳn cơ hội vẽ chữ

Bộ 12 nền mới có **3 vật mang chữ theo bản chất** (màn hình điện thoại, màn hình TV, con dấu hồ sơ). Áp dụng 4 bước:

1. **Gỡ chữ khỏi prompt** — không nhắc "confession text", "timestamp", "timer", "banner", "stamped document".
2. **Mô tả bề mặt trống** — "blank featureless glow", "plain unmarked cover", "bare plaster wall", "plain blank dark wood".
3. **Phủ định mạnh** — "completely blank and unmarked, with no writing, no lettering, no characters, no numbers, no symbols of any kind anywhere".
4. **Đưa vật mang chữ ra khỏi khung / đổi góc máy** — màn hình điện thoại **quay lưng về phía camera** (chỉ thấy mặt lưng đen + quang sáng viền), màn hình TV **chỉ là vệt màu loe** không có hình, con dấu sáp **mặt trơn không khắc chữ**, băng trên hàng rào sân bóng **đưa ra ngoài khung** (camera thấp từ sân, nhìn ra sân trống).

**Kết quả soi mắt 12/12: 0 chữ, 0 số, 0 logo, 0 nhãn giả do AI vẽ.** Phóng to 4 vùng nghi ngờ (folder con dấu · 2 màn hình điện thoại · cửa sổ) — sạch.

---

## 4. QC đo tự động (grayscale L, x 120–780)

| Ngưỡng | Yêu cầu | Kết quả 12 nền mới |
|---|---|---|
| Vùng hook (y 270–730) | mean ≤ 58 | tối đa **57,9** (`tk07_clinical_depression_shadow`) — 12/12 đạt |
| Vùng phụ đề (y 996–1254) | mean ≤ 72 | tối đa **70,1** (`tk07_psychological_coercion_chess`) — 12/12 đạt |
| Vệt sáng ngang | không dòng nào > 70 % pixel > 120 | tối đa **0,68** (`tk07_bristol_county_indictment_stamp`) — 12/12 đạt |
| Kích thước | 1080×1920 | 12/12 đạt (toàn bộ 26 nền: 0 sai) |

Hậu kỳ áp dụng: crop 9:16 → LANCZOS 1080×1920 → giảm saturation 35 % · tăng contrast 15 % → noir vignette 45 % + hạt phim 35 mm (seed 42) → tối dải chữ (đo bằng L trong lúc tối, không để lọt vệt ngang).

---

## 5. H22 — phân bổ nền

Đo theo `SPEC_AUDIO_CLIP_TAP07.json` (SPEC cũ 24/11 — **còn 4 nền `redflag1..4` không còn trong kịch bản v2**, xem mục 7):

| Bản | Số nền | Vi phạm H22 (> 3 shot hoặc > 30 s) |
|---|---|---|
| Tap07 | 29 | `tk07_closing_dossier_white_rose` (5 shot, 20,5 s) — **thẻ kết CTA**, đúng tiền lệ Tập 05/06 |
| Tap07_EN | 29 | `tk07_closing_dossier_white_rose` (5 shot, 23,4 s) — thẻ kết CTA |
| Tap07_JA | 29 | `tk07_closing_dossier_white_rose` (5 shot, 36,4 s) — thẻ kết CTA · `tk07_social_media_notifications_flood` (3 shot, 30,6 s) |

> Hai trường hợp trên **không do lỗi ảnh nền**: thẻ kết CTA là nền dùng chung cho cả 5 clip (tiền lệ `tk05_amber_eyes_dossier_05` 5 shot, `tk06_closing_rose_closed_dossier` 6 shot); `social_media_notifications_flood` 30,6 s là do **thời lượng câu** trong kịch bản, không phải do gán nền.

---

## 6. Hạn chế gặp phải: MiniMax hết allowance (đã xử lý)

Lô sinh thứ 4 bị chặn: `402 — the plan allowance cannot cover this image generation and credit auto-consumption is turned off on this account` (cần ≥ 100 credits balance). Lô thứ 5 thử lại ở mức `area=1K` cũng bị chặn.

**Xử lý:** chuyển **3 ảnh còn lại** sang **Cloudflare Workers AI FLUX** (engine dự án cho phép, **không dùng Kaggle** — memory "Chỉ chạy cloudflare không dùng kaggle"). Trong pool 7 account Cloudflare chỉ còn **account 6** còn quota (6 account kia hết 10.000 neurons/ngày, reset 00:00 UTC = 07:00 VN).

Khác biệt cần lưu ý về style:
- MiniMax nhận **ảnh tham chiếu 16:9** → giữ nguyên bảng màu + nét mực của tập.
- Cloudflare FLUX **text-to-image** → phải mô tả đủ cảnh bằng lời, dùng cùng kiến trúc prompt 4 tầng của `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §2 + cùng hậu kỳ noir.
- FLUX trả về **vuông 1024×1024** → cắt giữa theo chiều rộng ra 9:16 rồi LANCZOS 1080×1920.

**Nâng cấp 3 ảnh này sang MiniMax** (chỉ khi bạn cho phép):
1. Bật *Settings → Usage & model → Credits → credit auto-consumption* (hoặc nạp ≥ 100 credits).
2. Xoá 3 file trong `.work/tk_img_raw_t07_cf/`, chạy `py -3 .work/_tk_gen_bg_t07_v2.py` → tự bỏ qua 9 ảnh MiniMax đã có, sinh lại 3 ảnh này.
3. Chạy `py -3 .work/_tk_postprocess_t07_v2.py` (ghi đè 3 file PNG + cập nhật `provenance.json`).
4. Chạy `py -3 .work/_tk_qc_bg_t07_v2.py` để đo lại.

---

## 7. Cần lưu ý: `SPEC_AUDIO_CLIP_TAP07.json` còn là bản cũ (24/11)

Kịch bản v2 (30/11) đã viết lại lời thoại, nhưng **file SPEC của cả 3 ngôn ngữ chưa được sinh lại** ⇒ vẫn trỏ:

- 4 nền `tk07_redflag1..4` **đã bị kịch bản v2 loại bỏ** → 4 token này **không có file** (có thể có sẵn từ bộ cũ, nhưng không dùng nữa).
- Nền mới `tk07_closing_rose_closed_dossier` **chưa có trong SPEC** (SPEC vẫn dùng `tk07_closing_dossier_white_rose` cho mọi shot kết).
- SPEC cũ còn chứa **lời thoại bản v1**, khác với lời đọc trong kế hoạch v2.

⇒ **Trước khi dựng video, phải sinh lại SPEC từ bảng md v2** (mẫu dựng SPEC: `.work/_build_tk_tap06_v2.py` cho Tập 06), nếu không video sẽ dùng lời thoại cũ và mapping nền cũ.

Nền đã sinh đủ cho **cả** kịch bản v1 lẫn v2 ⇒ việc sinh lại SPEC không cần sinh thêm ảnh.

---

## 7b. Phát hiện khi soi toàn bộ 26 nền: 2 nền CŨ có chữ AI vẽ

Soi 100 % cả 26 nền (14 nền cũ 24/11 + 12 nền mới) ⇒ **2 nền cũ có chữ do AI vẽ**, vi phạm H26 ("ảnh nền sạch chữ 100 %"):

| Mã nền | Vị trí chữ | Mức độ | Ghi chú |
|---|---|---|---|
| `tk07_courtroom_projection_screen` | màn hình chiếu trong phòng toà, vùng **x ≈ 620–1000, y ≈ 480–760** — **chồng lấn vùng hook** (x 120–780, y 270–730) | **Nặng** — dòng chữ giả đọc được như khối | Cần sinh lại hoặc đổi góc |
| `tk07_copied_script_lines_notebook` | sổ tay viết tay, vùng **x ≈ 180–1000, y ≈ 900–1500** — **chồng lấn vùng phụ đề** (y 996–1254) | **Trung bình** — nét viết tay giả | Chủ đề "kịch bản viết sẵn" nên chữ ở đây *hợp nghĩa*, nhưng vẫn là chữ do AI vẽ |
| `tk07_social_media_notifications_flood` | các bong bóng thoại, vùng **x ≈ 180–1000, y ≈ 1000–1450** | **Nhẹ** — chỉ dấu "…" và vài vạch ngang, **không đọc thành chữ** | Chấp nhận được (ký hiệu trừu tượng) |

**Chưa tự sửa** — L4 (ghi đè thành phẩm đã có phải hỏi người dùng). Cách sửa nếu anh duyệt:
- `courtroom_projection_screen`: sinh lại với prompt "màn hình chiếu trắng trơn không nội dung" hoặc đổi góc để màn hình ra ngoài khung.
- `copied_script_lines_notebook`: sinh lại với prompt "trang giấy trắng trơn không chữ viết".

---

## 7c. BỔ SUNG 02/12/2026 — 4 nền "cảnh báo đỏ" (redflag) cho TK5

`SPEC_AUDIO_CLIP_TAP07.json` (cả 3 ngôn ngữ) vẫn trỏ 4 mã `tk07_redflag1..4` (kịch bản v1) trong khi `KE_HOACH_CLIP_TAP07.md` (VI, 30/11) đã lược bỏ ⇒ build video TK5 báo **thiếu ảnh nền**. Đã tạo đủ 4 file:

| Mã nền | Nguồn 16:9 | Cách tạo | Shot dùng (SPEC) |
|---|---|---|---|
| `tk07_redflag1_isolated_virtual_bubble` | t7_redflag1_isolated_virtual_bubble.png | **dự phòng crop 9:16** | TK5.01#3, #4, #9 |
| `tk07_redflag2_manipulative_text_provocation` | t7_redflag2_manipulative_text_provocation.png | **dự phòng crop 9:16** | TK5.01#5 |
| `tk07_redflag3_performative_grief_stage` | t7_redflag3_performative_grief_stage.png | **dự phòng crop 9:16** | TK5.01#6 |
| `tk07_redflag4_disconnect_phone_dawn` | t7_redflag4_disconnect_phone_dawn.png | **dự phòng crop 9:16** | TK5.01#7 |

**Vì sao không sinh AI:** cả 2 engine đều bị chặn lúc 13:08–13:12 ngày 02/12 —
- MiniMax: `image generation needs at least 100 credits…` — số dư tài khoản là **credit check-in miễn phí**, loại này **không dùng để sinh ảnh/video được** (lượt này mới bật *credit auto-consumption* nhưng vẫn phải là **purchased credits**).
- Cloudflare FLUX: cả **7/7 account hết quota neurons** (reset 00:00 UTC = 07:00 VN).

⇒ dùng phương án **dự phòng crop 9:16 từ ảnh 16:9 gốc của tập** (0 credit, đúng tiền lệ Tập 06), có hậu kỳ noir + tối dải chữ giống bộ nền hiện có.

**Sinh lại bản AI (nét mực đồng bộ hơn) khi có purchased credits:**
```bash
py -3 .work/_tk_gen_bg_t07_rf.py        # MiniMax (có ảnh tham chiếu 16:9)
py -3 .work/_tk_postprocess_t07_rf.py   # hậu kỳ → assets/bg/tk07_redflag*.png
```
(prompt chống chữ cho 4 nền này đã viết sẵn trong `.work/_tk_src_t07_rf.py`: màn hình điện thoại quay lưng, màn hình tắt, bỏ đèn flash, sang bình minh lạnh — không cần viết lại prompt.)

**Trạng thái sau 02/12:** 30/30 nền `tk07_*.png` trên đĩa; SPEC + kế hoạch cả 3 ngôn ngữ: **0 token thiếu file**.

---

## 8. File liên quan

| File | Vai trò |
|---|---|
| `.work/_tk_src_t07_v2.py` | danh sách 12 nền cần sinh + prompt chống chữ (kiến trúc 4 bước) |
| `.work/_tk_gen_bg_t07_v2.py` | sinh 9 nền dọc 9:16 bằng **MiniMax** (có ảnh tham chiếu 16:9) |
| `.work/_tk_postprocess_t07_v2.py` | hậu kỳ noir 9 nền MiniMax + ghi `provenance.json` |
| `.work/_tk_gen_bg_t07_cf.py` | sinh 3 nền còn lại bằng **Cloudflare FLUX** (text-to-image, prompt 4 tầng) |
| `.work/_tk_postprocess_t07_cf.py` | hậu kỳ noir 3 nền FLUX + cập nhật `provenance.json` |
| `.work/_tk_qc_bg_t07_v2.py` | đo QC 12 nền mới + đối chiếu token kế hoạch v2 + H22 + ảnh thừa |
| `.work/tk_img_raw_t07_v2/` | 9 ảnh thô MiniMax (1536×2720) |
| `.work/tk_img_raw_t07_cf/` | 3 ảnh thô Cloudflare FLUX (1024×1024) |
| `.work/_tk07_new_montage.png` | montage 9 nền MiniMax để soi mắt |
| `.work/_tk07_cf_check.png` | montage 3 nền FLUX so cùng 1 nền MiniMax để so style |
| `.work/_tk07_zoomcheck.png` | phóng to 4 vùng nghi ngờ có chữ |
| `assets/bg/tk07_*.png` | **26 nền dọc 1080×1920** (dùng chung cho VI/EN/JA) |
| `provenance.json` | +12 dòng (9 MiniMax + 3 Cloudflare FLUX) — backup `.work/_cu/tk07_v2_provenance_*`, `.work/_cu/tk07_cf_provenance_*` |

---

## 9. Việc còn lại cho người dùng (QC)

| # | Việc | Ghi chú |
|---|---|---|
| 1 | **Duyệt 12 nền mới** | File: `assets/bg/tk07_*.png` (12 file có `LastWriteTime` 30/11/2026 23:0x–23:2x) |
| 2 | **Sinh lại SPEC từ kế hoạch v2** | Bắt buộc trước khi dựng — mục 7 |
| 3 | Cân nhắc nâng 3 nền FLUX → MiniMax | Mục 6 (cần bật credit auto-consumption) |
| 4 | Chưa làm: đọc giọng, dựng video | Ngoài phạm vi lượt này (chỉ tạo ảnh nền) |
