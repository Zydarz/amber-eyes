# BÁO CÁO AUDIO TẬP 43 · SUZANE VON RICHTHOFEN (VI / EN / JA)

**Ngày:** 2026-12-08 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · **Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design)

## 1. Tóm tắt cổng chất lượng

| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | M3b |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| Tiếng Việt | 240 | 11.04% | 11.99% | 99.2% | 2.63 | -16.2 | -1.8 | 3.2 | 2067 s | ✅ | ✅ | ❌ |
| Tiếng Anh | 240 | 0.00% | 1.29% | 35.1% | 3.44 | -16.2 | -1.7 | 3.2 | 1991 s | ✅ | ✅ | ✅ |
| Tiếng Nhật | 240 | 10.87% | 11.13% | 33.8% | 3.01 | -16.2 | -1.7 | 4.2 | 2259 s | ✅ | ✅ | ❌ |

## 2. Ngưỡng đo & cách đo

| Cổng | Ngưỡng | Nguồn đo |
|---|---|---|
| CER (Whisper Base) | EN > 2% kích hoạt multi-take; VI/JA > 15% (`QUY_TAC_HIGGS_MAC` §6.4) | `faster-whisper base` trên CPU, chuẩn hoá theo `vi_cer` / `en_cer` / `ja_cer` |
| UTMOSv2 MOS | ≥ 3,0 / 5,0 | `sarulab-speech/UTMOSv2` trên CPU (M5) |
| G9 | ≥ 4,0 nửa cung cho **mọi cặp vai nói liền kề** (kể cả khác giới) | F0 trung vị **trên bản đọc Higgs**, không đo trên giọng mẫu (tiêu chuẩn #52) |
| A13 | trung vị nghỉ ≥ 0,60 s · ≤ 25% nghỉ < 0,40 s | đo trên `timeline_s*.json` sau khi trộn |
| V4 / LUFS | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | EBUR128 trên master mp3 |
| M3b | 0 REGEN, 0 TRIM | `.work/qc_voice_sentence.py` trên từng file câu |

## 3.1 Tiếng Việt

- **Số câu:** 240 · **Thời lượng master:** 2067.2 s (~34.5 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2 (H, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03, W6_LOW, W5_HIGH)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 119.6, 'N1': 181.8, 'D': 86.9, 'C': 206.9, 'N2': 287.4}
- **CER:** median 11.04% · mean 11.99% · max 99.2% (ngưỡng kích hoạt multi-take 15%)
- **UTMOSv2 MOS:** TB 2.63 / 5.0 (min 1.70 · max 3.51)
- **M3b:** 240 câu · {'OK': 237, 'NGHE': 0, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 3} · tốc độ nói (từ/s): C 4.47, D 4.04, H 3.49, N1 3.96, N2 3.59
- **A13:** trung vị nghỉ 0.75 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→N1 (1.02→1.07) | 7.26 nc | khác giới | ✅ ĐẠT |
| N1→H (1.07→1.09) | 7.26 nc | khác giới | ✅ ĐẠT |
| H→D (1.09→1.10) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→H (1.10→1.11) | 5.53 nc | cùng giới | ✅ ĐẠT |
| H→D (1.11→2.04) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→H (2.04→2.05) | 5.53 nc | cùng giới | ✅ ĐẠT |
| H→C (2.05→2.06) | 9.50 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 9.50 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→2.08) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→H (2.08→2.09) | 5.53 nc | cùng giới | ✅ ĐẠT |
| H→C (2.09→2.10) | 9.50 nc | khác giới | ✅ ĐẠT |
| C→H (2.10→2.11) | 9.50 nc | khác giới | ✅ ĐẠT |
| H→D (2.11→3.05) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→H (3.05→3.06) | 5.53 nc | cùng giới | ✅ ĐẠT |
| H→C (3.06→3.07) | 9.50 nc | khác giới | ✅ ĐẠT |
| C→H (3.07→3.08) | 9.50 nc | khác giới | ✅ ĐẠT |
| H→C (3.08→3.09) | 9.50 nc | khác giới | ✅ ĐẠT |
| C→H (3.09→3.10) | 9.50 nc | khác giới | ✅ ĐẠT |
| H→D (3.10→4.03) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→H (4.03→4.04) | 5.53 nc | cùng giới | ✅ ĐẠT |
| H→N2 (4.04→4.05) | 15.19 nc | khác giới | ✅ ĐẠT |
| N2→H (4.05→4.07) | 15.19 nc | khác giới | ✅ ĐẠT |
| H→D (4.07→4.08) | 5.53 nc | cùng giới | ✅ ĐẠT |
| D→C (4.08→4.09) | 15.02 nc | khác giới | ✅ ĐẠT |
| C→H (4.09→4.10) | 9.50 nc | khác giới | ✅ ĐẠT |
| H→C (4.10→5.03) | 9.50 nc | khác giới | ✅ ĐẠT |
| C→D (5.03→5.04) | 15.02 nc | khác giới | ✅ ĐẠT |
| D→H (5.04→5.05) | 5.53 nc | cùng giới | ✅ ĐẠT |

