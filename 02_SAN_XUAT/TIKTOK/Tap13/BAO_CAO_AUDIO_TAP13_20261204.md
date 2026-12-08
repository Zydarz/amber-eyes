# BÁO CÁO AUDIO TIKTOK — TẬP 13 (VI / EN / JA)

*Ngày: 04/12/2026 · Người thực hiện: AI (theo `KE_HOACH_TIKTOK.md`, `QUY_TAC_HIGGS_MAC.md`, `AGENTS.md`)*
*Nguồn câu: `02_SAN_XUAT/TIKTOK/Tap13{,_EN,_JA}/SPEC_AUDIO_CLIP_TAP13.json` — 6 clip × 50 câu/ngôn ngữ*

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| File xuất | **18 master** (6 clip × 3 ngôn ngữ): `.wav` 48 kHz stereo + `.mp3` 256 kbps |
| Voice stem (H31) | **18 file** `TK{1-6}_voice_stem.mp3` (192 kbps) — dùng để đo mốc/ASR sau này |
| Cổng master (T4 dài · T5 LUFS/TP · T6 câm) | **18/18 ĐẠT** |
| Cổng "không mất giọng" (thay A14, đo trên stem) | **18/18 ĐẠT** — 50/50 câu mỗi ngôn ngữ đều có giọng |
| CER thân bài (Whisper large-v3, chuẩn hoá Q3a) | VI **1,57 %** · EN **0,27 %** · JA **1,15 %** — cả 3 < 2 % |
| **G9 theo clip** | **18/18 ĐẠT** — 0/17 cặp vai liền kề dưới 4 nửa cung (cả 3 ngôn ngữ) |
| Multi-take | **16 câu VI** sinh thêm 2 biến thể, **9 câu đổi sang bản tốt hơn** |
| Đổi vai theo quyết định người dùng | `TK1.01#5`: **N1 → N2** ở cả 3 ngôn ngữ (xem §7) |
| Nghe duyệt bằng tai người | **CHƯA** — chờ người dùng |

## 2. Quy trình đã chạy

| Bước | Việc | Công cụ |
|---|---|---|
| 1 | Đọc `QUY_TAC_HIGGS_MAC.md`, `KE_HOACH_TIKTOK.md`, spec 3 ngôn ngữ | — |
| 2 | Sinh giọng Higgs Audio v3 (MLX, `bosonai/higgs-audio-v3-tts-4b`), pre-encode 1 lần/vai (M1), cắt đuôi câm (M3) | `.work/generate_higgs_prod_tk13_all.py` |
| 3 | Cổng từng file câu (M3b) | `.work/qc_tk13_sentences.py` |
| 4 | Sinh lại 7 câu trượt M3b (VI 2 câu × 3 lượt, JA 2 câu) | `.work/regen_tk13.py` |
| 5 | Rút ngắn 1 khoảng câm giữa câu VI TK5.01#4 (6,20 → 5,51 s) | `.work/_tk13_fix_gap.py` |
| 6 | Trộn BGM theo `bgm` từng clip + nền môi trường, ducking, **headroom −3 dBFS**, loudnorm 2 lượt + alimiter | `.work/build_tiktok_master_audio_tk13.py` |
| 7 | Cổng master 4 tiêu chí trên WAV **và** MP3 | `.work/qc_master_audio_tk13.py` |
| 8 | Cổng không mất giọng theo từng câu trên voice stem | `.work/qc_tk13_voice_presence.py` |
| 9 | Đo mức nhạc nền so với lời | `.work/qc_tk13_bed.py` |
| 10 | Đo CER 3 vế (large-v3) + F0 (pyin) + G9 theo clip | `.work/qc_tk13_cer_final.py`, `.work/qc_tk13_g9.py` |
| 11 | Multi-take 16 câu VI CER cao → chọn bản CER thấp nhất → dựng lại 6 clip VI | `.work/multitake_tk13.py`, `.work/_tk13_rebuild.py` |
| 12 | Đổi vai `TK1.01#5` N1 → N2 (3 spec), sinh lại 3 file, dựng lại TK1 cả 3 ngôn ngữ | `.work/_tk13_doi_vai_tk1_05.py`, `.work/_tk13_regen_tk1_05_n2.py` |

## 3. Số đo master (đo trên file thành phẩm)

