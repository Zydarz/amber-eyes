# BÁO CÁO AUDIO Tập 30 · HỒ SƠ NGUYỄN ĐỨC NGHĨA (VI / EN / JA)

**Ngày:** 2026-12-09 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · **Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design)

**Trạng thái:** ✅ **Xong cả 3 ngôn ngữ** (master mp3 + wav + SRT + bảng nghe tay) — VI 08/12, EN 08/12, JA 09/12/2026

## 1. Tóm tắt cổng chất lượng

| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | A14 | H24 | Nền đầu file |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| Tiếng Việt | 240 | 10.84% | 11.05% | 24.4% | 2.62 | -16.2 | -1.8 | 3.3 | 1981.6 s (33:01) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Tiếng Anh | 240 | 0.00% | 0.88% | 8.7% | 3.41 | -16.2 | -1.8 | 3.4 | 2034.1 s (33:54) | ❌ (N1→C 1,50 nc) | ✅ | ✅ | ✅ | ✅ |
| Tiếng Nhật | 240 | 9.66% | 10.19% | 28.1% | 3.11 | -16.2 | -1.8 | 4.4 | 2409.5 s (40:09) | ❌ (N2→C 3,58 nc) | ✅ | ✅ | ✅ | ✅ |

> ✅ **Cột "Nền đầu file" (cập nhật 09/12/2026 sau khi sửa lỗi A4.4):** đầu master nay có **nhạc intro kênh `bgm_music_box.mp3`** (0–22,41 s, −16,7 dBFS) **và** sàn nền trầm V4 từ 22,41 s — cổng `qc_intro_gate.py` **ĐẠT 5/5** cho cả 3 ngôn ngữ. Chi tiết: mục 3.3 + `90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md`.
>
> **UTMOS tiếng Việt 2,62 / 5,0 (< ngưỡng 3,0)** — đúng mức đã ghi nhận ở Tập 43 (2,63) và Tập 42 (2,61): nguyên nhân là **bộ giọng mẫu** `voice_ref_voxcpm2*`, không phải lỗi dựng. Đổi bộ giọng mẫu vi phạm G8/G13 ⇒ giữ nguyên, ghi rõ hạn chế (mục 5).

## 2. Ngưỡng đo & cách đo

| Cổng | Ngưỡng | Nguồn đo |
|---|---|---|
| CER (Whisper Base) | EN > 2% kích hoạt multi-take; VI/JA > 15% (`QUY_TAC_HIGGS_MAC` §6.4) | `faster-whisper base` CPU, chuẩn hoá theo `vi_cer` / `en_cer` / `ja_cer` |
| UTMOSv2 MOS | ≥ 3,0 / 5,0 | `sarulab-speech/UTMOSv2` CPU (M5) |
| G9 | ≥ 4,0 nửa cung cho **mọi cặp vai nói liền kề** (kể cả khác giới) | F0 trung vị **trên bản đọc Higgs**, đo lại sau khi đổi take (`.work/g9_f0_t30_<lang>.json`) |
| A13 | trung vị nghỉ ≥ 0,60 s · ≤ 25% nghỉ < 0,40 s | đo trên `timeline_s_t30.json` (trước và sau khi trộn) |
| A14 | 0 câu mất giọng / câm > 1,0 s trong master | `qc_voice_gap.py` trên 5 stem vai |
| H24 | sóng badge lên xuống (chạm trần ≤ 10% · lệch chuẩn ≥ 0,15) | `qc_wave_gate.py` |
| V4 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | EBUR128 trên master mp3 |
| A10 | bed mỗi hồi = mood thẻ `[BGM]` đầu hồi trong kịch bản | `.work/_qc_bgm_bed_start.py` — **T30: 5/5 hồi OK** |

## 3. Tiếng Việt

