# BÁO CÁO ÂM THANH — TikTok Tập 13 (VI · EN · JA)

*Ngày: 18/12/2026 · Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk13-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP13*.md` + `SPEC_AUDIO_CLIP_TAP13.json` — 6 clip, 50 câu/ngôn ngữ.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 50 | 48 | 2 | **1** | 0 | 2 | 1 | **6/6** |
| EN | 50 | 50 | 0 | **0** | 0 | 0 | 0 | **3/6** |
| JA | 50 | 44 | 6 | **0** | 0 | 6 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, hoặc chữ số A thay vì chữ đọc tiếng Việt), không phải đọc sai — xem mục 8.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 55.3 s | -16.0 | -2.3 dBFS | 3.1 | 0 | ✅ ĐẠT |
| VI | TK2 | 59.97 s | -16.1 | -2.3 dBFS | 4.9 | 0 | ✅ ĐẠT |
| VI | TK3 | 61.66 s | -16.1 | -1.5 dBFS | 4.9 | 0 | ✅ ĐẠT |
| VI | TK4 | 62.5 s | -16.0 | -1.9 dBFS | 4.3 | 0 | ✅ ĐẠT |
| VI | TK5 | 46.67 s | -16.0 | -2.3 dBFS | 2.3 | 0 | ✅ ĐẠT |
| VI | TK6 | 48.78 s | -16.2 | -2.1 dBFS | 3.9 | 0 | ✅ ĐẠT |
| EN | TK1 | 44.36 s | -16.0 | -1.7 dBFS | 2.9 | 0 | ❌ CHƯA ĐẠT |
| EN | TK2 | 48.03 s | -16.0 | -1.6 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK3 | 53.7 s | -16.0 | -1.6 dBFS | 2.5 | 0 | ✅ ĐẠT |
| EN | TK4 | 52.85 s | -15.9 | -1.7 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK5 | 44.38 s | -16.0 | -1.5 dBFS | 2.8 | 0 | ❌ CHƯA ĐẠT |
| EN | TK6 | 44.18 s | -16.0 | -1.5 dBFS | 2.5 | 0 | ❌ CHƯA ĐẠT |
| JA | TK1 | 52.79 s | -16.0 | -3.4 dBFS | 4.6 | 0 | ✅ ĐẠT |
| JA | TK2 | 55.17 s | -16.0 | -2.3 dBFS | 4.9 | 0 | ✅ ĐẠT |
| JA | TK3 | 62.63 s | -16.1 | -1.6 dBFS | 5.4 | 0 | ✅ ĐẠT |
| JA | TK4 | 59.84 s | -16.0 | -2.3 dBFS | 4.9 | 0 | ✅ ĐẠT |
| JA | TK5 | 53.3 s | -16.1 | -2.2 dBFS | 4.1 | 0 | ✅ ĐẠT |
| JA | TK6 | 52.32 s | -16.0 | -2.5 dBFS | 4.9 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.54 | ✅ |
| C-H | 9.57 | ✅ |
| C-N2 | 6.25 | ✅ |
| D-H | 5.97 | ✅ |
| D-N2 | 21.79 | ✅ |
| H-N2 | 15.82 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

F0 theo vai: H 121.7 Hz · N2 303.5 Hz · C 211.5 Hz · D 86.2 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.14 | ✅ |
| C-H | 9.66 | ✅ |
| C-N2 | 4.64 | ✅ |
| D-H | 5.48 | ✅ |
| D-N2 | 19.78 | ✅ |
| H-N2 | 14.31 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

F0 theo vai: H 116.5 Hz · N2 266.2 Hz · C 203.6 Hz · D 84.9 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 16.95 | ✅ |
| C-H | 9.98 | ✅ |
| C-N2 | 4.25 | ✅ |
| D-H | 6.97 | ✅ |
| D-N2 | 21.2 | ✅ |
| H-N2 | 14.23 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

F0 theo vai: H 129.8 Hz · N2 295.3 Hz · C 231.0 Hz · D 86.8 Hz

## 4. Ghi chú BGM

| BGM gốc (SPEC) | File dùng thực tế |
|---|---|
| bgm_cello_sad.mp3 | `bgm_cello_sad.mp3` (đúng kịch bản) |
| bgm_ambient_deep.mp3 | `bgm_ambient_deep.mp3` (đúng kịch bản) |
| bgm_piano_minimal.mp3 | `bgm_piano_minimal.mp3` (đúng kịch bản) |
| bgm_violin_heart.mp3 | `bgm_violin_heart.mp3` (đúng kịch bản) |
| bgm_piano_warm.mp3 | `bgm_piano_warm.mp3` (đúng kịch bản) |

## 5. Cần nghe

- **VI**: 6 câu cần nghe thật + 1 câu artifact ASR (nghe xác nhận 1 lần) → `CanNghe_TK13_VI.md`
- **EN**: 2 câu cần nghe thật → `CanNghe_TK13_EN.md`
- **JA**: 4 câu cần nghe thật + 6 câu artifact ASR (nghe xác nhận 1 lần) → `CanNghe_TK13_JA.md`

## 6. Vai phụ N2 & cách đọc số 911

- Tập 13 dùng **N2** cho `TK1.01#5` (đổi N1 → N2 từ 04/12/2026 để tránh cặp nữ↔nữ dưới 4 nửa cung, G14) và `TK4.01#3`, `TK4.01#4` (lời khai người cha). Giọng mẫu N2 theo cast Tập 13: VI `W5_HIGH.wav` (292 Hz) · EN `N2_EN.wav` (267 Hz) · JA `N2_JA.wav` (288 Hz) — cùng bộ giọng mẫu TK08–TK12.
- VI đọc **911 = “chín một một”** (thay trước `vi_numbers`), giống quyết định của bản Higgs 04/12/2026; chữ trên hình/phụ đề vẫn là “911”.

