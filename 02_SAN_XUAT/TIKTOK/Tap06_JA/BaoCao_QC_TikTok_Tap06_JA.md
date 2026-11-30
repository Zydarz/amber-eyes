# Báo cáo QC Audio TikTok — Tập 06 (Tiếng Nhật / 日本語)

> Tạo: 2026-11-27 | Script: `.work/qc_master_audio_tk06.py`  
> Nguồn file: `02_SAN_XUAT/TIKTOK/Tap06_JA/master_audio_TK{1-5}.wav`

## Tiêu chí kiểm định

| Tiêu chí | Ngưỡng |
|---|---|
| LUFS Integrated | −17.0 ≤ I ≤ −15.0 |
| True Peak | TP ≤ −1.5 dBTP |
| Thời lượng | 45–95 s |
| Khoảng câm > 0.3s @ −60dB | = 0 |

## Kết quả đo

| Clip | LUFS (I) | True Peak | Thời lượng | Silence | Kết quả |
|---|---|---|---|---|---|
| TK1 | −16.0 ✅ | −1.6 dBTP ✅ | 83.9 s ✅ | 0 ✅ | **✅ PASS** |
| TK2 | −16.0 ✅ | −1.5 dBTP ✅ | 81.8 s ✅ | 0 ✅ | **✅ PASS** |
| TK3 | −16.0 ✅ | −2.2 dBTP ✅ | 78.9 s ✅ | 0 ✅ | **✅ PASS** |
| TK4 | −16.0 ✅ | −1.5 dBTP ✅ | 78.1 s ✅ | 0 ✅ | **✅ PASS** |
| TK5 | −16.0 ✅ | −3.6 dBTP ✅ | 82.8 s ✅ | 0 ✅ | **✅ PASS** |

**Tổng: 5/5 ĐẠT ✅**

## Thông tin giọng đọc

| Vai | Giọng mẫu | F0 trung vị |
|---|---|---|
| Host (H) | VoxCPM2 bộ JA | ~126.0 Hz |
| Điều tra viên (D) | VoxCPM2 bộ JA | ~86.75 Hz |
| Chuyên gia tâm lý (C) | VoxCPM2 bộ JA | ~218.2 Hz |

- **G9:** ✅ Passed
- **CER trung bình JA:** 20.83% ⚠️ Cao (Max 46.00%)
  - Nguyên nhân: Higgs đọc sai một số kanji phức tạp, hán tự ghép
  - **⚠️ Cần người dùng nghe kỹ trước khi đăng**

## Ghi chú kỹ thuật

- JA dài hơn VI/EN ~6–12 giây vì tiếng Nhật tự nhiên nói chậm hơn
- Clip dài nhất: TK1 = 83.9s — vẫn trong ngưỡng 95s
- CER cao (20.83%) là điểm yếu chính của bộ JA; âm lượng và TP đều đạt

## Việc người dùng cần làm

- [ ] **Nghe kỹ** TK1–TK5 bản JA — CER cao nghĩa là có thể có câu đọc sai kanji
- [ ] Nếu phát hiện câu sai nghĩa → báo để thu lại
- [ ] Bật toggle AIGC khi đăng TikTok