## 3.2 Tiếng Anh

- **Số câu:** 240 · **Thời lượng master:** 1990.7 s (~33.2 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2_en (H_EN, D_EN, C_EN, N1_EN, N2_EN)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 110.6, 'N1': 170.2, 'D': 84.4, 'C': 186.0, 'N2': 243.7}
- **CER:** median 0.00% · mean 1.29% · max 35.1% (ngưỡng kích hoạt multi-take 2%)
- **UTMOSv2 MOS:** TB 3.44 / 5.0 (min 2.64 · max 4.08)
- **M3b:** 240 câu · {'OK': 240, 'NGHE': 0, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 2.45, D 2.34, H 2.66, N1 2.91, N2 3.06
- **A13:** trung vị nghỉ 0.65 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→N1 (1.02→1.07) | 7.46 nc | khác giới | ✅ ĐẠT |
| N1→H (1.07→1.09) | 7.46 nc | khác giới | ✅ ĐẠT |
| H→D (1.09→1.10) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→H (1.10→1.11) | 4.67 nc | cùng giới | ✅ ĐẠT |
| H→D (1.11→2.04) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→H (2.04→2.05) | 4.67 nc | cùng giới | ✅ ĐẠT |
| H→C (2.05→2.06) | 9.00 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 9.00 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→2.08) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→H (2.08→2.09) | 4.67 nc | cùng giới | ✅ ĐẠT |
| H→C (2.09→2.10) | 9.00 nc | khác giới | ✅ ĐẠT |
| C→H (2.10→2.11) | 9.00 nc | khác giới | ✅ ĐẠT |
| H→D (2.11→3.05) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→H (3.05→3.06) | 4.67 nc | cùng giới | ✅ ĐẠT |
| H→C (3.06→3.07) | 9.00 nc | khác giới | ✅ ĐẠT |
| C→H (3.07→3.08) | 9.00 nc | khác giới | ✅ ĐẠT |
| H→C (3.08→3.09) | 9.00 nc | khác giới | ✅ ĐẠT |
| C→H (3.09→3.10) | 9.00 nc | khác giới | ✅ ĐẠT |
| H→D (3.10→4.03) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→H (4.03→4.04) | 4.67 nc | cùng giới | ✅ ĐẠT |
| H→N2 (4.04→4.05) | 13.68 nc | khác giới | ✅ ĐẠT |
| N2→H (4.05→4.07) | 13.68 nc | khác giới | ✅ ĐẠT |
| H→D (4.07→4.08) | 4.67 nc | cùng giới | ✅ ĐẠT |
| D→C (4.08→4.09) | 13.68 nc | khác giới | ✅ ĐẠT |
| C→H (4.09→4.10) | 9.00 nc | khác giới | ✅ ĐẠT |
| H→C (4.10→5.03) | 9.00 nc | khác giới | ✅ ĐẠT |
| C→D (5.03→5.04) | 13.68 nc | khác giới | ✅ ĐẠT |
| D→H (5.04→5.05) | 4.67 nc | cùng giới | ✅ ĐẠT |

## 3.3 Tiếng Nhật

