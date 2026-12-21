# BÁO CÁO ÂM THANH — TikTok Tập 19 (VI · EN · JA)

*Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk19-full`, dataset `amber-eyes-voxcpm-tk08` + 3 bộ giọng mẫu; 2 × Tesla T4)*
*Kịch bản: `KE_HOACH_CLIP_TAP19*.md` + `SPEC_AUDIO_CLIP_TAP19.json` — 6 clip.*

## 1. Tóm tắt

| Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | FAIL | CER > 12 % | artifact ASR | Master đạt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VI | 51 | 48 | 3 | **1** | 0 | 3 | 2 | **6/6** |
| EN | 51 | 50 | 1 | **0** | 0 | 1 | 1 | **6/6** |
| JA | 51 | 44 | 7 | **1** | 0 | 7 | 6 | **6/6** |

> **artifact ASR** = số câu bị đánh dấu FLAG nhưng nguyên nhân là ASR viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, hoặc số viết bằng chữ ↔ chữ số: “June ninth” ↔ “June 9th”, “twenty twenty” ↔ “2020”), không phải đọc sai — xem mục 8.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | TP | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 67.77 s | -16.0 | -2.2 dBFS | 4.8 | 0 | ✅ ĐẠT |
| VI | TK2 | 56.97 s | -16.1 | -2.0 dBFS | 4.6 | 0 | ✅ ĐẠT |
| VI | TK3 | 56.72 s | -16.1 | -2.2 dBFS | 5.0 | 0 | ✅ ĐẠT |
| VI | TK4 | 60.87 s | -16.1 | -1.8 dBFS | 3.2 | 0 | ✅ ĐẠT |
| VI | TK5 | 64.65 s | -16.0 | -2.7 dBFS | 3.6 | 0 | ✅ ĐẠT |
| VI | TK6 | 55.81 s | -16.1 | -2.2 dBFS | 4.2 | 0 | ✅ ĐẠT |
| EN | TK1 | 50.35 s | -15.9 | -1.7 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK2 | 45.82 s | -16.0 | -2.0 dBFS | 3.0 | 0 | ✅ ĐẠT |
| EN | TK3 | 45.74 s | -15.9 | -1.5 dBFS | 2.8 | 0 | ✅ ĐẠT |
| EN | TK4 | 53.05 s | -16.0 | -1.5 dBFS | 2.5 | 0 | ✅ ĐẠT |
| EN | TK5 | 52.61 s | -15.9 | -1.6 dBFS | 3.0 | 0 | ✅ ĐẠT |
| EN | TK6 | 45.41 s | -16.0 | -1.5 dBFS | 2.7 | 0 | ✅ ĐẠT |
| JA | TK1 | 60.02 s | -16.0 | -2.8 dBFS | 5.0 | 0 | ✅ ĐẠT |
| JA | TK2 | 58.47 s | -16.0 | -2.4 dBFS | 5.5 | 0 | ✅ ĐẠT |
| JA | TK3 | 56.98 s | -16.0 | -3.0 dBFS | 4.6 | 0 | ✅ ĐẠT |
| JA | TK4 | 69.76 s | -16.0 | -3.2 dBFS | 4.4 | 0 | ✅ ĐẠT |
| JA | TK5 | 62.05 s | -16.0 | -3.1 dBFS | 3.9 | 0 | ✅ ĐẠT |
| JA | TK6 | 53.54 s | -16.0 | -3.8 dBFS | 4.3 | 0 | ✅ ĐẠT |

## 3. G9 / G14 (YIN chuẩn của kênh, trên bản đọc)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 15.41 | ✅ |
| C-H | 9.33 | ✅ |
| C-N1 | 2.77 | ⚠ dưới 4 nc |
| C-N2 | 6.65 | ✅ |
| D-H | 6.08 | ✅ |
| D-N1 | 12.64 | ✅ |
| D-N2 | 22.06 | ✅ |
| H-N1 | 6.56 | ✅ |
| H-N2 | 15.98 | ✅ |
| N1-N2 | 9.42 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 2.77 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 123.3 Hz · N1 180.1 Hz · D 86.8 Hz · C 211.4 Hz · N2 310.4 Hz

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.59 | ✅ |
| C-H | 9.38 | ✅ |
| C-N1 | 4.41 | ✅ |
| C-N2 | 2.53 | ⚠ dưới 4 nc |
| D-H | 5.21 | ✅ |
| D-N1 | 10.17 | ✅ |
| D-N2 | 17.11 | ✅ |
| H-N1 | 4.97 | ✅ |
| H-N2 | 11.9 | ✅ |
| N1-N2 | 6.94 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N2 = 2.53 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 117.4 Hz · D 86.9 Hz · C 201.8 Hz · N2 233.5 Hz · N1 156.4 Hz

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 16.57 | ✅ |
| C-H | 10.15 | ✅ |
| C-N1 | 0.89 | ⚠ dưới 4 nc |
| C-N2 | 2.64 | ⚠ dưới 4 nc |
| D-H | 6.42 | ✅ |
| D-N1 | 15.68 | ✅ |
| D-N2 | 19.21 | ✅ |
| H-N1 | 9.26 | ✅ |
| H-N2 | 12.79 | ✅ |
| N1-N2 | 3.53 | ⚠ dưới 4 nc |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

> ⚠ G9 dưới 4 nửa cung: C-N1 = 0.89, C-N2 = 2.64, N1-N2 = 3.53 — xem cặp vai liền nhau ở trên (cổng G14 là cổng quyết định cho clip TikTok). Không tự sửa (L4).

F0 theo vai: H 129.8 Hz · N1 221.6 Hz · D 89.6 Hz · C 233.3 Hz · N2 271.7 Hz

## 4. Ghi chú BGM

| Clip | BGM gốc (SPEC) | File dùng thực tế |
|---|---|---|
| VI TK1 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| VI TK2 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| VI TK3 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| VI TK4 | `bgm_forensic_analysis.mp3` | `bgm_ambient_deep.mp3` |
| VI TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| VI TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| EN TK1 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| EN TK2 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| EN TK3 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| EN TK4 | `bgm_forensic_analysis.mp3` | `bgm_ambient_deep.mp3` |
| EN TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| EN TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| JA TK1 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| JA TK2 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| JA TK3 | `bgm_interrogation_drone.mp3` | `bgm_sub_drone.mp3` |
| JA TK4 | `bgm_forensic_analysis.mp3` | `bgm_ambient_deep.mp3` |
| JA TK5 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |
| JA TK6 | `bgm_courtroom_tension.mp3` | `bgm_cello_sad_v2.mp3` |

> ⚠ Một số file BGM trong SPEC **chưa có trong `assets/bgm`** ⇒ đã map sang track có sẵn gần cảm xúc nhất (người dùng duyệt 19/12/2026). Cột giữa là tên trong SPEC, cột cuối là file thực sự đã trộn.

## 5. Cần nghe

- **VI**: `CanNghe_TK19_VI.md`
- **EN**: `CanNghe_TK19_EN.md`
- **JA**: `CanNghe_TK19_JA.md`

## 6. Vai phụ

- **VI**: **N1** = Học sinh Parkland (nữ) — nhân chứng trong lớp học, **N2** = Bồi thẩm viên (nữ) — thành viên hội thẩm tuyên án — xuất hiện tại `TK1.01#3`, `TK5.01#4`
- **EN**: **N1** = Học sinh Parkland (nữ) — nhân chứng trong lớp học, **N2** = Bồi thẩm viên (nữ) — thành viên hội thẩm tuyên án — xuất hiện tại `TK1.01#3`, `TK5.01#4`
- **JA**: **N1** = Học sinh Parkland (nữ) — nhân chứng trong lớp học, **N2** = Bồi thẩm viên (nữ) — thành viên hội thẩm tuyên án — xuất hiện tại `TK1.01#3`, `TK5.01#4`