| Ngôn ngữ | Clip | Thời lượng | LUFS (I) | True peak WAV | True peak MP3 | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 52.04 s | −16.00 | −2.30 dBFS | −2.30 dBFS | 0 | ĐẠT |
| VI | TK2 | 56.04 s | −16.00 | −2.03 dBFS | −2.03 dBFS | 0 | ĐẠT |
| VI | TK3 | 56.90 s | −15.91 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| VI | TK4 | 59.62 s | −16.01 | −2.01 dBFS | −2.02 dBFS | 0 | ĐẠT |
| VI | TK5 | 47.72 s | −16.00 | −1.69 dBFS | −1.69 dBFS | 0 | ĐẠT |
| VI | TK6 | 48.20 s | −16.00 | −2.33 dBFS | −2.33 dBFS | 0 | ĐẠT |
| EN | TK1 | 45.64 s | −15.98 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| EN | TK2 | 52.72 s | −16.00 | −1.50 dBFS | −1.48 dBFS | 0 | ĐẠT |
| EN | TK3 | 58.50 s | −16.02 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| EN | TK4 | 56.02 s | −16.01 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| EN | TK5 | 43.68 s | −16.00 | −1.58 dBFS | −1.58 dBFS | 0 | ĐẠT (dưới mục tiêu 45 s, người dùng chốt giữ) |
| EN | TK6 | 43.60 s | −16.01 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT (dưới mục tiêu 45 s, người dùng chốt giữ) |
| JA | TK1 | 55.36 s | −16.00 | −3.51 dBFS | −3.51 dBFS | 0 | ĐẠT |
| JA | TK2 | 55.28 s | −15.99 | −2.12 dBFS | −2.13 dBFS | 0 | ĐẠT |
| JA | TK3 | 63.06 s | −16.00 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| JA | TK4 | 61.38 s | −16.07 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| JA | TK5 | 55.80 s | −16.04 | −1.50 dBFS | −1.50 dBFS | 0 | ĐẠT |
| JA | TK6 | 54.40 s | −16.00 | −2.38 dBFS | −2.37 dBFS | 0 | ĐẠT |

Cổng đo: `BaoCao_QC_Master_Tap13.json` · báo cáo trộn: `BaoCao_MasterAudio_Tap13_Multilingual.json`.

## 4. Cổng không mất giọng (A14, đo trên voice stem)

Builder đặt từng câu vào đúng mốc cộng dồn (đệm 0,20 s đầu + Σ(thời lượng + `pause_after_s`)) nên biết chính xác cửa sổ thời gian của từng câu. Cổng kiểm 2 điều trên **stem** (không nhạc nền):

1. mỗi câu: tỉ lệ khung 20 ms có giọng trong cửa sổ của nó **≥ 0,45**;
2. khoảng không có giọng dài nhất trong thân clip **≤ 0,75 × thời lượng câu ngắn nhất**.

| Ngôn ngữ | Kết quả | Khoảng lặng dài nhất (thân clip) |
|---|---|---|
| VI | 6/6 ĐẠT | 0,64–0,74 s |
| EN | 6/6 ĐẠT | 0,78–1,22 s |
| JA | 6/6 ĐẠT | 0,70–0,78 s |

Không câu nào bị mất giọng; các khoảng lặng dài nhất đều là ranh giới giữa hai câu.

## 5. Mức nhạc nền so với lời (đo trên master, chia cửa sổ theo stem)

| Ngôn ngữ | Chênh lời − nền (dB) | So với TikTok Tập 12 |
|---|---|---|
| VI | 19,3 – 27,4 dB | 18,6 – 24,8 dB |
| EN | 17,1 – 23,5 dB | 16,0 – 28,5 dB |
| JA | 16,9 – 26,4 dB | 17,1 – 27,4 dB |

Cùng dải với Tập 12 (dựng cùng công thức ducking) ⇒ không clip nào nền lấn lời.

## 6. Giọng đọc — CER, F0, G9

### 6.1 CER (Whisper large-v3, chuẩn hoá Q3a — số đọc bằng chữ cả hai vế)

| Ngôn ngữ | Toàn câu (50) | **Thân bài (44, bỏ CTA)** | CTA (6 câu) |
|---|---:|---:|---:|
| VI | 2,12 % | **1,57 %** | 6,11 % |
| EN | 0,24 % | **0,27 %** | 0,00 % |
| JA | 3,72 % | **1,15 %** | 22,50 % |

