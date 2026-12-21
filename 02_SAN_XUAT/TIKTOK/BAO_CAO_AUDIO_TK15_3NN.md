# BÁO CÁO ÂM THANH — TikTok Tập 15 (VI · EN · JA)

*Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk15-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP15*.md` + `SPEC_AUDIO_CLIP_TAP15.json` — 6 clip.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 51 | 51 | 0 | **0** | 0 | 0 | 0 | **6/6** |
| EN | 51 | 51 | 0 | **0** | 0 | 0 | 0 | **6/6** |
| JA | 51 | 44 | 7 | **1** | 0 | 7 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, hoặc chữ số A thay vì chữ đọc tiếng Việt), không phải đọc sai — xem mục 6.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 73.54 s | -16.0 | -2.4 dBFS | 3.1 | 0 | ✅ ĐẠT |
| VI | TK2 | 56.99 s | -16.0 | -1.6 dBFS | 4.8 | 0 | ✅ ĐẠT |
| VI | TK3 | 69.61 s | -16.1 | -1.6 dBFS | 4.0 | 0 | ✅ ĐẠT |
| VI | TK4 | 55.41 s | -16.1 | -2.1 dBFS | 3.7 | 0 | ✅ ĐẠT |
| VI | TK5 | 67.86 s | -16.1 | -1.6 dBFS | 5.1 | 0 | ✅ ĐẠT |
| VI | TK6 | 52.78 s | -16.1 | -1.9 dBFS | 4.3 | 0 | ✅ ĐẠT |
| EN | TK1 | 54.67 s | -16.0 | -1.5 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK2 | 47.63 s | -15.9 | -1.8 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK3 | 54.79 s | -16.0 | -1.5 dBFS | 3.3 | 0 | ✅ ĐẠT |
| EN | TK4 | 51.08 s | -16.0 | -1.5 dBFS | 2.5 | 0 | ✅ ĐẠT |
| EN | TK5 | 55.0 s | -16.0 | -1.6 dBFS | 2.7 | 0 | ✅ ĐẠT |
| EN | TK6 | 47.77 s | -16.0 | -1.7 dBFS | 3.3 | 0 | ✅ ĐẠT |
| JA | TK1 | 69.35 s | -16.0 | -3.1 dBFS | 3.6 | 0 | ✅ ĐẠT |
| JA | TK2 | 60.95 s | -16.1 | -1.5 dBFS | 6.9 | 0 | ✅ ĐẠT |
| JA | TK3 | 71.44 s | -16.0 | -2.7 dBFS | 3.9 | 0 | ✅ ĐẠT |
| JA | TK4 | 63.28 s | -16.0 | -2.5 dBFS | 4.3 | 0 | ✅ ĐẠT |
| JA | TK5 | 67.34 s | -16.1 | -1.6 dBFS | 6.2 | 0 | ✅ ĐẠT |
| JA | TK6 | 61.62 s | -16.0 | -2.8 dBFS | 5.1 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.72 | ✅ |
| C-H | 8.77 | ✅ |
| C-N1 | 2.42 | ⚠ dưới 4 nc |
| D-H | 5.94 | ✅ |
| D-N1 | 12.3 | ✅ |
| H-N1 | 6.36 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 2.42 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 124.9 Hz · D 88.6 Hz · N1 180.3 Hz · C 207.3 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.98 | ✅ |
| C-H | 10.94 | ✅ |
| C-N1 | 1.98 | ⚠ dưới 4 nc |
| D-H | 4.04 | ✅ |
| D-N1 | 13.0 | ✅ |
| H-N1 | 8.96 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 1.98 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 109.6 Hz · D 86.8 Hz · N1 183.9 Hz · C 206.2 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 16.46 | ✅ |
| C-H | 10.06 | ✅ |
| C-N1 | 2.46 | ⚠ dưới 4 nc |
| D-H | 6.4 | ✅ |
| D-N1 | 14.0 | ✅ |
| H-N1 | 7.6 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 2.46 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 129.4 Hz · D 89.4 Hz · N1 200.7 Hz · C 231.4 Hz

## 4. Ghi chú BGM

| Clip | BGM gốc (SPEC) | File dùng thực tế |
|---|---|---|
| VI TK1 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| VI TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK3 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| VI TK4 | `bgm_piano_minimal.mp3` | `bgm_piano_minimal.mp3` |
| VI TK5 | `bgm_violin_heart.mp3` | `bgm_violin_heart.mp3` |
| VI TK6 | `bgm_piano_warm.mp3` | `bgm_piano_warm.mp3` |
| EN TK1 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| EN TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK3 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| EN TK4 | `bgm_piano_minimal.mp3` | `bgm_piano_minimal.mp3` |
| EN TK5 | `bgm_violin_heart.mp3` | `bgm_violin_heart.mp3` |
| EN TK6 | `bgm_piano_warm.mp3` | `bgm_piano_warm.mp3` |
| JA TK1 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| JA TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK3 | `bgm_cello_sad.mp3` | `bgm_cello_sad.mp3` |
| JA TK4 | `bgm_piano_minimal.mp3` | `bgm_piano_minimal.mp3` |
| JA TK5 | `bgm_violin_heart.mp3` | `bgm_violin_heart.mp3` |
| JA TK6 | `bgm_piano_warm.mp3` | `bgm_piano_warm.mp3` |

## 5. Cần nghe

- **VI**: `CanNghe_TK15_VI.md`
- **EN**: `CanNghe_TK15_EN.md`
- **JA**: `CanNghe_TK15_JA.md`

## 6. Vai phụ N1 / N2

- **VI**: **N1** = Bạn thân của Travis (nữ) — lời kể chứng kiến bị bỏ lỡ — xuất hiện tại `TK3.01#3`, `TK3.01#4`, `TK3.01#5`
- **EN**: **N1** = Bạn thân của Travis (nữ) — lời kể chứng kiến bị bỏ lỡ — xuất hiện tại `TK3.01#3`, `TK3.01#4`, `TK3.01#5`
- **JA**: **N1** = Bạn thân của Travis (nữ) — lời kể chứng kiến bị bỏ lỡ — xuất hiện tại `TK3.01#3`, `TK3.01#4`, `TK3.01#5`