| Ngôn ngữ | N1 | N2 | N |
|---|---|---|---|
| VI | `W6_LOW.wav` | `W5_HIGH.wav` | `W6_LOW.wav` (Tập 18) |
| EN | `N1_EN.wav` | `N2_EN.wav` | `N1_EN.wav` (Tập 18) |
| JA | `N1_JA.wav` | `N2_JA.wav` | `N1_JA.wav` (Tập 18) |

## 7. Câu cần nghe xác nhận (lỗi đọc thật)

### VI

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK1.01#5 | H | 12.5 % | Hắn cúi gằm mặt, nói lí nhí và cố tình tạo ra những quãng ngắt giọng để đóng vai nạn nhân  |  hắn cúi gầm mặt nói lý nhí và cố tình tạo ra những quảng ngắt giọng để đóng vai |

### JA

| Mã | Vai | CER | Lời đọc | ASR nghe được |
|---|---|---:|---|---|
| TK5.01#4 | N2 | 23.5 % | 私たちは最も痛ましい証拠と向き合ったが、全員一致の結論には達しなかった。 | 私たちは最も痛ましい証拠と向き合ったが全員一致の決裂だった |

## 8. Câu bị đánh dấu FLAG do ASR viết khác chính tả (KHÔNG phải lỗi đọc)