- **JA CTA 22,5 % là lỗi ASR, không phải lỗi đọc**: câu CTA chứa tên kênh "Amber Eyes", Whisper phiên âm thành katakana ("アンバーアイズ" / "ナンバーアイズ" / "サンバーアイズ"). Bỏ tên riêng ⇒ JA còn **1,06 %**.
- **VI 1,57 % là cận trên (đo được cao hơn thực tế)**: Whisper VI cắt mất âm tiết đầu của mỗi file. Kiểm chứng bằng 3 phép đo độc lập:
  1. **Đệm 0,5 s im lặng vào đầu file** rồi nghe lại ⇒ câu `TK6.01#4` hiện lại đúng chữ "Công lý" (trước đó ASR bỏ "Công");
  2. **Đo phổ 80 ms đầu** của 4 câu bị cho là mất chữ đầu: mọi file đều **có năng lượng giọng ngay từ khung 10 ms đầu** (biên độ −31…−26 dB, tâm phổ 385–1038 Hz — đúng dạng phụ âm đầu), khác hẳn mẫu đối chứng bắt đầu bằng /m/ ("Mỗi": 30 ms đầu **−240 → −79 dB**, gần như im). Vậy chữ đầu **có trong audio**;
  3. **Đổi model** (`medium`) và đổi tham số giải mã (tắt `no_speech_threshold` / `log_prob_threshold`) ⇒ vẫn cắt chữ đầu ⇒ là hành vi của ASR tiếng Việt, không phải audio thiếu.
  ⇒ 3 câu VI nên nghe kỹ ở đúng chỗ: `TK1.01#6` ("Trong mô hình…"), `TK3.01#4` ("Ngay sau đó…"), `TK3.01#5` ("Thế nhưng khi…").

### 6.2 F0 trung vị (Hz, `librosa.pyin`)

| Ngôn ngữ | H | D | C | N2 |
|---|---:|---:|---:|---:|
| VI | 122,8 | 83,8 | 209,5 | 292,1 |
| EN | 110,0 | 75,8 | 186,9 | 248,5 |
| JA | 116,6 | 81,5 | 219,2 | 279,7 |

(N1 không còn xuất hiện trong bộ TikTok Tập 13 sau khi đổi vai — xem §7.)

### 6.3 G9 theo clip (cặp vai gần nhau nhất)

| Ngôn ngữ | TK1 | TK2 | TK3 | TK4 | TK5 | TK6 |
|---|---|---|---|---|---|---|
| VI | ✅ C–N2 5,75 | ✅ D–H 6,90 | ✅ D–H 5,95 | ✅ D–H 5,97 | ✅ C–H 9,20 | ✅ D–H 5,81 |
| EN | ✅ C–N2 5,50 | ✅ D–H 5,75 | ✅ D–H 7,76 | ✅ D–H 5,20 | ✅ C–H 9,12 | ✅ D–H 5,70 |
| JA | ✅ C–N2 4,82 | ✅ D–H 5,81 | ✅ D–H 6,90 | ✅ D–H 5,63 | ✅ C–H 10,32 | ✅ D–H 6,25 |

Đo trên **17 cặp đổi vai liền kề mỗi ngôn ngữ**: **0 cặp** dưới 4 nửa cung ở cả 3 ngôn ngữ.

## 7. Điều chỉnh trong lượt này

