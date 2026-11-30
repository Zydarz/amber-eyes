# Báo cáo QC Audio TikTok — Tập 06 (Tiếng Anh / English)

> Tạo: 2026-11-27 | Script: `.work/qc_master_audio_tk06.py`  
> Nguồn file: `02_SAN_XUAT/TIKTOK/Tap06_EN/master_audio_TK{1-5}.wav`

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
| TK1 | −16.0 ✅ | −1.5 dBTP ✅ | 71.5 s ✅ | 0 ✅ | **✅ PASS** |
| TK2 | −16.0 ✅ | −1.5 dBTP ✅ | 77.1 s ✅ | 0 ✅ | **✅ PASS** |
| TK3 | −16.0 ✅ | −1.5 dBTP ✅ | 68.1 s ✅ | 0 ✅ | **✅ PASS** |
| TK4 | −16.0 ✅ | −1.5 dBTP ✅ | 67.9 s ✅ | 0 ✅ | **✅ PASS** |
| TK5 | −16.0 ✅ | −1.5 dBTP ✅ | 64.5 s ✅ | 0 ✅ | **✅ PASS** |

**Tổng: 5/5 ĐẠT ✅**

## Thông tin giọng đọc

| Vai | Giọng mẫu | F0 trung vị |
|---|---|---|
| Host (H) | VoxCPM2 bộ EN | ~114.25 Hz |
| Điều tra viên (D) | VoxCPM2 bộ EN | ~82.35 Hz |
| Chuyên gia tâm lý (C) | VoxCPM2 bộ EN | ~184.6 Hz |

- **G9:** ✅ Passed
- **CER trung bình EN:** 1.42% ✅ Xuất sắc (Max 11.90% — trong ngưỡng cho phép)

## Ghi chú

- EN là bộ giọng tốt nhất trong 3 ngôn ngữ: CER 1.42%, True Peak sát đúng ceiling −1.5 dBTP

## Việc người dùng cần làm

- [ ] Nghe duyệt TK1–TK5
- [ ] Bật toggle AIGC khi đăng TikTok