## 6b. Vòng vá G14 + câu FLAG (kernel `amber-eyes-voxcpm-tk13-g14`, 8 take/câu)

Vòng sinh đầu (`amber-eyes-voxcpm-tk13-full`) trượt G14 ở **VI** (N2 bị gán nhầm giọng mẫu `W6_LOW` 180 Hz thay vì `W5_HIGH` 292 Hz theo cast Tập 13) và **EN** (3 take N2 chỉ 243 Hz, cách C 3,07 nc). Vòng 2 sinh **8 take/câu** cho 3 câu N2 của VI, 3 câu N2 của EN và 3 câu FLAG thật, chọn take theo cổng: CER ≤ 12 % · câm ≤ 1,3 s · clip_frac < 0,001. Với N2: ưu tiên take **CER thấp nhất** (hoà thì F0 cao hơn); nếu chưa đạt 4 nc mới chuyển sang chọn take **F0 cao nhất** (G14(b) — cùng giọng mẫu, không đổi vai, không đổi danh tính G8); chỉ vá khi trung vị N2 của cả ngôn ngữ đạt ≥ 4 nc so với C. Bản gốc mọi câu đã vá lưu ở `.work/_cu/tk13_g14_ban_goc/`.

**N2 — F0 trung vị (YIN) trước → sau:**

| Ngôn ngữ | Trung vị C | N2 trước | N2 sau | Nửa cung trước → sau | Kết quả |
|---|---:|---:|---:|---|---|
| VI | 211.5 Hz | 177.3 Hz | **303.5 Hz** | -3.05 → **6.25** | ✅ ĐẠT G14 |
| EN | 203.6 Hz | 243.1 Hz | **266.2 Hz** | 3.07 → **4.64** | ✅ ĐẠT G14 |

| Ngôn ngữ | Câu | F0 gốc | Take chọn | F0 chọn | CER |
|---|---|---:|---|---:|---:|
| VI | TK1.01#5 | 177.3 Hz | `TK1_01_05_v4.wav` | **303.5 Hz** | 0.0 % |
| VI | TK4.01#4 | 170.8 Hz | `TK4_01_04_v6.wav` | **301.0 Hz** | 5.0 % |
| VI | TK4.01#3 | 191.8 Hz | `TK4_01_03_v5.wav` | **310.9 Hz** | 0.0 % |
| Ngôn ngữ | Câu | F0 gốc | Take chọn | F0 chọn | CER |
|---|---|---:|---|---:|---:|
| EN | TK1.01#5 | 239.2 Hz | `TK1_01_05_v3.wav` | **266.2 Hz** | 0.0 % |
| EN | TK4.01#4 | 243.1 Hz | `TK4_01_04_v3.wav` | **275.0 Hz** | 0.0 % |
| EN | TK4.01#3 | 251.9 Hz | `TK4_01_03_v5.wav` | **260.6 Hz** | 0.0 % |

**Câu FLAG thật (H/D) — chọn take CER thấp nhất:**