- **Số câu:** 240 · **Thời lượng master:** 2258.8 s (~37.6 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2_ja (H_JA, D_JA, C_JA, N1_JA, N2_JA)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 123.1, 'N1': 208.7, 'D': 85.0, 'C': 226.4, 'N2': 279.9}
- **CER:** median 10.87% · mean 11.13% · max 33.8% (ngưỡng kích hoạt multi-take 15%)
- **UTMOSv2 MOS:** TB 3.01 / 5.0 (min 2.09 · max 3.96)
- **M3b:** 240 câu · {'OK': 212, 'NGHE': 27, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 1} · tốc độ nói (từ/s): C 0.30, D 0.32, H 0.35, N1 0.35, N2 0.34
- **A13:** trung vị nghỉ 0.65 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→N1 (1.02→1.07) | 9.14 nc | khác giới | ✅ ĐẠT |
| N1→H (1.07→1.09) | 9.14 nc | khác giới | ✅ ĐẠT |
| H→D (1.09→1.10) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→H (1.10→1.11) | 6.42 nc | cùng giới | ✅ ĐẠT |
| H→D (1.11→2.04) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→H (2.04→2.05) | 6.42 nc | cùng giới | ✅ ĐẠT |
| H→C (2.05→2.06) | 10.55 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 10.55 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→2.08) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→H (2.08→2.09) | 6.42 nc | cùng giới | ✅ ĐẠT |
| H→C (2.09→2.10) | 10.55 nc | khác giới | ✅ ĐẠT |
| C→H (2.10→2.11) | 10.55 nc | khác giới | ✅ ĐẠT |
| H→D (2.11→3.05) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→H (3.05→3.06) | 6.42 nc | cùng giới | ✅ ĐẠT |
| H→C (3.06→3.07) | 10.55 nc | khác giới | ✅ ĐẠT |
| C→H (3.07→3.08) | 10.55 nc | khác giới | ✅ ĐẠT |
| H→C (3.08→3.09) | 10.55 nc | khác giới | ✅ ĐẠT |
| C→H (3.09→3.10) | 10.55 nc | khác giới | ✅ ĐẠT |
| H→D (3.10→4.03) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→H (4.03→4.04) | 6.42 nc | cùng giới | ✅ ĐẠT |
| H→N2 (4.04→4.05) | 14.22 nc | khác giới | ✅ ĐẠT |
| N2→H (4.05→4.07) | 14.22 nc | khác giới | ✅ ĐẠT |
| H→D (4.07→4.08) | 6.42 nc | cùng giới | ✅ ĐẠT |
| D→C (4.08→4.09) | 16.97 nc | khác giới | ✅ ĐẠT |
| C→H (4.09→4.10) | 10.55 nc | khác giới | ✅ ĐẠT |
| H→C (4.10→5.03) | 10.55 nc | khác giới | ✅ ĐẠT |
| C→D (5.03→5.04) | 16.97 nc | khác giới | ✅ ĐẠT |
| D→H (5.04→5.05) | 6.42 nc | cùng giới | ✅ ĐẠT |

## 3.4 Xử lý G9 — G14(b): sinh nhiều take, chọn take có F0 vượt ngưỡng

