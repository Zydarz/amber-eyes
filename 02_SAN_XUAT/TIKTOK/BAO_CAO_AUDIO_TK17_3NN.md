# BÁO CÁO ÂM THANH — TikTok Tập 17 (VI · EN · JA)

*Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk17-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP17*.md` + `SPEC_AUDIO_CLIP_TAP17.json` — 6 clip.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 51 | 49 | 2 | **1** | 0 | 1 | 1 | **6/6** |
| EN | 51 | 49 | 2 | **1** | 0 | 2 | 1 | **6/6** |
| JA | 51 | 39 | 12 | **6** | 0 | 11 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, hoặc số viết bằng chữ ↔ chữ số: “June ninth” ↔ “June 9th”, “twenty twenty” ↔ “2020”), không phải đọc sai — xem mục 8.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 64.11 s | -16.1 | -1.7 dBFS | 4.9 | 0 | ✅ ĐẠT |
| VI | TK2 | 56.5 s | -16.0 | -2.2 dBFS | 4.0 | 0 | ✅ ĐẠT |
| VI | TK3 | 53.3 s | -16.0 | -1.5 dBFS | 4.9 | 0 | ✅ ĐẠT |
| VI | TK4 | 54.05 s | -16.1 | -1.9 dBFS | 3.0 | 0 | ✅ ĐẠT |
| VI | TK5 | 67.05 s | -16.1 | -2.7 dBFS | 3.2 | 0 | ✅ ĐẠT |
| VI | TK6 | 56.83 s | -16.1 | -1.8 dBFS | 5.2 | 0 | ✅ ĐẠT |
| EN | TK1 | 54.62 s | -15.9 | -2.0 dBFS | 2.3 | 0 | ✅ ĐẠT |
| EN | TK2 | 46.42 s | -16.0 | -1.5 dBFS | 3.4 | 0 | ✅ ĐẠT |
| EN | TK3 | 47.5 s | -16.0 | -2.1 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK4 | 53.28 s | -16.0 | -1.5 dBFS | 3.0 | 0 | ✅ ĐẠT |
| EN | TK5 | 50.55 s | -16.0 | -1.5 dBFS | 2.2 | 0 | ✅ ĐẠT |
| EN | TK6 | 46.5 s | -15.9 | -1.7 dBFS | 2.9 | 0 | ✅ ĐẠT |
| JA | TK1 | 71.96 s | -16.0 | -2.4 dBFS | 5.6 | 0 | ✅ ĐẠT |
| JA | TK2 | 58.9 s | -16.0 | -3.3 dBFS | 4.8 | 0 | ✅ ĐẠT |
| JA | TK3 | 64.42 s | -16.0 | -1.5 dBFS | 4.5 | 0 | ✅ ĐẠT |
| JA | TK4 | 71.83 s | -16.0 | -2.1 dBFS | 3.9 | 0 | ✅ ĐẠT |
| JA | TK5 | 66.54 s | -16.0 | -4.1 dBFS | 2.7 | 0 | ✅ ĐẠT |
| JA | TK6 | 60.44 s | -16.0 | -2.4 dBFS | 4.1 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.23 | ✅ |
| C-H | 9.73 | ✅ |
| C-N1 | 1.96 | ⚠ dưới 4 nc |
| C-N2 | 6.26 | ✅ |
| D-H | 5.5 | ✅ |
| D-N1 | 13.27 | ✅ |
| D-N2 | 21.49 | ✅ |
| H-N1 | 7.77 | ✅ |
| H-N2 | 16.0 | ✅ |
| N1-N2 | 8.22 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 1.96 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 120.2 Hz · N1 188.3 Hz · D 87.5 Hz · C 210.9 Hz · N2 302.8 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 13.85 | ✅ |
| C-H | 9.44 | ✅ |
| C-N1 | 0.66 | ⚠ dưới 4 nc |
| C-N2 | 4.42 | ✅ |
| D-H | 4.41 | ✅ |
| D-N1 | 13.18 | ✅ |
| D-N2 | 18.27 | ✅ |
| H-N1 | 8.77 | ✅ |
| H-N2 | 13.86 | ✅ |
| N1-N2 | 5.08 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 0.66 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 117.0 Hz · N1 194.2 Hz · D 90.7 Hz · C 201.8 Hz · N2 260.5 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 16.76 | ✅ |
| C-H | 10.1 | ✅ |
| C-N1 | 1.13 | ⚠ dưới 4 nc |
| C-N2 | 4.8 | ✅ |
| D-H | 6.67 | ✅ |
| D-N1 | 15.64 | ✅ |
| D-N2 | 21.57 | ✅ |
| H-N1 | 8.97 | ✅ |
| H-N2 | 14.9 | ✅ |
| N1-N2 | 5.93 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 1.13 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 128.3 Hz · N1 215.4 Hz · D 87.3 Hz · C 229.9 Hz · N2 303.4 Hz

## 4. Ghi chú BGM

| Clip | BGM gốc (SPEC) | File dùng thực tế |
|---|---|---|
| VI TK1 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| VI TK2 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| VI TK3 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| VI TK4 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| VI TK5 | `bgm_turpin_hope.mp3` | `bgm_piano_warm.mp3` |
| VI TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| EN TK1 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| EN TK2 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| EN TK3 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| EN TK4 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| EN TK5 | `bgm_turpin_hope.mp3` | `bgm_piano_warm.mp3` |
| EN TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| JA TK1 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| JA TK2 | `bgm_turpin_ambient.mp3` | `bgm_ambient_deep.mp3` |
| JA TK3 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| JA TK4 | `bgm_turpin_tension.mp3` | `bgm_sub_drone.mp3` |
| JA TK5 | `bgm_turpin_hope.mp3` | `bgm_piano_warm.mp3` |
| JA TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |

> ⚠ Một số file BGM trong SPEC **chưa có trong `assets/bgm`** ⇒ đã map sang track có sẵn gần cảm xúc nhất (người dùng duyệt 19/12/2026). Cột giữa là tên trong SPEC, cột cuối là file thực sự đã trộn.

## 5. Cần nghe

- **VI**: `CanNghe_TK17_VI.md`
- **EN**: `CanNghe_TK17_EN.md`
- **JA**: `CanNghe_TK17_JA.md`

## 6. Vai phụ

- **VI**: **N1** = Tổng đài viên 911 (nữ) — cô gái bị giam giữ cùng 12 anh chị em, **N2** = Đại diện y tế / người con trưởng thành (nữ) — xuất hiện tại `TK1.01#3`, `TK1.01#4`, `TK4.01#5`, `TK6.01#4`
- **EN**: **N1** = Tổng đài viên 911 (nữ) — cô gái bị giam giữ cùng 12 anh chị em, **N2** = Đại diện y tế / người con trưởng thành (nữ) — xuất hiện tại `TK1.01#3`, `TK1.01#4`, `TK4.01#5`, `TK6.01#4`
- **JA**: **N1** = Tổng đài viên 911 (nữ) — cô gái bị giam giữ cùng 12 anh chị em, **N2** = Đại diện y tế / người con trưởng thành (nữ) — xuất hiện tại `TK1.01#3`, `TK1.01#4`, `TK4.01#5`, `TK6.01#4`