### VI

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#2 | TK1 | H | 12.5 % | 7.7 % | Chiều ngày mười bốn tháng hai năm hai nghìn không trăm mười tám, thảm  |  Chiều ngày 14 tháng 2 năm 2018, thảm kịch dán xuống trường trung học  |
| TK1.01#4 | TK1 | H | 13.0 % | 12.0 % | Vài giờ sau, nghi phạm mười chín tuổi Nikolas Cruz ngồi đối diện Thám  |  Dài giờ sau, nghi phạm 19 tuổi Nicholas Cruz ngồi đối diện thám tử kỳ |

### EN

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK6.01#4 | TK6 | H | 12.5 % | 11.8 % | What lingers deepest after the trial is the memory of seventeen innoce |  What lingers deepest after the trial is the memory of 17 innocent liv |

### JA

| Mã | Clip | Vai | CER gốc | CER sau chuẩn hoá | Lời đọc | ASR nghe được |
|---|---|---|---:|---:|---|---|
| TK1.01#9 | TK1 | H | 31.0 % | 7.7 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンベラス第19話 完全な記録はプロフィールのリンクから |
| TK2.01#8 | TK2 | H | 31.0 % | 7.7 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンベラス第19話 完全な記録はプロフィールのリンクから |
| TK3.01#8 | TK3 | H | 31.0 % | 0.0 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンバライズ第19話 完全な記録はプロフィールのリンクから |
| TK5.01#9 | TK5 | H | 31.0 % | 0.0 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンベライズ第19話 完全な記録はプロフィールのリンクから |
| TK6.01#8 | TK6 | H | 31.0 % | 0.0 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンベライズ第19話 完全な記録はプロフィールのリンクから |
| TK4.01#9 | TK4 | H | 31.0 % | 0.0 % | Amber Eyes 第十九話。完全な記録はプロフィールのリンクから。 | アンブライズ第19話 完全な記録はプロフィールのリンクから |

- Whisper viết khác chính tả (tên thương hiệu Latin → katakana, số kanji → số Arabic, chữ số A thay vì chữ đọc tiếng Việt, số viết bằng chữ ↔ chữ số ở EN) ⇒ **không phải lỗi đọc**.

## 9. Clip ngắn hơn 45 s

Không có clip nào dưới 45 s.


## 10. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK19_VI.md` / `CanNghe_TK19_EN.md` / `CanNghe_TK19_JA.md`.
- [ ] Nghe các câu lỗi đọc thật ở mục 7. Vòng 2 chưa chạy.
- [ ] Dựng hình 6 clip × 3 ngôn ngữ từ `master_audio_TK*.wav`.