- **Số câu:** 240 · **Thời lượng master:** 1981.6 s (~33,0 phút) · `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30/xuat_ban/Tap30_master.mp3` (47,6 MB) + `Tap30_master.wav` + `Tap30.srt` + `CanNghe_Tap30_VI_higgs.md`
- **Bộ giọng mẫu (bảng gán vai RIÊNG Tập 30):** H = `H.wav` · D = `D_NEW_subbass-husky_t02.wav` · C = `C_NEW_alto-brisk_t03.wav` · **N1 = `M_BARITONE.wav`** (nam trẻ) · **N2 = `W5_HIGH.wav`** (nữ trẻ) — đúng giới theo bảng phân vai kịch bản (G14)
- **F0 trung vị theo vai (đo trên bản đọc):** H 123,1 · D 87,4 · **N1 149,5** · C 206,9 · N2 285,7 Hz
- **CER:** median 10,84% · mean 11,05% · max 24,4% (ngưỡng multi-take 15%)
- **UTMOSv2 MOS:** TB 2,62 / 5,0 (min 1,69 · max 3,51)
- **M3b bộ gốc:** 240 câu · {OK: 232, NGHE: 0, TRIM: 0, TRIMMED: 0, REGEN: 8} · tốc độ nói (từ/s): C 4,49 · D 4,09 · H 3,59 · N1 3,69 · N2 3,64
- **A13:** trung vị nghỉ **0,85 s** (≥ 0,60) · nghỉ < 0,40 s: **0/235 = 0%** (≤ 25%) · trước trộn: 240/240 mục, 0 mã lạ, 0 ngoài 0,2–1,2 s

### 3.1 Cặp vai nói liền kề (G9 — đo trên bản đọc)

| Cặp vai | Khoảng cách | Kết quả |
|---|---:|---|
| H→D | 5,93 nc | ✅ ĐẠT |
| D→N1 | 9,29 nc | ✅ ĐẠT |
| **N1→C** | **5,63 nc** | ✅ ĐẠT |
| C→H | 8,99 nc | ✅ ĐẠT |
| D→C | 14,92 nc | ✅ ĐẠT |
| D→N2 | 20,51 nc | ✅ ĐẠT |
| **N2→C** | **5,59 nc** | ✅ ĐẠT |

**G9 ĐẠT toàn bộ 10 cặp liền kề** (kể cả khác giới) — khác lượt 26/11/2026, khi VI đã đạt nhưng **EN (N1→C = 1,44 nc) và JA (N2→C = 3,49 nc) đang trượt**; xử lý ở mục 4.4.

### 3.2 Multi-take (M3b · M3e · M3f · M3h)

| Vòng | Thư mục take | Câu sinh lại | Nhận | Giữ gốc |
|---:|---|---:|---:|---:|
| 1 | `audio_s_higgs_t30_var1` | 185 | 31 | 154 |
| 2 | `audio_s_higgs_t30_var2` | 160 | 16 | 144 |
| 3 | `audio_s_higgs_t30_var4` | 147 | 12 | 135 |

**59/185 câu được thay bằng bản sạch hơn** (bản gốc lưu ở `.work/audio_s_higgs_t30/_truoc_doi_take/vong{1,2,3}/` — L5). Kết quả cuối: **126 câu còn bị cờ "đầu câu bị cắt"** bởi cổng `qc_head_gate.py` ⇒ đưa vào `CanNghe_Tap30_VI_higgs.md` để nghe tay.

> **Đặc tính đã biết của cổng (không phải lỗi mới):** cổng đầu câu cờ nhiều với tiếng Việt vì Whisper Base phiên âm sai âm đầu từ. Mốc so sánh: **Tập 43 VI cờ 117/240**, nhận 39 take, còn 78 câu trong danh sách nghe. Tập 30 VI: cờ 177/240, nhận 59, còn 126 — **cùng cơ chế, không sửa cổng dùng chung giữa lượt** (L8).

### 3.3 Nền đầu file ("tiếng ngân nga") + NHẠC INTRO KÊNH — kiểm theo yêu cầu người dùng

**Trạng thái: ĐẠT sau khi sửa lỗi (09/12/2026).** Bản gốc của báo cáo này (lúc 05:22) đã **kết luận sai** — xem hộp cảnh báo bên dưới.