| Ngôn ngữ | N1 | N2 |
|---|---|---|
| VI | `W6_LOW.wav` | `W5_HIGH.wav` |
| EN | `N1_EN.wav` | `N2_EN.wav` |
| JA | `N1_JA.wav` | `N2_JA.wav` |

## 7. Câu cần nghe xác nhận (lỗi đọc thật)

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK6.01#1 | H | 12.5 % | 有罪評決を聞き、証言台で流した涙は真の悔恨なのか、それとも計算なのか。 | 有罪表決を聞き証言台で流した涙は真の食い粉なのかそれとも計算なのか |

## 8. Câu bị đánh dấu FLAG do ASR viết khác chính tả (KHÔNG phải lỗi đọc)

### JA

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 25.8 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | Unrealize第15話完全版ファイルはプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 25.8 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | Unrealize第15話完全版ファイルはプロフィールのリンクから |
| TK5.01#9 | TK5 | H | 29.0 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | アンベレアイズ第15話完全版ファイルはプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 29.0 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | アンベレアイズ第15話完全版ファイルはプロフィールのリンクから |
| TK3.01#9 | TK3 | H | 29.0 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | アンバラアイズ第15話完全版ファイルはプロフィールのリンクから |
| TK4.01#8 | TK4 | H | 29.0 % | 0.0 % | Amber Eyes第十五話。完全版ファイルはプロフィールのリンクから。 | アンバラアイズ第15話完全版ファイルはプロフィールのリンクから |

- Whisper viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt) ⇒ **không phải lỗi đọc**.

## 9. Clip ngắn hơn 45 s

Không có clip nào dưới 45 s.


## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK15_VI.md` / `CanNghe_TK15_EN.md` / `CanNghe_TK15_JA.md`.
- [ ] Nghe các câu lỗi đọc thật ở mục 7 (vòng 2 không có take nào đạt cổng → giữ bản gốc).
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.