| Ngôn ngữ | N1 | N2 | N |
|---|---|---|---|
| VI | `W6_LOW.wav` | `W5_HIGH.wav` | `W6_LOW.wav` (Tập 18) |
| EN | `N1_EN.wav` | `N2_EN.wav` | `N1_EN.wav` (Tập 18) |
| JA | `N1_JA.wav` | `N2_JA.wav` | `N1_JA.wav` (Tập 18) |

## 7. Câu cần nghe xác nhận (lỗi đọc thật)

### VI

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK3.01#2 | D | 10.0 % | Trong ngôi nhà trên đường Muir Woods Road, vợ chồng Turpin áp đặt một nhịp sống đảo lộn ho |  Trong ngôi nhà trên đường Muir Woods Road Vợ chồng Topin áp đặt một nhịp sóng đ |

### EN

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK4.01#2 | C | 20.0 % | Psychology calls the warped resonance between David and Louise Folie à Deux—shared delusio |  psychology calls the warped resonance between david and louise folia do shared  |

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK2.01#6 | C | 11.1 % | 子だくさんで規律正しい家族というハロー効果が認知の死角を生み、地域社会全体の目を欺いたのです。 | 子たくさんで規律正しい家族というハロー効果が認知の資格を生み地域社会全体の目をたぞいたのです |
| TK3.01#4 | D | 15.2 % | 罰は叱責からロープでの拘束へとエスカレートし、やがてベッドの枠に鉄の鎖でつなぐまでになりました。 | バツは宿泊席からロープでの高速へとエスカレートしやがてベッドの枠に鉄の鎖でつなぐまでになりました |
| TK4.01#2 | C | 13.6 % | 心理学では、デヴィッドとルイーズの間に生じた歪んだ共鳴を「感応精神病(フォリー・ア・ドゥ)」と呼びます。 | 心理学ではデビットとルイーズの間に生じた歪んだ共鳴を肝黄精神病フォリアドゥと呼びます |
| TK6.01#2 | D | 17.9 % | 二千十九年、デヴィッドとルイーズ・ターピンは監禁および児童虐待など十四の罪状すべてを認めました。 | 2019年デビットとルイーズターピンは監禁及び自動虐待など14の罪状すべてを認めました |
| TK5.01#4 | H | 19.6 % | 一月十四日未明、彼女はきょうだいの一人と窓から抜け出しましたが、そのきょうだいは恐怖のあまり引き返してしまいました。 | 1月14日未明、彼女は兄弟の一人と窓から抜け出しましたが、その兄弟は恐怖のあまり引き返してしまいました。 |
| TK5.01#8 | H | 17.9 % | 窓枠を乗り越えた一跳びが、何十年も続いた監獄から十三人のきょうだい全員を救い出したのです。 | 窓枠を乗り越えた一途飛びが何十年も続いた監獄から13人の兄弟全員を救い出したのです |

