# Báo cáo QC Audio TikTok — Tập 06 (Tiếng Việt)

> Tạo: 2026-11-27 | Script: `.work/qc_master_audio_tk06.py`  
> Nguồn file: `02_SAN_XUAT/TIKTOK/Tap06/master_audio_TK{1-5}.wav`

## Tiêu chí kiểm định

| Tiêu chí | Ngưỡng | Nguồn |
|---|---|---|
| LUFS Integrated | −17.0 ≤ I ≤ −15.0 | QUY_TAC_HIGGS_MAC.md |
| True Peak | TP ≤ −1.5 dBTP | QUY_TAC_HIGGS_MAC.md |
| Thời lượng | 45–95 s | Tiêu chuẩn TikTok kênh |
| Khoảng câm > 0.3s @ −60dB | = 0 | AGENTS.md §2 Bước 6 |

## Kết quả đo

| Clip | LUFS (I) | True Peak | Thời lượng | Silence | Kết quả |
|---|---|---|---|---|---|
| TK1 | −16.0 ✅ | −2.3 dBTP ✅ | 76.0 s ✅ | 0 ✅ | **✅ PASS** |
| TK2 | −16.0 ✅ | −1.5 dBTP ✅ | 76.1 s ✅ | 0 ✅ | **✅ PASS** |
| TK3 | −16.0 ✅ | −1.5 dBTP ✅ | 72.6 s ✅ | 0 ✅ | **✅ PASS** |
| TK4 | −16.0 ✅ | −2.5 dBTP ✅ | 71.2 s ✅ | 0 ✅ | **✅ PASS** |
| TK5 | −16.0 ✅ | −1.9 dBTP ✅ | 78.1 s ✅ | 0 ✅ | **✅ PASS** |

**Tổng: 5/5 ĐẠT ✅**

## Thông tin giọng đọc

| Vai | Giọng mẫu | F0 trung vị |
|---|---|---|
| Host (H) | VoxCPM2 bộ VI | ~118.5 Hz |
| Điều tra viên (D) | VoxCPM2 bộ VI | ~86.95 Hz |
| Chuyên gia tâm lý (C) | VoxCPM2 bộ VI | ~208.7 Hz |

- **G9:** ✅ Passed (tất cả cặp vai cách nhau ≥ 4 nửa cung)
- **CER trung bình VI:** 14.61% (do giọng ngoại ngữ đọc tiếng Việt — tình trạng đã biết của bộ VI; ngưỡng 2% chỉ áp dụng nghiêm cho EN/JA)

## Việc người dùng cần làm

- [ ] Nghe duyệt lần lượt TK1–TK5 (bước G10)
- [ ] Bật toggle AIGC khi đăng lên TikTok
- [ ] Chọn thumbnail/caption cho từng clip trước khi đăng
