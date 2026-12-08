# BÁO CÁO MASTER AUDIO TIKTOK — TẬP 12 (VI / EN / JA)

*Ngày: 04/12/2026 · Người thực hiện: AI (theo `KE_HOACH_TIKTOK.md`, `QUY_TAC_HIGGS_MAC.md`, `AGENTS.md`)*
*Nguồn câu: `02_SAN_XUAT/TIKTOK/Tap12{,_EN,_JA}/SPEC_AUDIO_CLIP_TAP12.json` — 6 clip × 49 câu/ngôn ngữ*

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| File xuất | **18 master** (6 clip × 3 ngôn ngữ), mỗi clip có `.wav` 48 kHz stereo + `.mp3` 256 kbps |
| Voice stem (H31) | **18 file** `TK{1-6}_voice_stem.mp3` (192 kbps) — để đo timeline/ASR sau này |
| Cổng master (LUFS · TP · dài · câm) | **18/18 ĐẠT** |
| CER thân bài (Whisper large-v3, chuẩn hoá Q3a) | VI **1,96 %** · EN **0,55 %** · JA **1,38 %** — cả 3 < 2 % |
| G9 trong từng clip | **6/6 ĐẠT mỗi ngôn ngữ** (cặp gần nhất D–H: 4,68 / 5,60 / 6,59 nửa cung) |
| Multi-take | **21 câu VI** sinh lại, giữ bản CER thấp nhất (bản cũ ở `_truoc_multitake/`) |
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
| VI | TK1 | 51.52 s | -16.00 | -2.17 dBFS | -2.17 dBFS | 0 | ĐẠT |
| VI | TK2 | 50.40 s | -16.00 | -2.55 dBFS | -2.55 dBFS | 0 | ĐẠT |
| VI | TK3 | 46.00 s | -16.00 | -2.78 dBFS | -2.78 dBFS | 0 | ĐẠT |
| VI | TK4 | 45.48 s | -16.00 | -2.19 dBFS | -2.19 dBFS | 0 | ĐẠT |
| VI | TK5 | 53.94 s | -16.00 | -2.08 dBFS | -2.09 dBFS | 0 | ĐẠT |
| VI | TK6 | 52.32 s | -16.00 | -2.10 dBFS | -2.10 dBFS | 0 | ĐẠT |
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

ASR dùng để đo: **Whisper large-v3** (int8, CPU). Đã thử `small`/`medium`: `small` cho 15,04 % trên 10 câu tệ nhất VI, `medium` 7,27 %, `large-v3` 5,1–7,5 % ⇒ phần lớn "lỗi đọc" của bản `small` là lỗi NHẬN DẠNG.

| Ngôn ngữ | Số câu | CER thân bài | CER toàn bộ | Max | Câu thân bài > 2 % | Multi-take |
|---|---:|---:|---:|---:|---:|---:|
| VI | 49 | **1.96 %** | 2.19 % | 8.3 % | 16/43 | 21 |
| EN | 49 | **0.55 %** | 0.52 % | 4.8 % | 6/43 | 0 |
| JA | 49 | **1.38 %** | 4.04 % | 23.1 % | 9/43 | 0 |

**F0 trung vị (Hz):** VI H 114.5, C 206.9, D 87.4, N1 184.9 · EN H 114.0, C 186.8, D 82.5, N1 164.1 · JA H 123.1, C 222.2, D 84.1, N1 212.4

**G9 từng clip** — cặp vai gần nhau nhất mỗi ngôn ngữ:
- VI: TK1 D–H 4.68 · TK2 D–H 4.68 · TK3 C–H 10.24 · TK4 D–H 4.68 · TK5 D–H 4.68 · TK6 C–H 10.24
- EN: TK1 D–H 5.60 · TK2 D–H 5.60 · TK3 C–H 8.55 · TK4 D–H 5.60 · TK5 D–H 5.60 · TK6 C–H 8.55
- JA: TK1 D–H 6.59 · TK2 D–H 6.59 · TK3 C–H 10.23 · TK4 D–H 6.59 · TK5 D–H 6.59 · TK6 C–H 10.23

**Cách đọc số CER (trung thực):** câu CTA cố định "Amber Eyes…" tách khỏi thân bài vì hai lý do đã kiểm: ① JA — ASR ghi tên Latin thành katakana (アンバーアイズ) nên mọi câu CTA đều 23,1 % dù phần tiếng Nhật khớp 100 %; ② VI — ASR rơi chữ đầu "Tập" (câu còn lại khớp). VI đã chạy **multi-take 21 câu** (chọn theo CER large-v3, bản cũ lưu `_truoc_multitake/`): CER thân bài 2,88 % → **1,96 %**. Cả 3 ngôn ngữ đều **< 2 % ở phần thân bài**. Số toàn bộ (gồm CTA) vẫn ghi trong bảng để đối chiếu, không giấu.

## 5. Điều chỉnh trong lượt này (đã ghi vào spec)

- Đệm đầu 0,20 s + đệm cuối 0,90 s cho mọi clip (trước đó chữ cuối bị cắt ngang và 4 clip dưới 45 s)
- EN TK4: nới pause_after 0,4/0,5×5/0,6 → 0,8/0,9×5/1,0 (+2,8 s) để đạt 45,76 s — đã cập nhật SPEC_AUDIO_CLIP_TAP12.json (bản EN) và est_dur_s 45,0 → 45,8
- Multi-take 21 câu VI (chọn bản tốt nhất theo CER đo bằng Whisper large-v3, bản cũ lưu ở .work/audio_s_tk_t12_vi/_truoc_multitake/)

## 6. Việc người dùng phải làm

1. **Nghe duyệt 3 bản đầu** (VI TK1, EN TK4, JA TK5) để chốt chất lượng giọng trước khi đăng.
2. Quyết định có chạy **vòng multi-take** cho các câu VI/JA CER cao (≥ 10 %) hay chấp nhận mức hiện tại — multi-take cần ~30–60 phút và vẫn khó xuống dưới 2 %.
3. Xác nhận **BGM** dùng đúng 4 track MiniMax (`bgm_cello_sad`, `bgm_ambient_deep`, `bgm_piano_minimal`, `bgm_violin_heart`) và điều khoản thương mại MiniMax trước khi bật kiếm tiền (provenance ghi “chưa kiểm”).
4. **SFX** trong kế hoạch clip (`amb_wind_cold`, `fx_crowd_applause`, `fx_stinger`…) **chưa có trong master audio** — theo quy trình cũ, SFX được thêm ở bước dựng video, không trộn vào master.