| Việc | Lý do | Bản lưu |
|---|---|---|
| **Đổi vai `TK1.01#5`: N1 → N2** (3 ngôn ngữ, theo quyết định người dùng) | Trước đó TK1 đặt N1 (câu #5) nói liền trước C (#6–#7). Hai giọng mẫu nữ chỉ cách **2,3 nửa cung** (`W6_LOW` ~180 Hz vs `C_NEW_alto-brisk` ~205 Hz) ⇒ G9 trượt ở cả 3 ngôn ngữ (VI 2,35 · EN 2,10 · JA 0,13). Master YouTube Tập 13 **không có cặp nữ↔nữ nào** (0/23 cặp đổi vai) nên đây là vấn đề của thứ tự vai trong spec TikTok, không phải chất lượng sinh giọng. Sau khi đổi: **18/18 clip ĐẠT G9**. N1 không còn xuất hiện trong bộ TikTok Tập 13 (vẫn giữ trong master YouTube). | `.work/_cu/spec_tk13_{vi,en,ja}_20261204_225608.json`, `.work/audio_s_tk_t13_*/_truoc_doi_vai/` |
| **EN `TK1.01#5` dùng bản take F0 251 Hz** (thay bản 231 Hz) | Đổi sang N2 vẫn chỉ cách C **3,72 nửa cung** ở EN (C 187,2 Hz). Sinh 4 take N2 và đo `pyin`: 225,9 / 231,8 / 242,1 / 251,4 Hz. Chọn take **251,4 Hz** (đo trong clip: **257,2 Hz**) ⇒ **5,50 nửa cung** với C. Cùng một giọng mẫu N2 (không đổi danh tính G8), M3b ĐẠT, CER 0,0 %. | `.work/audio_s_tk_t13_en/_truoc_doi_vai/TK1.01_05_v0_231Hz.wav` |
| **Headroom −3 dBFS** trước khi ghi WAV 16-bit + `alimiter` sau loudnorm | Bản trộn đầu tiên có đỉnh mix **+0,21 dBFS** (EN TK3) và +0,02 dBFS (EN TK5) ⇒ WAV clip cứng ⇒ `measured_TP` sai (H31/A11 #201). Nay mọi clip ghi đúng −3,00 dBFS | `.work/_tk13_logs/build.log` (bản cũ) |
| **Multi-take 16 câu VI** (2 biến thể, chọn theo CER large-v3) | 9 câu đổi bản: `TK1.01#5` 11,1→2,0 · `TK4.01#7` 7,4→2,1 · `TK4.01#1` 6,8→2,3 · `TK4.01#8` 5,5→1,1 · `TK3.01#3` 5,3→3,2 · `TK2.01#3` 5,0→2,0 · `TK3.01#8` 4,6→2,3 · `TK2.01#5` 3,8→1,0 · `TK1.01#7` 1,9→0,0. Thân bài VI: 2,76 % → **1,57 %** | `.work/audio_s_tk_t13_vi/_truoc_multitake/`, `multitake_log.json` |
| Rút ngắn khoảng câm giữa VI `TK5.01#4` (6,20 → 5,51 s) | 4 biến thể liên tiếp đều có khoảng câm 1,1–1,3 s ở giữa câu (M3b REGEN) | `.work/audio_s_tk_t13_vi/_truoc_trim_gap/TK5.01_04.wav` |
| Đọc **911 = "chín một một"** (VI) | `vi_numbers()` đổi 911 → "chín trăm mười một" — sai cách đọc số khẩn cấp; kịch bản gốc Tập 13 (2.10#5) viết "ba con số chín một một". Chữ trên hình/phụ đề vẫn là "911" (G6) | — |
| F0 đo bằng `librosa.pyin` thay vì tự tương quan | Bộ cũ chọn hoá âm bậc 2 với giọng nam trầm (`D_EN.wav` đo 168 Hz, `pyin` cho 70,5 Hz) ⇒ G9 báo sai H–D | `.work/qc_tk13_g9.py` |

## 8. Việc người dùng phải làm

1. **Nghe duyệt** (file ghép 6 clip/ngôn ngữ, 0,8 s nghỉ giữa clip):
   - `02_SAN_XUAT/TIKTOK/Tap13/thu_giong/Tap13_TK_all_VI.mp3` (325,3 s)
   - `02_SAN_XUAT/TIKTOK/Tap13_EN/thu_giong/Tap13_TK_all_EN.mp3` (305,0 s)
   - `02_SAN_XUAT/TIKTOK/Tap13_JA/thu_giong/Tap13_TK_all_JA.mp3` (350,1 s)
2. **Nghe kỹ 3 chỗ VI** nghi ASR cắt chữ đầu (xem §6.1): `TK1.01#6`, `TK3.01#4`, `TK3.01#5`.
3. **Nghe lại `TK1.01#5`** ở cả 3 ngôn ngữ — câu duy nhất vừa đổi vai sang N2 (giọng Mèo). Nếu thấy giọng N2 lạc tông so với mạch clip, báo để đổi hướng khác.
4. **Điều khoản BGM**: 5 track dùng trong 6 clip (`bgm_cello_sad`, `bgm_ambient_deep`, `bgm_piano_minimal`, `bgm_violin_heart`, `bgm_piano_warm`) đều là **MiniMax Music**, `provenance.json` ghi `kiem_tra_thuong_mai: "chưa"` — phải kiểm trước khi bật kiếm tiền.
5. **SFX** trong kế hoạch clip (`amb_wind_cold`, `fx_stinger`…) **chưa trộn vào master audio** — theo quy trình cũ, SFX thêm ở bước dựng video.
