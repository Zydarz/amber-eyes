# BÁO CÁO ÂM THANH — TikTok Tập 14 (VI · EN · JA)

*Ngày: 18/12/2026 · Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk14-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP14*.md` + `SPEC_AUDIO_CLIP_TAP14.json` — 6 clip, 50 câu/ngôn ngữ.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 50 | 50 | 0 | **0** | 0 | 0 | 0 | **6/6** |
| EN | 50 | 49 | 1 | **1** | 0 | 1 | 0 | **5/6** |
| JA | 50 | 43 | 7 | **1** | 0 | 7 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, hoặc chữ số A thay vì chữ đọc tiếng Việt), không phải đọc sai — xem mục 8.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 67.43 s | -16.0 | -2.6 dBFS | 3.8 | 0 | ✅ ĐẠT |
| VI | TK2 | 58.88 s | -16.0 | -2.3 dBFS | 3.9 | 0 | ✅ ĐẠT |
| VI | TK3 | 57.9 s | -16.1 | -1.7 dBFS | 4.1 | 0 | ✅ ĐẠT |
| VI | TK4 | 57.38 s | -16.0 | -2.4 dBFS | 4.2 | 0 | ✅ ĐẠT |
| VI | TK5 | 57.14 s | -16.0 | -2.1 dBFS | 5.2 | 0 | ✅ ĐẠT |
| VI | TK6 | 50.89 s | -16.1 | -2.2 dBFS | 4.3 | 0 | ✅ ĐẠT |
| EN | TK1 | 53.35 s | -15.9 | -1.5 dBFS | 2.8 | 0 | ✅ ĐẠT |
| EN | TK2 | 49.08 s | -15.9 | -1.5 dBFS | 3.0 | 0 | ✅ ĐẠT |
| EN | TK3 | 52.98 s | -15.9 | -1.6 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK4 | 45.82 s | -16.0 | -1.9 dBFS | 3.3 | 0 | ✅ ĐẠT |
| EN | TK5 | 45.65 s | -15.9 | -2.1 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK6 | 44.82 s | -16.0 | -1.6 dBFS | 3.3 | 0 | ❌ CHƯA ĐẠT |
| JA | TK1 | 62.2 s | -16.0 | -3.0 dBFS | 3.5 | 0 | ✅ ĐẠT |
| JA | TK2 | 61.44 s | -16.0 | -2.6 dBFS | 5.0 | 0 | ✅ ĐẠT |
| JA | TK3 | 65.88 s | -16.0 | -1.9 dBFS | 5.0 | 0 | ✅ ĐẠT |
| JA | TK4 | 56.59 s | -16.0 | -2.9 dBFS | 5.3 | 0 | ✅ ĐẠT |
| JA | TK5 | 58.35 s | -16.1 | -2.5 dBFS | 5.0 | 0 | ✅ ĐẠT |
| JA | TK6 | 54.09 s | -16.0 | -3.0 dBFS | 4.9 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.36 | ✅ |
| C-H | 9.59 | ✅ |
| C-N1 | 2.78 | ⚠ dưới 4 nc |
| C-N2 | 5.49 | ✅ |
| D-H | 5.76 | ✅ |
| D-N1 | 12.58 | ✅ |
| D-N2 | 20.85 | ✅ |
| H-N1 | 6.82 | ✅ |
| H-N2 | 15.09 | ✅ |
| N1-N2 | 8.27 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

⚠ G9 dưới 4 nửa cung: C-N1 = 2.78 — nhưng hai vai này **không đứng liền nhau trong bất kỳ clip nào của Tập 14** ⇒ cổng G14 (cặp vai liền kề — cổng quyết định cho clip TikTok) vẫn ĐẠT. Không tự sửa (L4).

F0 theo vai: H 122.9 Hz · D 88.1 Hz · C 213.9 Hz · N2 293.8 Hz · N1 182.2 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 13.68 | ✅ |
| C-H | 9.14 | ✅ |
| C-N1 | 2.29 | ⚠ dưới 4 nc |
| C-N2 | 3.17 | ⚠ dưới 4 nc |
| D-H | 4.54 | ✅ |
| D-N1 | 11.39 | ✅ |
| D-N2 | 16.84 | ✅ |
| H-N1 | 6.86 | ✅ |
| H-N2 | 12.31 | ✅ |
| N1-N2 | 5.45 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

⚠ G9 dưới 4 nửa cung: C-N1 = 2.29 · C-N2 = 3.17 — nhưng hai vai này **không đứng liền nhau trong bất kỳ clip nào của Tập 14** ⇒ cổng G14 (cặp vai liền kề — cổng quyết định cho clip TikTok) vẫn ĐẠT. Không tự sửa (L4).

F0 theo vai: H 116.7 Hz · D 89.8 Hz · C 197.9 Hz · N2 237.6 Hz · N1 173.4 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.94 | ✅ |
| C-H | 9.35 | ✅ |
| C-N1 | 1.71 | ⚠ dưới 4 nc |
| C-N2 | 4.67 | ✅ |
| D-H | 6.6 | ✅ |
| D-N1 | 14.24 | ✅ |
| D-N2 | 20.61 | ✅ |
| H-N1 | 7.64 | ✅ |
| H-N2 | 14.02 | ✅ |
| N1-N2 | 6.38 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

⚠ G9 dưới 4 nửa cung: C-N1 = 1.71 — nhưng hai vai này **không đứng liền nhau trong bất kỳ clip nào của Tập 14** ⇒ cổng G14 (cặp vai liền kề — cổng quyết định cho clip TikTok) vẫn ĐẠT. Không tự sửa (L4).

F0 theo vai: H 131.0 Hz · D 89.5 Hz · C 224.8 Hz · N2 294.4 Hz · N1 203.7 Hz

## 4. Ghi chú BGM

| BGM gốc (SPEC) | File dùng thực tế |
|---|---|
| bgm_cello_sad.mp3 | `bgm_cello_sad.mp3` (đúng kịch bản) |
| bgm_ambient_deep.mp3 | `bgm_ambient_deep.mp3` (đúng kịch bản) |
| bgm_piano_minimal.mp3 | `bgm_piano_minimal.mp3` (đúng kịch bản) |
| bgm_violin_heart.mp3 | `bgm_violin_heart.mp3` (đúng kịch bản) |
| bgm_piano_warm.mp3 | `bgm_piano_warm.mp3` (đúng kịch bản) |

## 5. Cần nghe

- **VI**: 5 câu cần nghe thật → `CanNghe_TK14_VI.md`
- **EN**: 5 câu cần nghe thật → `CanNghe_TK14_EN.md`
- **JA**: 1 câu cần nghe thật + 6 câu artifact ASR (nghe xác nhận 1 lần) → `CanNghe_TK14_JA.md`

## 6. Vai phụ N1 / N2 của Tập 14

- Tập 14 dùng hai vai phụ: **N2 (Kim Broderick — con gái lớn)** ở `TK4.01#6`, `TK5.01#3` và **N1 (bạn thân ở La Jolla)** ở `TK5.01#4`. Trong TK5 ba câu này đứng liền nhau: H → **N2 → N1** → D ⇒ cặp N2–N1 được đo bằng số thật ở cổng G14.
- Giọng mẫu theo cast bản Higgs Tập 14 (`.work/generate_higgs_prod_t14vi.py` / `_t14en.py` / `_t14ja.py`): VI N1 `W6_LOW.wav` (180 Hz) · N2 `W5_HIGH.wav` (292 Hz); EN `N1_EN.wav` (187 Hz) · `N2_EN.wav` (267 Hz); JA `N1_JA.wav` (205 Hz) · `N2_JA.wav` (288 Hz) — cùng bộ giọng mẫu TK08–TK13.
- Số đọc bằng chữ: VI qua `vi_numbers` (1983 → “một nghìn chín trăm tám mươi ba”; 5/11/1989 → “năm tháng mười một năm một nghìn chín trăm tám mươi chín”), JA qua `ja_numbers`; EN kịch bản đã viết chữ sẵn.