**a) Nhạc intro kênh `bgm_music_box.mp3` (quy tắc A4.4) — cổng `qc_intro_gate.py` ĐẠT 5/5:**

| Mục đo | Ngưỡng | VI | EN | JA |
|---|---|---:|---:|---:|
| ① Hệ số LSQ music_box trong 22,41 s đầu | ≥ 0,05 | **0,827** | **0,823** | **0,829** |
| ② Năng lượng do nhạc intro chiếm trong intro | ≥ 25 % | **99,7 %** | **99,7 %** | **99,7 %** |
| ③ Tương quan nửa sau intro | ≥ 0,50 | **0,999** | **0,999** | **0,999** |
| ④ Mức nhạc intro trong master | ∈ [−35, −12] dBFS | **−16,2** | **−16,2** | **−16,1** |
| ⑤ Hình dạng khớp track gốc | lệch ≤ 1 s | 0,0–12,9 s = 0,0–12,9 s | như | như |

**b) Mức theo cửa sổ (master T30 VI, đo RMS):**

| Cửa sổ | Trước khi sửa (thiếu intro) | **Sau khi sửa** | Ý nghĩa |
|---|---:|---:|---|
| 0–2 s | −43,1 | **−16,9** | nhạc intro kênh |
| 2–10 s | −47,7 | **−16,7** | nhạc intro kênh |
| 10–20 s | −46,4 | **−15,6** | nhạc intro kênh (tắt dần) |
| 20–22,41 s | −38,0 | **−24,0** | đuôi intro tắt dần + drone |
| 22,41–30 s | (lời đầu 23,0 s) | **−13,2** | lời đọc bắt đầu |
| 30–45 s | −14,7 | **−14,0** | lời đọc |

**⇒ Nhạc intro thấp hơn lời ~3,5 dB** (−16,7 vs −13,2 dBFS) — đúng chuẩn A4.4 "thấp hơn lời 4 dB". Sàn nền trầm V4 vẫn chạy xuyên tập.

> ⚠ **GHI CHÚ — KẾT LUẬN CŨ ĐÃ BỊ BÁC BỎ.** Bản gốc ghi *"ĐẠT — nền ngân nga CÓ ĐẦY ở đầu file, khớp Tap43 từng dB"*. **Sai**, vì cổng đo cũ chỉ đo **sàn nền trầm** (dải −52…−38 dBFS, không thấy nhạc intro ở −21 dBFS) và mốc đối chiếu "Tap43" **mang cùng lỗi** ⇒ phép so sánh khớp với **cùng một khiếm khuyết**. Nguyên nhân gốc + phạm vi + bản vá: `90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md`; luật chống tái diễn: **A17** (`AGENTS.md`) + cổng `qc_intro_gate.py` + tự kiểm trong `build_audio3.py`.

### 3.4 Nhạc nền theo hồi (A10)

| Hồi | Mood trong kịch bản | File bed (sau khi sửa) | Cổng A10 |
|---|---|---|---|
| 1 | "Tiếng Dark Ambient âm u, tiếng nhịp tim đập chậm…" | `bgm_ambient_deep.mp3` | ✅ |
| 2 | "Tiếng đàn Cello trầm u uất hòa cùng tiếng piano tối giản… và nhịp drone điện tử" | `bgm_cello_sad.mp3` + `bgm_piano_minimal.mp3` + `bgm_sub_drone.mp3` | ✅ |
| 3 | "Tiếng bass nặng trĩu, tiếng đồng hồ tích tắc dồn dập…" | `bgm_sub_drone.mp3` | ✅ |
| 4 | "Âm thanh vĩ cầm dồn dập, giằng xé…" | `bgm_violin_heart.mp3` | ✅ |
| 5 | "Tiếng Piano độc tấu trầm buồn, sâu lắng… ấm áp" | `bgm_piano_warm.mp3` | ✅ |

## 4. Tiếng Anh

