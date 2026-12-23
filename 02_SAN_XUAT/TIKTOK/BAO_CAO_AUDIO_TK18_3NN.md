# BÁO CÁO ÂM THANH — TikTok Tập 18 (VI · EN · JA)

*Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk18-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP18*.md` + `SPEC_AUDIO_CLIP_TAP18.json` — 6 clip.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 51 | 51 | 0 | **0** | 0 | 0 | 0 | **6/6** |
| EN | 51 | 50 | 1 | **1** | 0 | 1 | 0 | **6/6** |
| JA | 51 | 41 | 10 | **4** | 0 | 10 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, hoặc số viết bằng chữ ↔ chữ số: “June ninth” ↔ “June 9th”, “twenty twenty” ↔ “2020”), không phải đọc sai — xem mục 8.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 67.99 s | -16.0 | -2.3 dBFS | 4.6 | 0 | ✅ ĐẠT |
| VI | TK2 | 58.43 s | -16.1 | -2.3 dBFS | 4.9 | 0 | ✅ ĐẠT |
| VI | TK3 | 57.4 s | -16.0 | -2.6 dBFS | 3.5 | 0 | ✅ ĐẠT |
| VI | TK4 | 59.89 s | -16.1 | -1.7 dBFS | 3.6 | 0 | ✅ ĐẠT |
| VI | TK5 | 64.09 s | -16.1 | -1.9 dBFS | 4.5 | 0 | ✅ ĐẠT |
| VI | TK6 | 57.8 s | -16.0 | -2.1 dBFS | 4.6 | 0 | ✅ ĐẠT |
| EN | TK1 | 51.96 s | -15.9 | -1.8 dBFS | 3.0 | 0 | ✅ ĐẠT |
| EN | TK2 | 47.08 s | -16.0 | -1.5 dBFS | 2.4 | 0 | ✅ ĐẠT |
| EN | TK3 | 46.72 s | -16.0 | -1.5 dBFS | 2.5 | 0 | ✅ ĐẠT |
| EN | TK4 | 52.17 s | -15.9 | -1.6 dBFS | 2.8 | 0 | ✅ ĐẠT |
| EN | TK5 | 48.94 s | -16.0 | -1.5 dBFS | 2.5 | 0 | ✅ ĐẠT |
| EN | TK6 | 46.68 s | -15.9 | -1.6 dBFS | 3.0 | 0 | ✅ ĐẠT |
| JA | TK1 | 61.88 s | -16.0 | -2.4 dBFS | 4.7 | 0 | ✅ ĐẠT |
| JA | TK2 | 54.97 s | -16.0 | -2.4 dBFS | 5.8 | 0 | ✅ ĐẠT |
| JA | TK3 | 57.5 s | -16.0 | -2.9 dBFS | 4.1 | 0 | ✅ ĐẠT |
| JA | TK4 | 64.29 s | -16.0 | -2.3 dBFS | 5.1 | 0 | ✅ ĐẠT |
| JA | TK5 | 64.96 s | -16.0 | -2.6 dBFS | 5.6 | 0 | ✅ ĐẠT |
| JA | TK6 | 57.57 s | -16.0 | -2.6 dBFS | 4.5 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.45 | ✅ |
| C-H | 9.23 | ✅ |
| C-N | 1.96 | ⚠ dưới 4 nc |
| D-H | 5.22 | ✅ |
| D-N | 12.49 | ✅ |
| H-N | 7.27 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N = 1.96 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 124.0 Hz · D 91.7 Hz · C 211.3 Hz · N 188.7 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.79 | ✅ |
| C-H | 9.69 | ✅ |
| C-N | 0.37 | ⚠ dưới 4 nc |
| D-H | 6.1 | ✅ |
| D-N | 15.42 | ✅ |
| H-N | 9.32 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N = 0.37 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 116.2 Hz · N 199.1 Hz · D 81.7 Hz · C 203.4 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 17.06 | ✅ |
| C-H | 10.13 | ✅ |
| C-N | 0.88 | ⚠ dưới 4 nc |
| D-H | 6.92 | ✅ |
| D-N | 16.18 | ✅ |
| H-N | 9.26 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N = 0.88 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 126.2 Hz · D 84.6 Hz · C 226.6 Hz · N 215.4 Hz

## 4. Ghi chú BGM

| Clip | BGM gốc (SPEC) | File dùng thực tế |
|---|---|---|
| VI TK1 | `bgm_tension_pulse.mp3` | `bgm_sub_drone.mp3` |
| VI TK2 | `bgm_dark_investigation.mp3` | `bgm_ambient_deep.mp3` |
| VI TK3 | `bgm_psychological_drone.mp3` | `bgm_cello_sad_v2.mp3` |
| VI TK4 | `bgm_acid_drone.mp3` | `bgm_church_organ.mp3` |
| VI TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad.mp3` |
| VI TK6 | `bgm_reflective_outro.mp3` | `bgm_piano_warm.mp3` |
| EN TK1 | `bgm_tension_pulse.mp3` | `bgm_sub_drone.mp3` |
| EN TK2 | `bgm_dark_investigation.mp3` | `bgm_ambient_deep.mp3` |
| EN TK3 | `bgm_psychological_drone.mp3` | `bgm_cello_sad_v2.mp3` |
| EN TK4 | `bgm_acid_drone.mp3` | `bgm_church_organ.mp3` |
| EN TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad.mp3` |
| EN TK6 | `bgm_reflective_outro.mp3` | `bgm_piano_warm.mp3` |
| JA TK1 | `bgm_tension_pulse.mp3` | `bgm_sub_drone.mp3` |
| JA TK2 | `bgm_dark_investigation.mp3` | `bgm_ambient_deep.mp3` |
| JA TK3 | `bgm_psychological_drone.mp3` | `bgm_cello_sad_v2.mp3` |
| JA TK4 | `bgm_acid_drone.mp3` | `bgm_church_organ.mp3` |
| JA TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad.mp3` |
| JA TK6 | `bgm_reflective_outro.mp3` | `bgm_piano_warm.mp3` |

