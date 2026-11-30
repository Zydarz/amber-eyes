# Báo cáo sản xuất Audio — Tập 28 · bản EN

## B4. Báo cáo sản xuất Audio — EN (đo thật, 2026-11-25)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac M2, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H_EN.wav` · D `D_EN.wav` · C `C_EN.wav` · N1 `N1_EN.wav` · N2 `N2_EN.wav` |
| Số câu | **240** (parity 1:1 với bản VI) |
| Cổng M3b (từng câu) | **240 OK · 0 NGHE · 0 TRIM · 0 REGEN** ⇒ yêu cầu 0 REGEN / 0 TRIM: ĐẠT |
| Whisper CER (base, CPU) | trung vị **0.00 %** · trung bình **0.99 %** · vượt ngưỡng 2 %: **54/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **3.44**/5,0 · thấp nhất 2.49 · cao nhất 3.99 |
| G9 — F0 trung vị trên bản đã sinh | D 85.1 Hz · H 112.7 Hz · C 186.0 Hz · N1 166.7 Hz · N2 229.7 Hz |
| G9 — cặp vai liền kề | H-N1 6.78 nc · N1-H 6.78 nc · H-D 4.86 nc · D-H 4.86 nc · H-C 8.68 nc · C-H 8.68 nc · H-N2 12.33 nc · N2-D 17.19 nc · D-C 13.54 nc (ngưỡng ≥ 4,0 nc) |
| A13 — nhịp nghỉ sau trộn | trung vị nghỉ **0.85 s** (≥ 0,60 s) · nghỉ < 0,40 s: **0 %** (≤ 25 %) ⇒ ĐẠT |
| A14 — không mất giọng | khoảng mất giọng > 3,5 s: **0** · câm trong câu > 1,0 s: **0** ⇒ ĐẠT |
| H24 — sóng badge (theo vai) | C trần 2.8%, lệch 0.26, p95 0.90 · D trần 2.2%, lệch 0.26, p95 0.90 · H trần 1.6%, lệch 0.26, p95 0.90 · N1 trần 2.4%, lệch 0.25, p95 0.90 · N2 trần 2.4%, lệch 0.25, p95 0.90 ⇒ ĐẠT |
| Master audio | **1982.28 s (~33.04 phút)** · I = **-16.2 LUFS** (chuẩn −16 ± 1) · TP = **-2.1 dBFS** (≤ −1,5) · LRA = 3.7 LU · 45.37 MB |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_EN/xuat_ban/Tap28_EN_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_EN/xuat_ban/Tap28_EN.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_EN/xuat_ban/CanNghe_Tap28_EN_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep28_en.json` · `.work/g9_f0_t28_en.json` · `.work/audio_s_higgs_EN_t28/qc_voice_sentence.json`

