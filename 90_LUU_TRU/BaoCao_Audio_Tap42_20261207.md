# BÁO CÁO AUDIO TẬP 42 · TSUTOMU MIYAZAKI (VI / EN / JA)

**Ngày:** 2026-12-07 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · **Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design)

## 1. Tóm tắt cổng chất lượng

| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | M3b |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| Tiếng Việt | 211 | 10.76% | 10.70% | 25.8% | 2.61 | -16.2 | -1.7 | 3.3 | 2060 s | ✅ | ✅ | ✅ |
| Tiếng Anh | 211 | 0.00% | 0.70% | 5.8% | 3.42 | -16.2 | -1.6 | 3.3 | 1692 s | ✅ | ✅ | ✅ |
| Tiếng Nhật | 221 | 9.84% | 10.00% | 23.1% | 3.03 | -16.2 | -1.7 | 4.1 | 2143 s | ✅ | ✅ | ✅ |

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

- **Số câu:** 211 · **Thời lượng master:** 2059.7 s (~34.3 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2 (H, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03, W6_LOW, W5_HIGH)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 121.8, 'D': 86.3, 'N2': 282.4, 'C': 206.9, 'N1': 181.1}
- **CER:** median 10.76% · mean 10.70% · max 25.8% (ngưỡng kích hoạt multi-take 15%)
- **UTMOSv2 MOS:** TB 2.61 / 5.0 (min 1.46 · max 3.57)
- **M3b:** 211 câu · {'OK': 211, 'NGHE': 0, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 4.42, D 3.89, H 3.42, N1 3.93, N2 3.60
- **A13:** trung vị nghỉ 0.75 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.05) | 5.96 nc | cùng giới | ✅ ĐẠT |
| D→H (1.05→1.07) | 5.96 nc | cùng giới | ✅ ĐẠT |
| H→N2 (1.07→1.08) | 14.55 nc | khác giới | ✅ ĐẠT |
| N2→C (1.08→1.09) | 5.38 nc | cùng giới | ✅ ĐẠT |
| C→H (1.09→1.10) | 9.17 nc | khác giới | ✅ ĐẠT |
| H→C (1.10→2.03) | 9.17 nc | khác giới | ✅ ĐẠT |
| C→H (2.03→2.05) | 9.17 nc | khác giới | ✅ ĐẠT |
| H→D (2.05→2.06) | 5.96 nc | cùng giới | ✅ ĐẠT |
| D→C (2.06→2.07) | 15.13 nc | khác giới | ✅ ĐẠT |
| C→H (2.07→2.08) | 9.17 nc | khác giới | ✅ ĐẠT |
| H→D (2.08→3.03) | 5.96 nc | cùng giới | ✅ ĐẠT |
| D→C (3.03→3.04) | 15.13 nc | khác giới | ✅ ĐẠT |
| C→H (3.04→3.06) | 9.17 nc | khác giới | ✅ ĐẠT |
| H→N2 (3.06→3.07) | 14.55 nc | khác giới | ✅ ĐẠT |
| N2→D (3.07→3.08) | 20.51 nc | khác giới | ✅ ĐẠT |
| D→H (3.08→3.09) | 5.96 nc | cùng giới | ✅ ĐẠT |
| H→N1 (3.09→4.03) | 6.87 nc | khác giới | ✅ ĐẠT |
| N1→D (4.03→4.04) | 12.83 nc | khác giới | ✅ ĐẠT |
| D→C (4.04→4.05) | 15.13 nc | khác giới | ✅ ĐẠT |
| C→H (4.05→4.06) | 9.17 nc | khác giới | ✅ ĐẠT |
| H→D (4.06→5.03) | 5.96 nc | cùng giới | ✅ ĐẠT |
| D→C (5.03→5.04) | 15.13 nc | khác giới | ✅ ĐẠT |
| C→N2 (5.04→5.05) | 5.38 nc | cùng giới | ✅ ĐẠT |
| N2→H (5.05→5.06) | 14.55 nc | khác giới | ✅ ĐẠT |

## 3.2 Tiếng Anh

