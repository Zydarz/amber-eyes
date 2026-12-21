# BÁO CÁO ÂM THANH — TikTok Tập 16 (VI · EN · JA)

*Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk16-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP16*.md` + `SPEC_AUDIO_CLIP_TAP16.json` — 6 clip.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 51 | 49 | 2 | **0** | 0 | 2 | 2 | **6/6** |
| EN | 51 | 51 | 0 | **0** | 0 | 0 | 0 | **6/6** |
| JA | 51 | 45 | 6 | **2** | 0 | 6 | 4 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, hoặc chữ số A thay vì chữ đọc tiếng Việt), không phải đọc sai — xem mục 6.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 66.26 s | -16.0 | -2.3 dBFS | 4.6 | 0 | ✅ ĐẠT |
| VI | TK2 | 55.57 s | -16.1 | -2.3 dBFS | 4.7 | 0 | ✅ ĐẠT |
| VI | TK3 | 60.91 s | -16.1 | -2.0 dBFS | 4.4 | 0 | ✅ ĐẠT |
| VI | TK4 | 58.92 s | -16.1 | -2.3 dBFS | 3.1 | 0 | ✅ ĐẠT |
| VI | TK5 | 66.31 s | -16.0 | -1.5 dBFS | 5.1 | 0 | ✅ ĐẠT |
| VI | TK6 | 62.95 s | -16.0 | -1.9 dBFS | 4.8 | 0 | ✅ ĐẠT |
| EN | TK1 | 51.76 s | -15.9 | -1.8 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK2 | 49.41 s | -15.9 | -1.6 dBFS | 2.4 | 0 | ✅ ĐẠT |
| EN | TK3 | 51.75 s | -16.0 | -1.5 dBFS | 2.4 | 0 | ✅ ĐẠT |
| EN | TK4 | 51.96 s | -16.0 | -1.5 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK5 | 57.0 s | -15.9 | -1.7 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK6 | 51.36 s | -15.9 | -1.7 dBFS | 2.5 | 0 | ✅ ĐẠT |
| JA | TK1 | 69.48 s | -16.0 | -3.0 dBFS | 4.4 | 0 | ✅ ĐẠT |
| JA | TK2 | 62.94 s | -16.0 | -2.3 dBFS | 6.0 | 0 | ✅ ĐẠT |
| JA | TK3 | 63.58 s | -16.0 | -2.3 dBFS | 5.2 | 0 | ✅ ĐẠT |
| JA | TK4 | 71.84 s | -16.0 | -2.4 dBFS | 4.5 | 0 | ✅ ĐẠT |
| JA | TK5 | 80.18 s | -16.0 | -2.6 dBFS | 5.8 | 0 | ✅ ĐẠT |
| JA | TK6 | 67.33 s | -16.1 | -2.0 dBFS | 4.9 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.23 | ✅ |
| C-H | 9.96 | ✅ |
| C-N1 | 2.22 | ⚠ dưới 4 nc |
| C-N2 | 5.07 | ✅ |
| D-H | 5.27 | ✅ |
| D-N1 | 13.01 | ✅ |
| D-N2 | 20.29 | ✅ |
| H-N1 | 7.74 | ✅ |
| H-N2 | 15.02 | ✅ |
| N1-N2 | 7.28 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 2.22 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 120.8 Hz · D 89.1 Hz · C 214.7 Hz · N1 188.9 Hz · N2 287.7 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.64 | ✅ |
| C-H | 9.42 | ✅ |
| C-N1 | 1.39 | ⚠ dưới 4 nc |
| C-N2 | 3.01 | ⚠ dưới 4 nc |
| D-H | 5.21 | ✅ |
| D-N1 | 13.25 | ✅ |
| D-N2 | 17.65 | ✅ |
| H-N1 | 8.04 | ✅ |
| H-N2 | 12.43 | ✅ |
| N1-N2 | 4.4 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 1.39, C-N2 = 3.01 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 114.6 Hz · D 84.8 Hz · C 197.5 Hz · N1 182.3 Hz · N2 235.0 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 17.2 | ✅ |
| C-H | 10.46 | ✅ |
| C-N1 | 3.18 | ⚠ dưới 4 nc |
| C-N2 | 2.45 | ⚠ dưới 4 nc |
| D-H | 6.75 | ✅ |
| D-N1 | 14.03 | ✅ |
| D-N2 | 19.66 | ✅ |
| H-N1 | 7.28 | ✅ |
| H-N2 | 12.91 | ✅ |
| N1-N2 | 5.63 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 3.18, C-N2 = 2.45 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 130.1 Hz · D 88.1 Hz · C 238.0 Hz · N1 198.1 Hz · N2 274.2 Hz

## 4. Ghi chú BGM

| Clip | BGM gốc (SPEC) | File dùng thực tế |
|---|---|---|
| VI TK1 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK3 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK4 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK5 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| VI TK6 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK1 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK3 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK4 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK5 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| EN TK6 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK1 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK2 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK3 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK4 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK5 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |
| JA TK6 | `bgm_ambient_deep.mp3` | `bgm_ambient_deep.mp3` |

## 5. Cần nghe

- **VI**: `CanNghe_TK16_VI.md`
- **EN**: `CanNghe_TK16_EN.md`
- **JA**: `CanNghe_TK16_JA.md`

## 6. Vai phụ N1 / N2

- **VI**: **N1** = Jean Phillips (con gái Patricia, 16 tuổi), **N2** = Wanda Flanery (hàng xóm, nữ) — xuất hiện tại `TK3.01#4`, `TK6.01#2`
- **EN**: **N1** = Jean Phillips (con gái Patricia, 16 tuổi), **N2** = Wanda Flanery (hàng xóm, nữ) — xuất hiện tại `TK3.01#4`, `TK6.01#2`
- **JA**: **N1** = Jean Phillips (con gái Patricia, 16 tuổi), **N2** = Wanda Flanery (hàng xóm, nữ) — xuất hiện tại `TK3.01#4`, `TK6.01#2`