- **Số câu:** 240 · **Thời lượng master:** 2034.1 s (~33,9 phút) · `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30_EN/xuat_ban/Tap30_EN_master.mp3` (48,8 MB) + `Tap30_EN_master.wav` + `Tap30_EN.srt` + `CanNghe_Tap30_EN_higgs.md`
- **Bộ giọng mẫu (bảng gán vai RIÊNG Tập 30):** H = `H_EN` · D = `D_EN` · C = `C_EN` · N1 = `W_MALE_YOUNG_EN` · N2 = `W5_HIGH_EN`
- **F0 trung vị theo vai (đo trên bản đọc):** H 111,1 · D 84,1 · **N1 173,3** · C 189,0 · N2 292,7 Hz
- **CER:** median **0,00%** · mean 0,88% · max 8,7% (ngưỡng multi-take 2%)
- **UTMOSv2 MOS:** TB **3,41** / 5,0 (min 2,34 · max 4,05) ✅
- **A13:** trung vị nghỉ **0,85 s** (≥ 0,60) · nghỉ < 0,40 s: **0/235 = 0%**
- **A14 · H24:** ĐẠT · **EBUR128:** I = −16,2 LUFS · TP = −1,7 dBFS · LRA = 3,8 LU
- **Nền đầu file:** ĐẠT — 0–2 s −43,7 · 2–10 s −48,2 · 10–20 s −46,9 dBFS (khớp Tap43)

### 4.1 Multi-take

| Vòng | Thư mục take | Câu sinh lại | Nhận | Giữ gốc |
|---:|---|---:|---:|---:|
| 1 | `audio_s_higgs_EN_t30_var1` | 80 | 23 | 57 |
| 2 | `audio_s_higgs_EN_t30_var2` | 69 | 12 | 57 |
| 3 | `audio_s_higgs_EN_t30_var3` | 61 | 9 | 52 |

**44/210 câu được thay bằng bản sạch hơn.** Kết quả cuối: 32 câu còn cờ "đầu câu bị cắt" (nằm trong `CanNghe_Tap30_EN_higgs.md` để nghe tay) · 21 câu CER > 2%.

### 4.2 G9 — **TRƯỢT 1 cặp** (xử lý ở mục 6.5)

| Cặp vai | Khoảng cách | Kết quả |
|---|---:|---|
| H→D | 4,82 nc | ✅ ĐẠT |
| D→N1 | 12,52 nc | ✅ ĐẠT |
| **N1→C** | **1,50 nc** | ❌ **TRƯỢT** (cần ≥ 4,0) |
| C→H | 9,20 nc | ✅ ĐẠT |
| D→C | 14,02 nc | ✅ ĐẠT |
| D→N2 | 21,59 nc | ✅ ĐẠT |
| N2→C | 7,57 nc | ✅ ĐẠT |

**Nguyên nhân:** vai N1 (cư dân G4) dùng `W_MALE_YOUNG_EN` (đọc 173,3 Hz) trong khi bản VI cùng vai dùng `M_BARITONE` (đọc 149,5 Hz) ⇒ ở EN, N1 và chuyên gia C (189,0 Hz) gần như trùng cao độ. Đây cũng là lý do **cùng một nhân vật lại khác giọng giữa VI và EN** (vi phạm G14b).

## 5. Tiếng Nhật

- **Số câu:** 240 · **Thời lượng master:** 2409.5 s (~40,2 phút) · `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30_JA/xuat_ban/Tap30_JA_master.mp3` (57,8 MB) + `Tap30_JA_master.wav` + `Tap30_JA.srt` + `CanNghe_Tap30_JA_higgs.md`
- **Bộ giọng mẫu (bảng gán vai RIÊNG Tập 30):** H = `H_JA` · D = `D_JA` · C = `C_JA` · N1 = `W_MALE_YOUNG_JA` · N2 = `W5_HIGH_JA`
- **F0 trung vị theo vai (đo trên bản đọc):** H 123,1 · D 85,4 · N1 174,6 · C 229,7 · **N2 282,4** Hz
- **CER:** median **9,66%** · mean 10,19% · max 28,1% (ngưỡng multi-take 15%)
- **UTMOSv2 MOS:** TB **3,11** / 5,0 (min 1,75 · max 4,00) ✅
- **A13:** trung vị nghỉ 0,85 s · nghỉ < 0,40 s: 0% · **A14 · H24: ĐẠT**
- **EBUR128:** I = −16,2 LUFS · TP = −1,8 dBFS · LRA = 4,4 LU
- **Nền đầu file:** ĐẠT — 0–2 s −43,8 · 2–10 s −48,4 · 10–20 s −47,1 dBFS