- **Số câu:** 211 · **Thời lượng master:** 1691.5 s (~28.2 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2_en (H_EN, D_EN, C_EN, N1_EN, N2_EN)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 111.6, 'D': 83.1, 'N2': 235.3, 'C': 184.6, 'N1': 163.3}
- **CER:** median 0.00% · mean 0.70% · max 5.8% (ngưỡng kích hoạt multi-take 2%)
- **UTMOSv2 MOS:** TB 3.42 / 5.0 (min 2.14 · max 4.18)
- **M3b:** 211 câu · {'OK': 210, 'NGHE': 1, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 2.56, D 2.36, H 2.84, N1 3.26, N2 2.74
- **A13:** trung vị nghỉ 0.65 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.05) | 5.11 nc | cùng giới | ✅ ĐẠT |
| D→H (1.05→1.07) | 5.11 nc | cùng giới | ✅ ĐẠT |
| H→N2 (1.07→1.08) | 12.91 nc | khác giới | ✅ ĐẠT |
| N2→C (1.08→1.09) | 4.20 nc | cùng giới | ✅ ĐẠT |
| C→H (1.09→1.10) | 8.71 nc | khác giới | ✅ ĐẠT |
| H→C (1.10→2.03) | 8.71 nc | khác giới | ✅ ĐẠT |
| C→H (2.03→2.05) | 8.71 nc | khác giới | ✅ ĐẠT |
| H→D (2.05→2.06) | 5.11 nc | cùng giới | ✅ ĐẠT |
| D→C (2.06→2.07) | 13.82 nc | khác giới | ✅ ĐẠT |
| C→H (2.07→2.08) | 8.71 nc | khác giới | ✅ ĐẠT |
| H→D (2.08→3.03) | 5.11 nc | cùng giới | ✅ ĐẠT |
| D→C (3.03→3.04) | 13.82 nc | khác giới | ✅ ĐẠT |
| C→H (3.04→3.06) | 8.71 nc | khác giới | ✅ ĐẠT |
| H→N2 (3.06→3.07) | 12.91 nc | khác giới | ✅ ĐẠT |
| N2→D (3.07→3.08) | 18.01 nc | khác giới | ✅ ĐẠT |
| D→H (3.08→3.09) | 5.11 nc | cùng giới | ✅ ĐẠT |
| H→N1 (3.09→4.03) | 6.58 nc | khác giới | ✅ ĐẠT |
| N1→D (4.03→4.04) | 11.69 nc | khác giới | ✅ ĐẠT |
| D→C (4.04→4.05) | 13.82 nc | khác giới | ✅ ĐẠT |
| C→H (4.05→4.06) | 8.71 nc | khác giới | ✅ ĐẠT |
| H→D (4.06→5.03) | 5.11 nc | cùng giới | ✅ ĐẠT |
| D→C (5.03→5.04) | 13.82 nc | khác giới | ✅ ĐẠT |
| C→N2 (5.04→5.05) | 4.20 nc | cùng giới | ✅ ĐẠT |
| N2→H (5.05→5.06) | 12.91 nc | khác giới | ✅ ĐẠT |

## 3.3 Tiếng Nhật

