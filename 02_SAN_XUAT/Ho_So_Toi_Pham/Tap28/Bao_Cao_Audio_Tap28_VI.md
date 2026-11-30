# Báo cáo sản xuất Audio — Tập 28 · bản VI

## B4. Báo cáo sản xuất Audio — VI (đo thật, 2026-11-26)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac M2, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H.wav` · D `D_NEW_subbass-husky_t02.wav` · C `C_NEW_alto-brisk_t03.wav` · N1 `W6_LOW.wav` · N2 `W_MALE_YOUNG.wav` |
| Số câu | **240** (parity 1:1 với bản EN/JA) |
| Cổng M3b (từng câu) | **240 OK · 0 NGHE · 0 TRIM · 0 REGEN** ⇒ yêu cầu 0 REGEN / 0 TRIM: ĐẠT |
| Whisper CER (base, CPU) | trung vị **11.54 %** · trung bình **11.82 %** · vượt ngưỡng 15 %: **63/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **2.56**/5,0 · thấp nhất 1.73 · cao nhất 3.48 |
| G9 — F0 trung vị trên bản đã sinh | D 86.0 Hz · H 120.6 Hz · C 205.1 Hz · N1 184.6 Hz · N2 173.3 Hz |
| G9 — cặp vai liền kề | H-N1 7.37 nc · N1-H 7.37 nc · H-D 5.85 nc · D-H 5.85 nc · H-C 9.20 nc · C-H 9.20 nc · H-N2 6.27 nc · N2-D 12.12 nc · D-C 15.05 nc (ngưỡng ≥ 4,0 nc) |
| A13 — nhịp nghỉ sau trộn | trung vị nghỉ **0.85 s** (≥ 0,60 s) · nghỉ < 0,40 s: **0 %** (≤ 25 %) ⇒ ĐẠT |
| A14 — không mất giọng | khoảng mất giọng > 3,5 s: **0** · câm trong câu > 1,0 s: **0** ⇒ ĐẠT |
| H24 — sóng badge (theo vai) | C trần 2.4%, lệch 0.24, p95 0.90 · D trần 1.6%, lệch 0.25, p95 0.90 · H trần 2.8%, lệch 0.25, p95 0.90 · N1 trần 2.3%, lệch 0.23, p95 0.90 · N2 trần 2.5%, lệch 0.25, p95 0.90 ⇒ ĐẠT |
| Master audio | **2042.74 s (~34.05 phút)** · I = **-16.2 LUFS** (chuẩn −16 ± 1) · TP = **-2.3 dBFS** (≤ −1,5) · LRA = 3.4 LU · 46.76 MB |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28/xuat_ban/Tap28_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28/xuat_ban/Tap28.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28/xuat_ban/CanNghe_Tap28_VI_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep28_vi.json` · `.work/g9_f0_t28_vi.json` · `.work/audio_s_higgs_t28/qc_voice_sentence.json`