### 5.1 Multi-take (1 vòng theo quyết định của người dùng)

| Vòng | Thư mục take | Câu sinh lại | Nhận | Giữ gốc |
|---:|---|---:|---:|---:|
| 1 | `audio_s_higgs_JA_t30_var1` | 100 | 40 | 60 |

**40/100 câu được thay bằng bản sạch hơn.** Kết quả cuối: 46 câu còn cờ "đầu câu bị cắt" (nằm trong `CanNghe_Tap30_JA_higgs.md` để nghe tay) · 25 câu CER > 15% · 1 câu UNKNOWN.

### 5.2 Cặp vai nói liền kề (G9)

| Cặp vai | Khoảng cách | Kết quả |
|---|---:|---|
| H→D | 6,33 nc | ✅ ĐẠT |
| D→N1 | 12,38 nc | ✅ ĐẠT |
| N1→C | 4,75 nc | ✅ ĐẠT |
| C→H | 10,80 nc | ✅ ĐẠT |
| D→C | 17,13 nc | ✅ ĐẠT |
| D→N2 | 20,71 nc | ✅ ĐẠT |
| **N2→C** | **3,58 nc** | ❌ **TRƯỢT** (cần ≥ 4,0) — theo quyết định mục 6.5 |

## 6. Quyết định & bài học trong lượt sản xuất (L6)

### 6.1 `vi_numbers()` bỏ khoảng trắng ⇒ "G4" thành "Gbốn" (script dùng chung — L9)
Payload VI trên đĩa **đã đúng** ("G bốn"), nhưng code repo dính số vào chữ ⇒ "Gbốn". Đã vá lại (giữ khoảng trắng sau chữ cái) + **kiểm hồi quy Tập 01: diff không đổi so với nền** (4 câu + 18 dòng cảm xúc vốn đã lệch do file diễn xuất) ⇒ an toàn. Sau khi vá: **payload 3 ngôn ngữ 0 diff**.

### 6.2 Bed nhạc nền Hồi 2 và Hồi 5 sai mood kịch bản (A10)
`EPISODES["30"]["bed"]` dùng `bgm_cello_sad` (thiếu piano + drone) cho Hồi 2 và `bgm_piano_minimal` cho Hồi 5 (kịch bản đòi piano ấm). Đã sửa theo đúng kịch bản ⇒ cổng A10 T30 đạt **5/5 hồi**. Bản gốc: `.work/_cu/t30_20261208_script/edition.py.bak_20261208_bed`.

### 6.3 Generator T30 phải tách pha `--phase` (chuẩn commit 8e3f3dce)
`.work/generate_higgs_prod_t30.py` cũ là kiểu "một lèo" ⇒ bộ điều phối `run_audio_qc.py` từ chối chạy. Đã viết lại theo mẫu Tập 43 (`gen|asr|pick|utmos|finalize`), có `wait_for_free_higgs()` chờ tối đa 6 giờ rồi **dừng hẳn** (M7). Bản cũ: `.work/_cu/t30_20261208_script/generate_higgs_prod_t30.py.bak_20261208`.

### 6.4 Rò rễ vai: generator cũ đọc bảng gán vai CHUNG của Tập 26–29
`higgs_paths.ROLE_MAP` trỏ `g9_role_map{,_EN,_JA}.json` ⇒ vai N1/N2 của Tập 30 bị gán sai. Đã nối bảng **riêng** `g9_role_map{,_EN,_JA}_t30.json` trong generator T30 (không đụng script dùng chung).