> ⚠ Một số file BGM trong SPEC **chưa có trong `assets/bgm`** ⇒ đã map sang track có sẵn gần cảm xúc nhất (người dùng duyệt 19/12/2026). Cột giữa là tên trong SPEC, cột cuối là file thực sự đã trộn.

## 5. Cần nghe

- **VI**: `CanNghe_TK18_VI.md`
- **EN**: `CanNghe_TK18_EN.md`
- **JA**: `CanNghe_TK18_JA.md`

## 6. Vai phụ

- **VI**: **N** = Nhân chứng — bà Kay Woodcock (bà nội của JJ Vallow, nữ) — xuất hiện tại `TK1.01#4`
- **EN**: **N** = Nhân chứng — bà Kay Woodcock (bà nội của JJ Vallow, nữ) — xuất hiện tại `TK1.01#4`
- **JA**: **N** = Nhân chứng — bà Kay Woodcock (bà nội của JJ Vallow, nữ) — xuất hiện tại `TK1.01#4`

| Ngôn ngữ | N1 | N2 | N |
|---|---|---|---|
| VI | `W6_LOW.wav` | `W5_HIGH.wav` | `W6_LOW.wav` (Tập 18) |
| EN | `N1_EN.wav` | `N2_EN.wav` | `N1_EN.wav` (Tập 18) |
| JA | `N1_JA.wav` | `N2_JA.wav` | `N1_JA.wav` (Tập 18) |

## 7. Câu cần nghe xác nhận (lỗi đọc thật)

### EN

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK2.01#4 | D | 13.3 % | Scene analysis allowed us to clearly separate the perpetrators' modus operandi from their  |  Scene analysis allowed us to clearly separate the perpetrator's modus operandi  |

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK5.01#3 | D | 14.3 % | スティーブン・ボイス判事は、最後まで反省を見せない被告の頑なな態度への憤りを隠さなかった。 | スティーブンボイス判事は最後まで反省を見せない被告のガンナな態度への行き通りを隠さなかった |
| TK2.01#1 | H | 12.8 % | アイダホ州の農村の早朝、数十台のパトカーとFBIが突如として静かな農場を封鎖した。 | 間補修の農村の早朝数十台のパトカーとFBIが突如として静かな農場を封鎖した |
| TK5.01#2 | H | 22.2 % | 二千二十三年五月十二日、陪審員はローリ・ヴァロウに対し、起訴されたすべての罪状で有罪を評決した。 | 2023年5月12日配信員はローリバローに対し起訴された全ての罪状で有罪を表決した |
| TK5.01#8 | H | 12.5 % | 刑務所と死刑囚監房の鉄扉は、ローリ・ヴァロウとチャド・デイベルの背後で永遠に閉じられた。 | 刑務所と死刑囚官房の鉄柱はローリバローとチャドデイベルの背後で永遠に閉じられた |

## 8. Câu bị đánh dấu FLAG do ASR viết khác chính tả (KHÔNG phải lỗi đọc)

### JA

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | ヤンバライズ第18話 完全な記録はプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | ヤンバライズ第18話 完全な記録はプロフィールのリンクから |
| TK3.01#8 | TK3 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | アンベライズ第18話 完全な記録はプロフィールのリンクから |
| TK5.01#9 | TK5 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | アンバラアイズ 第18話 完全な記録はプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | アンバラアイズ 第18話 完全な記録はプロフィールのリンクから |
| TK4.01#9 | TK4 | H | 31.0 % | 0.0 % | Amber Eyes 第十八話。完全な記録はプロフィールのリンクから。 | アンバライズ 第18話 完全な記録はプロフィールのリンクから |

- Whisper viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, số viết bằng chữ ↔ chữ số ở EN) ⇒ **không phải lỗi đọc**.

## 9. Clip ngắn hơn 45 s

Không có clip nào dưới 45 s.


## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK18_VI.md` / `CanNghe_TK18_EN.md` / `CanNghe_TK18_JA.md`.
- [ ] Nghe các câu lỗi đọc thật ở mục 7. Vòng 2: **4 câu** được thay bằng take khác đạt cổng (xem mục 3 và `regen_selection_tk18.json`).
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.