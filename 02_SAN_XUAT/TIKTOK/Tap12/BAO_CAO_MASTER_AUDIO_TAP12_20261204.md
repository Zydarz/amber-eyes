# BÁO CÁO MASTER AUDIO TIKTOK — TẬP 12 (VI / EN / JA)

*Ngày: 04/12/2026 · Người thực hiện: AI (theo `KE_HOACH_TIKTOK.md`, `QUY_TAC_HIGGS_MAC.md`, `AGENTS.md`)*
*Nguồn câu: `02_SAN_XUAT/TIKTOK/Tap12{,_EN,_JA}/SPEC_AUDIO_CLIP_TAP12.json` — 6 clip × 49 câu/ngôn ngữ*

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| File xuất | **18 master** (6 clip × 3 ngôn ngữ), mỗi clip có `.wav` 48 kHz stereo + `.mp3` 256 kbps |
| Voice stem (H31) | **18 file** `TK{1-6}_voice_stem.mp3` (192 kbps) — để đo timeline/ASR sau này |
| Cổng master (LUFS · TP · dài · câm) | **18/18 ĐẠT** |
| CER chuẩn hoá (Q3a) | VI **8,15 %** · EN **0,56 %** · JA **6,96 %** |
| G9 trong từng clip | **6/6 ĐẠT mỗi ngôn ngữ** (cặp gần nhất D–H: 4,68 / 5,60 / 6,59 nửa cung) |
| Nghe duyệt bằng tai người | **CHƯA** — chờ người dùng |

## 2. Quy trình đã chạy

| Bước | Việc | Công cụ |
|---|---|---|
| 1 | Đọc luật + kế hoạch Clip Tập 12 (6 TK) + spec 3 ngôn ngữ | — |
| 2 | Sinh giọng Higgs Audio v3 (MLX) `bosonai/higgs-audio-v3-tts-4b`, pre-encode 1 lần/vai (M1), cắt đuôi câm (M3) | `.work/generate_higgs_prod_tk12_all.py` |
| 3 | Cổng từng file câu (M3b): câm giữa ≤ 1,0 s, tỉ lệ có lời ≥ 70 % | `.work/qc_tk12_sentences.py` |
| 4 | Sinh lại 3 câu trượt M3b (variant 1) | `.work/regen_tk12.py` |
| 5 | Trộn BGM (ducking theo đường bao giọng) + nền môi trường tổng hợp; lưu voice stem; loudnorm 2 lượt | `.work/build_tiktok_master_audio_tk12.py` |
| 6 | Cổng master 4 tiêu chí trên WAV **và** MP3 | `.work/qc_master_audio_tk12.py` |
| 7 | Đo CER 3 vế + F0 + G9 theo clip | `.work/qc_tk12_cer3.py`, `.work/_tk12_update_manifest_cer.py` |

## 3. Số đo master (đo trên file thành phẩm)

| Ngôn ngữ | Clip | Thời lượng | LUFS (I) | True peak WAV | True peak MP3 | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 49.72 s | -15.99 | -1.73 dBFS | -1.72 dBFS | 0 | ĐẠT |
| VI | TK2 | 51.28 s | -16.00 | -2.37 dBFS | -2.37 dBFS | 0 | ĐẠT |
| VI | TK3 | 45.44 s | -16.00 | -3.02 dBFS | -3.02 dBFS | 0 | ĐẠT |
| VI | TK4 | 45.20 s | -16.00 | -2.18 dBFS | -2.18 dBFS | 0 | ĐẠT |
| VI | TK5 | 53.98 s | -16.00 | -2.16 dBFS | -2.16 dBFS | 0 | ĐẠT |
| VI | TK6 | 51.84 s | -15.99 | -2.31 dBFS | -2.31 dBFS | 0 | ĐẠT |
| EN | TK1 | 49.00 s | -16.02 | -1.50 dBFS | -1.50 dBFS | 0 | ĐẠT |
| EN | TK2 | 48.08 s | -16.04 | -1.71 dBFS | -1.71 dBFS | 0 | ĐẠT |
| EN | TK3 | 48.68 s | -16.00 | -1.71 dBFS | -1.71 dBFS | 0 | ĐẠT |
| EN | TK4 | 45.76 s | -15.98 | -1.50 dBFS | -1.50 dBFS | 0 | ĐẠT |
| EN | TK5 | 56.26 s | -16.03 | -1.50 dBFS | -1.49 dBFS | 0 | ĐẠT |
| EN | TK6 | 45.92 s | -16.00 | -1.50 dBFS | -1.50 dBFS | 0 | ĐẠT |
| JA | TK1 | 55.52 s | -16.00 | -2.04 dBFS | -2.04 dBFS | 0 | ĐẠT |
| JA | TK2 | 55.64 s | -16.01 | -1.84 dBFS | -1.85 dBFS | 0 | ĐẠT |
| JA | TK3 | 56.92 s | -16.00 | -2.31 dBFS | -2.31 dBFS | 0 | ĐẠT |
| JA | TK4 | 55.40 s | -16.00 | -2.28 dBFS | -2.28 dBFS | 0 | ĐẠT |
| JA | TK5 | 65.42 s | -15.94 | -1.50 dBFS | -1.49 dBFS | 0 | ĐẠT |
| JA | TK6 | 54.76 s | -16.00 | -1.50 dBFS | -1.50 dBFS | 0 | ĐẠT |