### 6.5 G9 ở EN và JA — người dùng chốt **GIỮ NGUYÊN GIỌNG, ghi hạn chế** (09/12/2026)
Đo lại từ manifest lượt 26/11 trên **bản đọc**: EN `N1→C` = **1,44 nc** (N1 173,9 Hz vs C 189,0 Hz) · JA `N2→C` = **3,49 nc** (N2 282,4 Hz vs C 230,8 Hz). Cả hai dưới ngưỡng 4,0.

**Người dùng đã được hỏi (L4 — đổi giọng nhân vật) và chốt 09/12/2026: GIỮ NGUYÊN cả hai giọng, ghi rõ hạn chế G9 vào báo cáo.** ⇒ Không sinh `M_BARITONE_EN/JA`, không lấy take `ja_s606` cho vai N2 JA; script `.work/prepare_t30_voices.py` **không** chạy.

Phương án đã được trình bày nhưng **không chọn** (để tham khảo khi cần sửa sau): đồng bộ `M_BARITONE_EN`/`M_BARITONE_JA` (cùng prompt + cùng seed 1010 của bản VI ⇒ cùng một người ở VI/EN/JA, G14b) và lấy take `ja_s606` (315,8 Hz) cho vai N2 JA; nếu thực hiện thì chỉ cần sinh lại **10 câu vai N1 (EN)** + **5 câu vai N2 (JA)**, đo lại G9 và trộn lại master.

**Hệ quả cần ghi nhớ:** ở Tập 30, vai N1 là *cùng một nhân vật* (cư dân chung cư G4) nhưng **nghe khác giọng giữa VI và EN** (VI dùng `M_BARITONE` 149,5 Hz · EN dùng `W_MALE_YOUNG_EN` 173,3 Hz) ⇒ vi phạm G14b ở bản EN. Vai N2 nghe gần chuyên gia C ở bản JA (3,49 nc) ⇒ khó phân biệt bằng tai.

### 6.6 Người dùng chốt giảm số vòng multi-take của JA còn **1 vòng** (09/12/2026)
Sau khi quan sát thời gian thực tế (VI 5,1 h · EN 3,0 h với 3 vòng), người dùng chốt JA chỉ chạy **1 vòng multi-take** để rút ngắn thời gian ⇒ đã dừng chuỗi JA (mã −15) và khởi động lại `run_audio_qc.py --ep 30 --lang ja --rounds 1` (bộ điều phối tự bỏ qua phần đã xong theo state).

### 6.7 Sự cố giới hạn 4 giờ của lệnh nền
Tiến trình VI bị hệ thống cắt giữa vòng 3 (không mất dữ liệu: không có file WAV cắt cụt, manifest khớp 65/65). Khôi phục bằng cơ chế state của bộ điều phối (`chạy lại = chạy tiếp`) và chuyển sang chạy **tách rời (nohup)** + chuỗi tự động EN → JA (`.work/chain_t30_new.py`) để không còn bị giới hạn này.

## 7. Hạn chế đã biết

1. **UTMOS tiếng Việt 2,62 / 5,0 (< 3,0)** — nguyên nhân là bộ giọng mẫu (Tập 43: 2,63 · Tập 42: 2,61). Đạt 3,0 bắt buộc phải đổi bộ giọng mẫu ⇒ vi phạm G8/G13 ⇒ **cần người dùng duyệt**.
2. **CER tiếng Việt là CẬN TRÊN** (A15): Whisper Base yếu tiếng Việt, sàn median ~11%. Ngưỡng multi-take 15% ⇒ **không sinh lại hàng loạt**.
3. **Còn câu bị cờ "đầu câu bị cắt" bởi cổng:** VI **126 câu** (đặc tính cổng với tiếng Việt, xem 3.2) · EN **32 câu** · JA **46 câu** + 1 câu UNKNOWN. Tất cả nằm trong `CanNghe_Tap30_{VI,EN,JA}_higgs.md` để nghe tay.
4. **G9 trượt ở EN và JA — người dùng đã chốt giữ nguyên giọng (mục 6.5):**
   - **EN `N1→C` = 1,50 nc** (N1 173,3 Hz · C 189,0 Hz) — cặp vai liền kề dễ lẫn.
   - **JA `N2→C` = 3,58 nc** (N2 282,4 Hz · C 229,7 Hz) — sát ngưỡng 4,0 (đo lại trên bản đọc lượt này).
   - **VI đạt toàn bộ 10 cặp** (mục 3.1) — nên cùng một vai N1 nghe **khác giọng giữa VI và EN** (vi phạm G14b).
   ⇒ Hai cặp này **phải nghe tay trong master**, đã đưa vào bảng `CanNghe_*_higgs.md`.