| Ngôn ngữ | N1 | N2 |
|---|---|---|
| VI | `W6_LOW.wav` | `W5_HIGH.wav` |
| EN | `N1_EN.wav` | `N2_EN.wav` |
| JA | `N1_JA.wav` | `N2_JA.wav` |

## 7. Câu cần nghe xác nhận (lỗi đọc thật)

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK1.01#1 | H | 14.0 % | 大邸宅の明かりは一か月間こうこうと灯り、賛美歌が響き渡っていたのに、誰一人外に出てくることはありませんでした。 | 大邸宅の明かりは1ヶ月間高校とともに賛美歌が響き渡っていたのに誰一人外に出てくることはありませんでした |
| TK5.01#6 | H | 14.6 % | ベンダーは胸像に太い鼈甲縁の眼鏡をかけさせ、年齢に応じた皺や額の生え際の後退まで忠実に再現しました。 | ベンダーは追像に太い歯を公園の眼鏡をかけさせ年齢に応じた白矢額の生え際の後退まで忠実に再現しました |

## 8. Câu bị đánh dấu FLAG do ASR viết khác chính tả (KHÔNG phải lỗi đọc)

### VI

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK5.01#1 | TK5 | H | 12.5 % | 10.0 % | Một bức tượng sáp nặn theo trí tưởng tượng đã lật tẩy kẻ trốn nã suốt  |  Một bức tượng sáp nặng theo trí tưởng tượng đã lật tẩy kẻ trốn nả suố |
| TK1.01#2 | TK1 | H | 13.0 % | 9.7 % | Cuối năm một nghìn chín trăm bảy mươi mốt, tại thị trấn giàu có Westfi |  Cuối năm 1971, tại thị trấn giàu có Westfield thuộc bang New Jersey,  |

### JA

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 29.0 % | 0.0 % | Amber Eyes 第十六話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第16話完全版ファイルはプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 29.0 % | 0.0 % | Amber Eyes 第十六話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第16話完全版ファイルはプロフィールのリンクから |
| TK3.01#8 | TK3 | H | 29.0 % | 0.0 % | Amber Eyes 第十六話。完全版ファイルはプロフィールのリンクから。 | アンベアイズ第16話完全版ファイルはプロフィールのリンクから |
| TK4.01#9 | TK4 | H | 29.0 % | 0.0 % | Amber Eyes 第十六話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第16話完全版ファイルはプロフィールのリンクから |

- Whisper viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt) ⇒ **không phải lỗi đọc**.

## 9. Clip ngắn hơn 45 s

Không có clip nào dưới 45 s.


## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK16_VI.md` / `CanNghe_TK16_EN.md` / `CanNghe_TK16_JA.md`.
- [ ] Nghe các câu lỗi đọc thật ở mục 7 (vòng 2 không có take nào đạt cổng → giữ bản gốc).
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.