## 6b. Vòng vá câu FLAG (kernel `amber-eyes-voxcpm-tk14-g14`, 8 take/câu)

Vòng sinh đầu (`amber-eyes-voxcpm-tk14-full`) để lại 4 câu FLAG **thật** (xem mục 9) ⇒ chạy vòng 2 (`amber-eyes-voxcpm-tk14-g14`, **8 take/câu**) cho đúng 4 câu này, chọn take theo cổng: CER ≤ 12 % · câm ≤ 1,3 s · clip_frac < 0,001 · F0 lệch ≤ 2 nc so với trung vị vai (G8). Ưu tiên take **CER thấp nhất** (hoà thì F0 cao hơn); không take nào đạt cổng thì giữ bản gốc. **G14 vòng 1 đã đạt toàn bộ** nên không phải sinh lại vai phụ N1/N2 (không đổi giọng, không đổi vai). Bản gốc các câu đã vá lưu ở `.work/_cu/tk14_g14_ban_goc/`; 18 master vòng 1 lưu ở `.work/_cu/tk14_master_vong1/`.

**Câu FLAG thật (H/D) — chọn take CER thấp nhất:**

| Ngôn ngữ | Mã | Vai | CER trước | Take tốt nhất | CER sau | Kết quả |
|---|---|---|---:|---|---:|---|
| EN | TK4.01#5 | D | 12.5 % | `—` | — | ⚠ giữ bản gốc — không take nào tốt hơn đạt cổng |
| JA | TK5.01#5 | D | 23.3 % | `—` | — | ⚠ giữ bản gốc — không take nào tốt hơn đạt cổng |
| JA | TK5.01#1 | H | 14.0 % | `TK5_01_01_v5.wav` | 11.6 % | ✅ vá |
| VI | TK1.01#8 | H | 13.0 % | `TK1_01_08_v1.wav` | 8.7 % | ✅ vá |