- **Số câu:** 221 · **Thời lượng master:** 2142.8 s (~35.7 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2_ja (H_JA, D_JA, C_JA, N1_JA, N2_JA)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 121.8, 'D': 85.4, 'N2': 285.7, 'C': 224.3, 'N1': 206.0}
- **CER:** median 9.84% · mean 10.00% · max 23.1% (ngưỡng kích hoạt multi-take 15%)
- **UTMOSv2 MOS:** TB 3.03 / 5.0 (min 2.14 · max 3.91)
- **M3b:** 221 câu · {'OK': 200, 'NGHE': 21, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 0.31, D 0.31, H 0.34, N1 0.34, N2 0.30
- **A13:** trung vị nghỉ 0.65 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.05) | 6.15 nc | cùng giới | ✅ ĐẠT |
| D→H (1.05→1.07) | 6.15 nc | cùng giới | ✅ ĐẠT |
| H→N2 (1.07→1.08) | 14.76 nc | khác giới | ✅ ĐẠT |
| N2→C (1.08→1.09) | 4.19 nc | cùng giới | ✅ ĐẠT |
| C→H (1.09→1.10) | 10.57 nc | khác giới | ✅ ĐẠT |
| H→C (1.10→2.03) | 10.57 nc | khác giới | ✅ ĐẠT |
| C→H (2.03→2.05) | 10.57 nc | khác giới | ✅ ĐẠT |
| H→D (2.05→2.06) | 6.15 nc | cùng giới | ✅ ĐẠT |
| D→C (2.06→2.07) | 16.72 nc | khác giới | ✅ ĐẠT |
| C→H (2.07→2.08) | 10.57 nc | khác giới | ✅ ĐẠT |
| H→D (2.08→3.03) | 6.15 nc | cùng giới | ✅ ĐẠT |
| D→C (3.03→3.04) | 16.72 nc | khác giới | ✅ ĐẠT |
| C→H (3.04→3.06) | 10.57 nc | khác giới | ✅ ĐẠT |
| H→N2 (3.06→3.07) | 14.76 nc | khác giới | ✅ ĐẠT |
| N2→D (3.07→3.08) | 20.91 nc | khác giới | ✅ ĐẠT |
| D→H (3.08→3.09) | 6.15 nc | cùng giới | ✅ ĐẠT |
| H→N1 (3.09→4.03) | 9.09 nc | khác giới | ✅ ĐẠT |
| N1→D (4.03→4.04) | 15.24 nc | khác giới | ✅ ĐẠT |
| D→C (4.04→4.05) | 16.72 nc | khác giới | ✅ ĐẠT |
| C→H (4.05→4.06) | 10.57 nc | khác giới | ✅ ĐẠT |
| H→D (4.06→5.03) | 6.15 nc | cùng giới | ✅ ĐẠT |
| D→C (5.03→5.04) | 16.72 nc | khác giới | ✅ ĐẠT |
| C→N2 (5.04→5.05) | 4.19 nc | cùng giới | ✅ ĐẠT |
| N2→H (5.05→5.06) | 14.76 nc | khác giới | ✅ ĐẠT |

## 3.4 Xử lý G9 cho JA — G14(b): sinh nhiều take, chọn take có F0 vượt ngưỡng

**Bối cảnh:** G14 yêu cầu xét *mọi cặp vai nói liền kề* kể cả khác giới, đo F0 trên **bản đọc Higgs** (tiêu chuẩn #52). Bản JA đầu tiên trượt 2 cặp nữ↔nữ: `N2→C` (1.08→1.09) và `C→N2` (5.04→5.05) vì F0 trung vị N2_JA (279,1 Hz) chỉ cách C_JA (228,6 Hz) **3,46 nửa cung** (< 4,0).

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

## 4. Tài sản xuất bản

- **Tiếng Việt:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42/xuat_ban/Tap42_master.mp3` · `Tap42_master.wav` · `Tap42.srt` · `CanNghe_Tap42_higgs.md`
- **Tiếng Anh:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42_EN/xuat_ban/Tap42_EN_master.mp3` · `Tap42_EN_master.wav` · `Tap42_EN.srt` · `CanNghe_Tap42_EN_higgs.md`
- **Tiếng Nhật:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42_JA/xuat_ban/Tap42_JA_master.mp3` · `Tap42_JA_master.wav` · `Tap42_JA.srt` · `CanNghe_Tap42_JA_higgs.md`

## 5. Hạn chế đã biết

- **UTMOS bản tiếng Việt: TB 2.61 / 5,0 (< ngưỡng 3,0).** Nguyên nhân là **bộ giọng mẫu** `assets/voice_ref_voxcpm2*` (C_NEW_alto-brisk TB 2,26 · H TB 2,51), không phải lỗi dựng: Tập 41 dùng đúng bộ giọng mẫu này và đo được **2,65** (đã giao). Chạy multi-take cho câu MOS < 2,5 dự kiến nâng được ~0,2–0,3 nhưng khó đạt 3,0; đạt 3,0 bắt buộc phải đổi bộ giọng mẫu ⇒ vi phạm G8/G13 ⇒ **cần người dùng duyệt**.
- **CER bản tiếng Nhật có sàn ~9–10%** do Whisper phiên âm kanji/kana khác chữ kịch bản; mức này khớp baseline Tập 41 (median 9,52%). Ngưỡng multi-take JA là 15% — đã chạy 2 vòng take, không sinh lại hàng loạt (A15).
- **F0 trung vị vai C của JA đã hạ** để mở khoảng cách với N2 (xem 3.4); hệ quả: C_JA và N1_JA gần nhau hơn — chưa có cặp N1↔C liền kề trong tập 42, nhưng cần kiểm lại nếu kịch bản đổi thứ tự vai.