**Bối cảnh:** G14 yêu cầu xét *mọi cặp vai nói liền kề* kể cả khác giới, đo F0 trên **bản đọc Higgs** (tiêu chuẩn #52).

**Cách xử lý (G14 b — không cần người dùng duyệt):** sinh nhiều take **cùng giọng mẫu** (N2_JA / C_JA / H_JA) rồi chọn take có F0 vượt ngưỡng ⇒ **không đổi vai, không đổi giọng mẫu ⇒ không phá G8**. Take chỉ được nhận sau khi đã đo M3b + CER + UTMOS (không nhận take chưa đo).

| Câu | Vai | F0 cũ → mới (Hz) | CER cũ → mới | M3b | MOS |
|---|---|---:|---:|---|---:|
| 1.08#1 | N2 | 275.9 → **275.9** | 2.56% → 1.28% | OK | 2.69 |
| 1.08#2 | N2 | 275.9 → **268.2** | 9.76% → 9.76% | OK | 2.82 |
| 1.08#3 | N2 | 282.4 → **289.2** | 1.52% → 0.00% | OK | 3.07 |
| 1.08#4 | N2 | 275.9 → **275.9** | 7.35% → 5.88% | OK | 3.00 |
| 1.08#5 | N2 | 279.1 → **289.2** | 7.81% → 9.38% | OK | 2.96 |
| 1.09#3 | C | 218.2 → **212.4** | 8.93% → 7.14% | OK | 3.54 |
| 1.09#5 | C | 228.6 → **218.2** | 1.22% → 1.22% | OK | 3.29 |
| 1.09#6 | C | 216.2 → **216.2** | 10.13% → 8.86% | NGHE | 2.96 |
| 2.03#2 | C | 214.3 → **208.7** | 2.63% → 2.63% | OK | 3.62 |
| 2.03#4 | C | 229.7 → **216.2** | 10.67% → 8.00% | OK | 3.36 |
| 2.03#5 | C | 218.2 → **214.3** | 14.08% → 9.86% | OK | 3.66 |
| 2.07#4 | C | 212.4 → **201.7** | 9.52% → 9.52% | OK | 3.21 |
| 2.07#7 | C | 224.3 → **220.2** | 11.43% → 5.71% | NGHE | 3.42 |
| 3.04#6 | C | 208.7 → **201.7** | 12.50% → 11.11% | OK | 3.15 |
| 3.04#8 | C | 220.2 → **206.9** | 2.56% → 2.56% | NGHE | 3.71 |
| 3.04#9 | C | 220.2 → **214.3** | 10.77% → 10.77% | OK | 3.42 |
| 3.07#3 | N2 | 269.7 → **275.9** | 11.29% → 4.84% | OK | 2.64 |
| 3.07#4 | N2 | 279.1 → **285.7** | 4.76% → 6.35% | OK | 2.63 |
| 3.07#5 | N2 | 272.7 → **275.9** | 7.46% → 5.97% | OK | 3.17 |
| 3.07#6 | N2 | 296.3 → **303.8** | 6.90% → 6.90% | OK | 3.16 |
| 4.05#3 | C | 222.2 → **210.5** | 15.00% → 12.50% | OK | 3.56 |
| 4.05#6 | C | 228.6 → **216.2** | 9.76% → 7.32% | OK | 3.67 |
| 5.04#3 | C | 226.4 → **213.3** | 6.00% → 6.00% | OK | 3.73 |
| 5.04#6 | C | 230.8 → **224.3** | 6.33% → 5.06% | OK | 3.21 |
| 5.04#7 | C | 216.2 → **212.4** | 2.82% → 1.41% | OK | 3.73 |
| 5.04#9 | C | 230.8 → **214.3** | 7.94% → 7.94% | OK | 2.70 |
| 5.05#1 | N2 | 289.2 → **289.2** | 4.82% → 4.82% | NGHE | 2.97 |
| 5.05#2 | N2 | 296.3 → **292.7** | 9.86% → 9.86% | OK | 2.58 |
| 5.05#3 | N2 | 282.4 → **292.7** | 6.49% → 6.49% | OK | 2.75 |
| 5.05#4 | N2 | 282.4 → **285.7** | 1.41% → 1.41% | OK | 2.63 |
| 5.05#5 | N2 | 272.7 → **282.4** | 9.46% → 6.76% | OK | 3.24 |
| 5.06#7 | H | 109.8 → **123.4** | 0.00% → 10.00% | OK | 2.90 |

## 3.5 Kiểm soát lỗi đầu-câu & đọc thừa từ (M3d · M3e · M3f · M3h)

**Vì sao cần riêng một mục:** Higgs Audio v3 đôi khi **cắt mất âm đầu của từ đầu tiên**; Whisper **tự điền chỉnh** từ bị cắt theo ngữ cảnh ⇒ **CER = 0 %**, **M3b = OK** ⇒ không phép đo văn bản nào bắt được ⇒ phải NGHE THẬT phần đầu câu.

**M3h — lớp lỗi mới phát hiện 08/12/2026:** khi lỗi cắt rơi đúng **ranh giới từ** ("The moment…" → "moment…") thì âm đầu nghe vẫn **trọn vẹn** (đầu của một từ) ⇒ câu hỏi "âm đầu có bị cắt giữa từ không?" trả lời **OK** ⇒ lọt vào master. Phép đo bắt được là **hỏi thẳng từ đầu tiên của kịch bản có mặt ở đầu audio không** (`HAS_WORD`), kèm **căn chỉnh vị trí** chép nguyên văn với kịch bản (offset > 0 ⇒ đầu bị cắt).

| Ngôn ngữ | Câu quét | Nghi vấn đọc thừa ở đuôi (M3d/M3f) | Đầu câu bị cắt — phát hiện (v2) | Take sinh lại (v9) | Take nhận (v9) | Còn lại → v10 |
|---|---:|---:|---:|---:|---:|---:|
| Tiếng Việt | 240 | 1 | 117 | 117 | 39 | 78 |
| Tiếng Anh | 240 | 1 | 28 | 50 | 14 | 36 |
| Tiếng Nhật | 240 | 0 | 73 | 89 | 26 | 63 |

**Nghi vấn đọc thừa ở đuôi:** đã xác minh bằng nghe thật là **lỗi ASR**, không phải lỗi thành phẩm (JA 0 · VI 1 ("bốn"→"dreamturd") · EN 1 (ASR thêm " in tia")) ⇒ **0 lỗi đọc thừa thật**.

**Phương pháp (đã hiệu chuẩn):** nghe **toàn câu** và bắt model *chép nguyên văn* ⇒ phần đầu bị cắt lộ rõ (model phải nói ra đoạn vần: "…しんが", "…ưới", "…uing"); câu bị bộ lọc an toàn chặn thì dùng **crop 2,5 s đầu**; phép đo **tất định** bằng Whisper chạy local trên crop (`.work/_t43_whisper_head.py`) là chuẩn quyết định.

**Tiêu chí nhận take mới (M3g + M3h):** *2 lần nghe độc lập, cả 2 lần đều* **(a) âm đầu không bị cắt giữa từ (ONSET = OK)** *và* **(b) từ đầu tiên của kịch bản có mặt ở đầu audio (HAS_WORD = YES)**. Take không đạt đủ 2 điều kiện ⇒ **giữ bản gốc**, không thay thế.

**Bài học đã ghi vào `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` (M3g):** phán đoán "đầu câu có bị cắt không" bằng model đa phương thức **không đáng tin** — cùng một file, cùng prompt, hai lần cho kết quả ngược nhau. Không được kết luận lỗi đầu-câu chỉ từ lời model. (M3h): vì vậy phải hỏi **hiện trạng cụ thể** (từ đầu tiên có mặt không) chứ không hỏi "có bị cắt không" — và **hai phép đo độc lập phải cùng kết luận**.


## 4. Tài sản xuất bản

- **Tiếng Việt:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.mp3` · `Tap43_master.wav` · `Tap43.srt` · `CanNghe_Tap43_higgs.md`
- **Tiếng Anh:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/Tap43_EN_master.mp3` · `Tap43_EN_master.wav` · `Tap43_EN.srt` · `CanNghe_Tap43_EN_higgs.md`
- **Tiếng Nhật:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/Tap43_JA_master.mp3` · `Tap43_JA_master.wav` · `Tap43_JA.srt` · `CanNghe_Tap43_JA_higgs.md`

## 5. Hạn chế đã biết

- **UTMOS bản tiếng Việt: TB 2.63 / 5,0 (< ngưỡng 3,0).** Nguyên nhân là **bộ giọng mẫu** `assets/voice_ref_voxcpm2*` (C_NEW_alto-brisk TB 2,26 · H TB 2,51), không phải lỗi dựng: Tập 42 dùng đúng bộ giọng mẫu này và đo được **2,61** (đã giao). Chạy multi-take cho câu MOS < 2,5 dự kiến nâng được ~0,2–0,3 nhưng khó đạt 3,0; đạt 3,0 bắt buộc phải đổi bộ giọng mẫu ⇒ vi phạm G8/G13 ⇒ **cần người dùng duyệt**.
- **CER bản tiếng Nhật có sàn ~9–10%** do Whisper phiên âm kanji/kana khác chữ kịch bản; mức này khớp baseline Tập 42 (median 9,84%). Ngưỡng multi-take JA là 15% — đã chạy 2 vòng take, không sinh lại hàng loạt (A15).
- **CER bản tiếng Việt là CẬN TRÊN** (A15): Whisper Base cắt mất âm tiết đầu ở file ngắn; ngưỡng multi-take VI là 15% — chỉ sinh lại câu có vấn đề thật, không sinh lại hàng loạt.
- **N2 của Tập 43 là Daniel Cravinhos (giọng nam trong hướng dẫn kịch bản) nhưng dùng chung clip N2 (`W5_HIGH` VI / `N2_*` EN-JA) với Tập 41/42** để giữ nhất quán diện mạo kênh. Đổi giọng mẫu cần người dùng duyệt (L4 + G8/G13) ⇒ giữ nguyên, ghi rõ hạn chế này.

## 6. Tồn đọng đã biết — đã dừng theo yêu cầu người dùng (08/12/2026)

Các mục dưới đây **đã được đo và xác nhận**, nhưng **không sửa** vì người dùng yêu cầu dừng toàn bộ và xuất file master. Số đo dưới đây là số đo thật trên master đã giao, không phải suy đoán.

### 6.1 Câu lỗi M3b còn lại trong master

| Ngôn ngữ | Câu | Hiện trạng đã đo |
|---|---|---|
| Tiếng Việt | `2.08#2` | có lời 61 % — câu dài bị cắt giữa chừng |
| Tiếng Việt | `4.03#8` | có lời 69 % |
| Tiếng Việt | `4.09#9` | câm giữa câu 1,9 s |
| Tiếng Việt | `4.03#4` | Whisper chép được 1 ký tự (CER 99,2 %) nhưng audio vẫn có năng lượng bình thường (−17,3 dB, 8,44 s) ⇒ nghi vấn **âm thanh đầu câu**, **không** kết luận "thiếu chữ" (A15) |
| Tiếng Nhật | `3.07#2` | có lời 64 %, có sẵn từ trước |

### 6.2 Lỗi đầu-câu (M3h) còn lại trong master EN — 22/240 câu

- Cổng quét M3h trên master EN: **218/240 câu sạch · 22 câu còn lỗi đầu-câu** (2 lần nghe độc lập, cùng kết luận).
- Danh sách 22 câu: `.work/_t43_headfail_en.txt`.
- **Take sinh lại cho 22 câu này đã chuẩn bị sẵn** tại `.work/audio_s_higgs_EN_t43_var12/` — **chưa nghe kiểm, chưa nhận**, không đưa vào master (đúng nguyên tắc M3g+M3h: chỉ nhận take đạt `ONSET=OK` **và** `HAS_WORD=YES` ở **cả 2 vòng**; take không đạt ⇒ giữ bản gốc, không ghi đè).

### 6.3 Quét M3h cho JA/VI — chưa chạy

Cổng quét đầu-câu cho **JA và VI đã bị dừng** theo yêu cầu người dùng ⇒ **chưa có số liệu** lỗi đầu-câu còn lại cho hai ngôn ngữ này. Cột "Đầu câu bị cắt — phát hiện (v2)" ở bảng §3.5 là số lúc quét **take**, không phải số lỗi còn lại trong master.

### 6.4 Điều kiện khởi động lại (nếu cần sửa)

1. Quét đầu-câu: `python .work/_t43_head_sweep.py ja` rồi `vi` — **tuần tự** (connector bị giới hạn mạnh khi gọi song song: 3 s/câu tuần tự vs 23 s/câu khi chạy 3 ngôn ngữ cùng lúc).
2. Nghe kiểm take `var12` (EN, 22 câu) theo M3g+M3h; nhận take đạt, giữ bản gốc cho take không đạt.
3. Sinh take cho 5 câu M3b ở bảng 6.1.
4. Dựng lại 3 master + chạy lại toàn bộ cổng QC (CER · UTMOS · G9 · A13 · M3b · V4) và cập nhật báo cáo này.
