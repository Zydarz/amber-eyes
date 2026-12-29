# Báo cáo QC audio Tập 53 (Rosemary Ndlovu) — 25/12/2026

**Kết luận:** đã có master 3 ngôn ngữ, cổng master ĐẠT cả 3. Chưa chốt: còn 16 câu nghi mất chữ đầu chờ người nghe, và kịch bản còn câu trái luật chờ người dùng quyết.

| | Việt | Anh | Nhật |
|---|---|---|---|
| Số câu | 242 | 242 | 242 |
| Thời lượng master | 37:42 | 33:50 | 42:31 |
| Lỗi cứng còn lại | 13 | 2 | 1 |
| Sai chữ vượt ngưỡng (ngoài lỗi cứng) | 13 | 26 | 19 |
| Sai chữ trung vị / cao nhất | 9,1% / 41,9% | 0% / 7,3% | 9,2% / 25,9% |
| UTMOS trung bình (chuẩn 3,0) | 2,60 | 3,42 | 3,18 |
| Độ to / đỉnh (đo trên mp3) | −16,2 LUFS / −1,7 dBFS | như VI | như VI |
| Khoảng câm > 0,3 s ở −60 dB | 0 | 0 | 0 |
| Nhịp nghỉ, mất giọng, sóng giọng, intro | ĐẠT | ĐẠT | ĐẠT |
| Khoảng cách giọng (G9) | ĐẠT | ĐẠT | ĐẠT (Host–Điều tra viên 1,95 nửa cung, theo tai người dùng) |
| Sinh lại → nhận, vòng 1 / 2 / 3 | 86→63 / 36→11 / 31→5 | 51→22 / 38→15 / 28→5 | 49→31 / 32→8 / 29→10 |

Sai chữ VI/JA là cận trên (A15). Câu cần nghe: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap53/nghe_duyet/DANH_SACH_NGHE.md`.

## Kịch bản trái luật, chờ người dùng quyết (chưa sửa)

- **K3:** 4.05 (8 câu) là lời "tôi" không nguồn gán cho Njabulo Kunene, người có thật. 1.07 (5 câu) là lời đồng nghiệp không tên, nhẹ hơn.
- **K4/V9:** 2.04#8 (số vết thương), 2.08#4, 2.08#7 (cách sát hại), 4.02#4 (cách phóng hỏa), 4.03#3.
- **K5:** 2.06#1 khẳng định "trường hợp điển hình" của ái kỷ ác tính và thái nhân cách.
- Hồ sơ chưa ghi người dùng đã duyệt kịch bản. Dữ kiện chưa được đối chiếu nguồn trong lượt này.

## Lỗi vận hành

- Lượt đầu dừng ngay vì dùng `python3` của Xcode (3.9). Phải kích hoạt `/Users/duonganhhai/ai/.venv` trước khi chạy `run_audio_all.py`.
- Máy khởi động lại lúc 13:42 khi bản Anh ở vòng 3 (chưa rõ nguyên nhân). Chạy lại đúng lệnh thì máy làm tiếp, không file nào hỏng.
- Thêm clip mẫu `W_MALE_YOUNG_PAD150.wav` (bản Việt, G15/M8).
