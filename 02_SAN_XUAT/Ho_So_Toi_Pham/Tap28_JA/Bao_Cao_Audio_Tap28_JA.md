# Báo cáo sản xuất Audio — Tập 28 · bản JA

## B4. Báo cáo sản xuất Audio — JA (đo thật, 2026-11-25)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac M2, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H_JA.wav` · D `D_JA.wav` · C `C_JA.wav` · N1 `N1_JA.wav` · N2 `N2_JA.wav` |
| Số câu | **240** (parity 1:1 với bản VI) |
| Cổng M3b (từng câu) | **224 OK · 16 NGHE · 0 TRIM · 0 REGEN** ⇒ yêu cầu 0 REGEN / 0 TRIM: ĐẠT |
| Whisper CER (base, CPU) | trung vị **10.53 %** · trung bình **10.85 %** · vượt ngưỡng 15 %: **66/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **2.95**/5,0 · thấp nhất 1.88 · cao nhất 3.88 |
| G9 — F0 trung vị trên bản đã sinh | D 85.4 Hz · H 122.8 Hz · C 226.4 Hz · N1 210.5 Hz · N2 274.3 Hz |
| G9 — cặp vai liền kề | H-N1 9.34 nc · N1-H 9.34 nc · H-D 6.28 nc · D-H 6.28 nc · H-C 10.60 nc · C-H 10.60 nc · H-N2 13.92 nc · N2-D 20.20 nc · D-C 16.88 nc (ngưỡng ≥ 4,0 nc) |
| A13 — nhịp nghỉ sau trộn | trung vị nghỉ **0.85 s** (≥ 0,60 s) · nghỉ < 0,40 s: **0 %** (≤ 25 %) ⇒ ĐẠT |
| A14 — không mất giọng | khoảng mất giọng > 3,5 s: **0** · câm trong câu > 1,0 s: **0** ⇒ ĐẠT |
| H24 — sóng badge (theo vai) | C trần 2.5%, lệch 0.27, p95 0.90 · D trần 2.4%, lệch 0.25, p95 0.90 · H trần 1.4%, lệch 0.27, p95 0.90 · N1 trần 2.5%, lệch 0.26, p95 0.90 · N2 trần 1.8%, lệch 0.25, p95 0.90 ⇒ ĐẠT |
| Master audio | **2341.06 s (~39.02 phút)** · I = **-16.2 LUFS** (chuẩn −16 ± 1) · TP = **-1.9 dBFS** (≤ −1,5) · LRA = 4.2 LU · 53.58 MB |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_JA/xuat_ban/Tap28_JA_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_JA/xuat_ban/Tap28_JA.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap28_JA/xuat_ban/CanNghe_Tap28_JA_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep28_ja.json` · `.work/g9_f0_t28_ja.json` · `.work/audio_s_higgs_JA_t28/qc_voice_sentence.json`