| Ngôn ngữ | Mã | Vai | CER trước | Take tốt nhất | CER sau | Kết quả |
|---|---|---|---:|---|---:|---|
| VI | TK3.01#2 | D | 13.3 % | `—` | — | ⚠ giữ bản gốc — mọi take đều bị ASR ghi số (đã phân loại artifact ASR, xem mục 8) |
| EN | TK1.01#2 | H | 17.6 % | `TK1_01_02_v4.wav` | 11.8 % | ✅ vá |
| VI | TK1.01#2 | H | 15.0 % | `—` | — | ⚠ giữ bản gốc — không take nào tốt hơn đạt cổng |

Tổng số câu đã vá: **7** (VI TK1.01#5, VI TK4.01#4, VI TK4.01#3, EN TK1.01#5, EN TK4.01#4, EN TK4.01#3, EN TK1.01#2).

## 7. Clip ngắn hơn 45 s

| Ngôn ngữ | Clip | Thời lượng |
|---|---|---:|
| EN | TK1 | 44.36 s |
| EN | TK5 | 44.38 s |
| EN | TK6 | 44.18 s |

- Đã kéo giãn **phần giọng** tới mức an toàn **atempo ≥ 0,93** (`KE_HOACH_KAGGLE_VOXCPM2.md` §7c); BGM giữ nguyên nhịp.
- Dưới mốc 45 s của thang QC TikTok (45–95 s) nhưng vẫn nằm trong vùng hợp lý của TikTok (15–60 s).
- **Quyết định người dùng (18/12/2026): GIỮ NGUYÊN** 3 clip EN này, không xử lý thêm.

## 8. Ghi chú: câu bị đánh dấu FLAG do ASR quy chuẩn hoá chính tả (KHÔNG phải lỗi đọc)

Hai kiểu ASR viết khác chính tả nhưng **đọc giống nhau**: Whisper JA ghi “Amber Eyes 第…話…” thành katakana, Whisper VI viết số ra chữ số (“22h 8 11 2010 238” dù kịch bản viết bằng chữ). Phép so CER thẳng chuỗi ký tự vì vậy báo sai. Đã tính lại CER sau khi **chuẩn hoá chính tả cả hai vế** (`cer_norm.py`: katakana hoá tên thương hiệu JA; `vi_expand` đổi số A ra chữ đọc VI):

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK3.01#2 | TK3 | D | 13.3 % | **3.1 %** | Khoảng hai mươi hai giờ ngày tám tháng mười  |  Khoảng 22h ngày 8 tháng 11 năm 2010 Mạng kị |
| TK3.01#9 | TK3 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンブライズ第13話 完全な記録はプロフィールのリンクから |
| TK1.01#8 | TK1 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンベライズ第13話 完全な記録はプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンベライズ第13話 完全な記録はプロフィールのリンクから |
| TK4.01#9 | TK4 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンベライズ 第13話完全な記録はプロフィールのリンクから |
| TK5.01#8 | TK5 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンベライズ 第13話完全な記録はプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 31.0 % | **0.0 %** | Amber Eyes 第十三話。完全な記録はプロフィールのリンクから。 | アンベダイズ 第13話完全な記録はプロフィールのリンクから |

- Không sửa được bằng cách sinh lại giọng: mọi take của câu dạng này cho cùng một CER gốc.
- Các câu này được tách sang mục riêng trong `CanNghe_TK13_*.md` để nghe xác nhận 1 lần.

## 9. Câu cần nghe xác nhận

### VI

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK1.01#2 | H | 15.0 % | Tại Markham, Canada, gia đình ông bà Huei Hann Pan từng được xem là biểu tượng t |  Tại Markham, Canada, gia đình ông bà Hue Hang Pang từng được xem là b |

## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK13_VI/EN/JA.md` (VI 6 câu thật + 1 artifact · EN 2 câu · JA 4 câu + 6 artifact).
- [ ] Nghe `TK1.01#5` và `TK4.01#3–#4` (vai N2) — trước là 177/243 Hz, nay 303,5/266,2 Hz (W5_HIGH / N2_EN / N2_JA).
- [x] ~~Quyết định 3 clip EN dưới mốc 45 s (`TK1` 44,36 s · `TK5` 44,38 s · `TK6` 44,18 s)~~ — **người dùng chốt 18/12/2026: giữ nguyên** (xem mục 7).
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.