## 4. Giọng đọc — CER, F0, G9

| Ngôn ngữ | Số câu | CER chuẩn hoá | CER thô (bản đầu, chưa chuẩn hoá) | Max | Câu > 2 % |
|---|---:|---:|---:|---:|---:|
| VI | 49 | 8.15 % | 9.91 % | 19.0 % | 45/49 |
| EN | 49 | 0.56 % | 1.71 % | 4.8 % | 7/49 |
| JA | 49 | 6.96 % | 16.35 % | 23.1 % | 35/49 |

**F0 trung vị (Hz):** VI H 114.5, C 206.9, D 87.4, N1 184.9 · EN H 114.0, C 186.8, D 82.5, N1 164.1 · JA H 123.1, C 222.2, D 84.1, N1 212.4

**G9 từng clip** — cặp vai gần nhau nhất mỗi ngôn ngữ:
- VI: TK1 D–H 4.68 · TK2 D–H 4.68 · TK3 C–H 10.24 · TK4 D–H 4.68 · TK5 D–H 4.68 · TK6 C–H 10.24
- EN: TK1 D–H 5.60 · TK2 D–H 5.60 · TK3 C–H 8.55 · TK4 D–H 5.60 · TK5 D–H 5.60 · TK6 C–H 8.55
- JA: TK1 D–H 6.59 · TK2 D–H 6.59 · TK3 C–H 10.23 · TK4 D–H 6.59 · TK5 D–H 6.59 · TK6 C–H 10.23

**Ghi chú CER (trung thực):** bản sinh đầu tiên tính CER bằng hàm thô `vi_cer.cer()` (không chuẩn hoá số/kana) nên ra VI 10,71 % · JA 16,90 %. Đo lại bằng `cer_pair` (Q3a: chuẩn hoá **cả hai vế** — số → chữ, kanji/kana → hiragana) cho VI 8,15 % · JA 6,96 %. Ngưỡng G12 là **< 2 %** ⇒ **EN ĐẠT, VI và JA CHƯA ĐẠT**. Lỗi còn lại là thanh điệu/đồng âm của engine (ví dụ VI: “phục tùng” → “phục tụng”, “dám” → “giám”; JA: “昼夜” → “中野”, “深淵” → “真言”), không phải lỗi cắt ghép. Đây là mức của các tập trước (Tập 06 VI 14,61 % thô; Tập 11 VI 16,81 % thô), không phải thoái bộ — nhưng **không được báo là đạt G12**.

## 5. Điều chỉnh trong lượt này (đã ghi vào spec)

- Đệm đầu 0,20 s + đệm cuối 0,90 s cho mọi clip (trước đó chữ cuối bị cắt ngang và 4 clip dưới 45 s)
- EN TK4: nới pause_after 0,4/0,5×5/0,6 → 0,8/0,9×5/1,0 (+2,8 s) để đạt 45,76 s — đã cập nhật SPEC_AUDIO_CLIP_TAP12.json (bản EN) và est_dur_s 45,0 → 45,8

## 6. Việc người dùng phải làm

1. **Nghe duyệt 3 bản đầu** (VI TK1, EN TK4, JA TK5) để chốt chất lượng giọng trước khi đăng.
2. Quyết định có chạy **vòng multi-take** cho các câu VI/JA CER cao (≥ 10 %) hay chấp nhận mức hiện tại — multi-take cần ~30–60 phút và vẫn khó xuống dưới 2 %.
3. Xác nhận **BGM** dùng đúng 4 track MiniMax (`bgm_cello_sad`, `bgm_ambient_deep`, `bgm_piano_minimal`, `bgm_violin_heart`) và điều khoản thương mại MiniMax trước khi bật kiếm tiền (provenance ghi “chưa kiểm”).
4. **SFX** trong kế hoạch clip (`amb_wind_cold`, `fx_crowd_applause`, `fx_stinger`…) **chưa có trong master audio** — theo quy trình cũ, SFX được thêm ở bước dựng video, không trộn vào master.