Tổng số câu đã vá: **2** (JA TK5.01#1, VI TK1.01#8).

## 7. Clip ngắn hơn 45 s

| Ngôn ngữ | Clip | Thời lượng |
|---|---|---:|
| EN | TK6 | 44.82 s |

- Đã kéo giãn **phần giọng** tới mức an toàn **atempo ≥ 0,93** (`KE_HOACH_KAGGLE_VOXCPM2.md` §7c); BGM giữ nguyên nhịp.
- Dưới mốc 45 s của thang QC TikTok (45–95 s) nhưng vẫn nằm trong vùng hợp lý của TikTok (15–60 s).
- **Quyết định người dùng (18/12/2026): GIỮ NGUYÊN** clip này, không xử lý thêm — cùng tiền lệ Tập 13 (3 clip EN dưới 45 s giữ nguyên).

## 8. Ghi chú: câu bị đánh dấu FLAG do ASR quy chuẩn hoá chính tả (KHÔNG phải lỗi đọc)

Hai kiểu ASR viết khác chính tả nhưng **đọc giống nhau**: Whisper JA ghi “Amber Eyes 第…話…” thành katakana, Whisper VI viết số ra chữ số (“22h 8 11 2010 238” dù kịch bản viết bằng chữ). Phép so CER thẳng chuỗi ký tự vì vậy báo sai. Đã tính lại CER sau khi **chuẩn hoá chính tả cả hai vế** (`cer_norm.py`: katakana hoá tên thương hiệu JA; `vi_expand` đổi số A ra chữ đọc VI):

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 29.0 % | **0.0 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンブライズ 第14話完全版ファイルは プロフィールのリンクから |
| TK2.01#8 | TK2 | H | 29.0 % | **0.0 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンブライズ 第14話完全版ファイルは プロフィールのリンクから |
| TK3.01#9 | TK3 | H | 29.0 % | **0.0 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第14話完全版ファイルはプロフィールのリンクから |
| TK4.01#8 | TK4 | H | 29.0 % | **0.0 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンベライズ第14話完全版ファイルはプロフィールのリンクから |
| TK5.01#8 | TK5 | H | 29.0 % | **3.6 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンベラーイズ第14話完全版ファイルはプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 29.0 % | **0.0 %** | Amber Eyes第十四話。完全版ファイルはプロフィールのリンクから。 | アンバライズ第14話 完全版ファイルは プロフィールのリンクから |

- Không sửa được bằng cách sinh lại giọng: mọi take của câu dạng này cho cùng một CER gốc.
- Các câu này được tách sang mục riêng trong `CanNghe_TK14_*.md` để nghe xác nhận 1 lần.

## 9. Câu cần nghe xác nhận

### EN

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK4.01#5 | D | 12.5 % | The crucial detail exposing premeditation was the key Betty used to unlock the v |  The crucial detail exposing premeditation was the key Betty used to u |

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK5.01#5 | D | 23.3 % | 最初の裁判が評決不能に終わった後、第二回公判の陪審員は一時的な制御喪失という弁護を退けました。 | 最初の裁判が表決不能に終わった後第2回後半のペイシン院は一時的な制御喪失という弁護をたげました |

## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK14_VI/EN/JA.md`.
- [ ] Nghe các câu vai phụ Tập 14: `TK4.01#6`, `TK5.01#3` (**N2 — Kim Broderick**) và `TK5.01#4` (**N1 — bạn thân La Jolla**) — đặc biệt cặp liền nhau N2 → N1 trong TK5.
- [ ] Nghe 2 câu còn lỗi đọc thật: `EN TK4.01#5` (12,5 %) và `JA TK5.01#5` (23,3 %) — vòng 2 không có take nào đạt cổng nên giữ bản gốc.
- [ ] Quyết định clip `EN TK6` (44,82 s, dưới mốc 45 s): **đã chốt 18/12/2026 — giữ nguyên**, không xử lý thêm.
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.