## 8. Câu bị đánh dấu FLAG do ASR viết khác chính tả (KHÔNG phải lỗi đọc)

### VI

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK6.01#2 | TK6 | D | 16.7 % | 11.1 % | Năm hai nghìn không trăm mười chín, David và Louise Turpin đồng loạt n |  Năm 2019, David và Louis Dupin đồng loạt nhận tội với 14 cáo buộc gia |

### EN

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#2 | TK1 | H | 12.5 % | 5.9 % | At dawn on January fourteenth, two thousand eighteen, in Perris, Calif |  At dawn on January 14, 2018 in Paris, California, Jordan Turpin clutc |

### JA

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第17話完全版ファイルはプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第17話完全版ファイルはプロフィールのリンクから |
| TK3.01#8 | TK3 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンベラーイズ第17話完全版ファイルはプロフィールのリンクから |
| TK5.01#9 | TK5 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンブレアライズ第17話完全版ファイルはプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンブレアライズ第17話完全版ファイルはプロフィールのリンクから |
| TK4.01#9 | TK4 | H | 29.0 % | 0.0 % | Amber Eyes 第十七話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第17話 完全版ファイルは プロフィールのリンクから |

- Whisper viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, số viết bằng chữ ↔ chữ số ở EN) ⇒ **không phải lỗi đọc**.

## 9. Clip ngắn hơn 45 s

Không có clip nào dưới 45 s.


## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK17_VI.md` / `CanNghe_TK17_EN.md` / `CanNghe_TK17_JA.md`.
- [ ] Nghe các câu lỗi đọc thật ở mục 7. Vòng 2: **14 câu** được thay bằng take khác đạt cổng (xem mục 3 và `regen_selection_tk17.json`).
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.