5. ~~**THIẾU NHẠC INTRO KÊNH `bgm_music_box.mp3` — vi phạm A4.4.**~~ **ĐÃ KHẮC PHỤC 09/12/2026:**
   - Nguyên nhân gốc: `build_audio3.py:253-258` — `silence_id = ED.EP.get("silence_cue")` = **None** cho tập không khai báo ⇒ so khớp `m.get("id") == silence_id` ⇒ **None == None** khớp marker `INTRO` (không có trường `"id"`) ⇒ dòng 258 ghi đè `music[0:22,41 s]` bằng sàn nền ⇒ **xoá sạch nhạc intro**.
   - Đã vá + thêm **cổng bắt buộc `qc_intro_gate.py`** + **tự kiểm trong lúc trộn** + **luật A17** trong `AGENTS.md`.
   - **Đã dựng lại master cả 3 ngôn ngữ** (VI/EN/JA) — cổng A4.4 **ĐẠT 5/5**, loudness giữ nguyên −16,2 LUFS / TP ≤ −1,7 dBFS, thời lượng không đổi.
   - Phạm vi lịch sử: lỗi có từ commit khởi tạo, ảnh hưởng **12 tập không khai báo `silence_cue`** (30, 31, 32, 35, 36, 39, 40, 41, 42, 43, 70, JH) — **T36/T41/T42/T43 vẫn còn master cũ thiếu intro, chờ dựng lại** (xem báo cáo lỗi).
   - Chi tiết: `90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md`.

## 8. Tài sản tạo ra

**Tóm tắt file bàn giao (3 ngôn ngữ):** mỗi ngôn ngữ gồm `TapXX_master.mp3` (thành phẩm chính, 48–58 MB) + `TapXX_master.wav` (bản wav 48 kHz stereo) + `TapXX.srt` (phụ đề đo theo timeline thật) + `CanNghe_TapXX_higgs.md` (bảng câu cần nghe kiểm).

**Bản dựng lại 09/12/2026 (sau khi sửa lỗi A4.4):** cả 3 master đã dựng lại có nhạc intro kênh; bản cũ (thiếu intro) lưu ở `.work/_cu/t30_20261208_script/master_cu_thieu_intro/` (3 file mp3) để đối chiếu. Thời lượng không đổi (1981,6 / 2034,1 / 2409,5 s) ⇒ timeline và SRT giữ nguyên hiệu lực.

**Vệ sinh ổ đĩa:** đã dọn các file trộn trung gian của Tập 30 (`audio_mix_raw*_t30*.wav`, `audio_master_*_t30.wav`, các thư mục take `audio_s_higgs*_t30_var*`) — chuyển vào Thùng rác (khôi phục được) ⇒ **cần dọn Thùng rác để lấy lại ~2,6 GB**. Còn tồn ~9,4 GB stems của Tập 36/41/42/43 (QC artifact, không phải thành phẩm) — **chưa xoá**, chờ người dùng quyết.

**Tiếng Việt:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30/xuat_ban/Tap30_master.mp3` · `Tap30_master.wav` · `Tap30.srt` · `CanNghe_Tap30_VI_higgs.md`

**Tiếng Anh:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30_EN/xuat_ban/Tap30_EN_master.mp3` · `Tap30_EN_master.wav` · `Tap30_EN.srt` · `CanNghe_Tap30_EN_higgs.md`

**Tiếng Nhật:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap30_JA/xuat_ban/Tap30_JA_master.mp3` · `Tap30_JA_master.wav` · `Tap30_JA.srt` · `CanNghe_Tap30_JA_higgs.md`
