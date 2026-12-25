# Báo cáo QC audio Tập 52 (Gia đình Setagaya) — 25/12/2026

**Kết luận:** quy trình QC bắt tốt lỗi kỹ thuật (câm, mất giọng, độ to), nhưng chưa đáng tin ở hai điểm: phân biệt "mất chữ đầu" với "máy nghe sai từ", và kiểm soát độ tự nhiên. Bản Anh đạt. Bản Việt và Nhật chưa chốt.

## 1. Kết quả cuối

| | Việt | Anh | Nhật |
|---|---|---|---|
| Số câu | 217 | 217 | 217 |
| Thời lượng master | 35:46 | 31:58 | 37:51 |
| Lỗi cứng còn lại | **10** | 0 | **6** |
| Câu sai chữ vượt ngưỡng (VI/JA 15%, EN 2%) | 14 | 17 | 7 |
| Sai chữ trung bình / cao nhất | 10,3% / 25,4% | 0,57% / 18,1% | 7,5% / 23,6% |
| Độ tự nhiên UTMOS (chuẩn 3,0) | **2,63** | 3,40 | 3,22 |
| Câu có UTMOS dưới 3,0 | 185 | 20 | 35 |
| Độ to / đỉnh | −16,2 LUFS / −1,7 dBFS | như VI | như VI |
| Khoảng câm > 0,3 s | 0 | 0 | 0 |
| Nhịp nghỉ, mất giọng, sóng giọng, intro | ĐẠT | ĐẠT | ĐẠT |
| Khoảng cách giọng (G9) | ĐẠT | ĐẠT | ĐẠT theo tai người dùng |

Cả 16 lỗi cứng là câu bị báo mất chữ đầu; riêng VI `3.03#1` còn trượt cổng khoảng lặng (có lời 67%, cần 70%). Tỉ lệ sai chữ VI/JA là cận trên, vì Whisper hay nghe sai dấu và chữ Hán.

## 2. Diễn biến sinh lại

Mỗi ô: số câu sinh lại → số bản mới được nhận.

| | Vòng 1 | Vòng 2 | Vòng 3 | Tổng |
|---|---|---|---|---|
| Việt | 82 → 58 | 33 → 13 | 23 → 6 | 138 → 77 |
| Anh | 34 → 15 | 23 → 6 | 19 → 2 | 76 → 23 |
| Nhật | 29 → 12 | 19 → 5 | 14 → 5 | 62 → 22 |

| Cả 3 bản | Tập 51 | Tập 52 |
|---|---|---|
| Lượt sinh lại | 403 | 276 |
| Bản mới được nhận | 134 (33%) | 122 (44%) |

Tập 51 có 240 câu mỗi bản, kịch bản khác và cổng đầu câu cũ, nên đây chỉ là so sánh tham khảo.

**Thời gian sinh giọng:** lượt đầu 259 phút, ba vòng sinh lại 115 phút. Vòng 2 và 3 của bản Anh không còn lỗi cứng nào, sinh 42 câu chỉ để giảm sai chữ, nhận 8.

## 3. Đã thay đổi trong đợt này

| Thay đổi | Kết quả |
|---|---|
| Thêm 150 ms lặng đầu clip mẫu ở các giọng hay lỗi | Thử 40 câu: nghi mất chữ đầu 10 → 3 (5 câu Host VI trong mẫu dùng nhầm giọng, không hợp lệ) |
| Thẻ ngắt nhịp ở đầu câu (EN/JA từ lượt đầu; VI chỉ ở vòng sinh lại) | EN: 0/217 câu bị báo ở lượt đầu. JA: 12/217. Tập 51 EN chấm theo cổng mới: 11/240 |
| Cổng đầu câu cần 2 mô hình Whisper cùng báo | Báo mất đầu ở Tập 51: EN 25 → 11, JA 37 → 16. Cắt giả 350 ms: bắt được 34/36 |
| Cổng khoảng lặng không tính lặng hai đầu câu | Báo ở Tập 52 VI: 17 → 3; lỗi giả vẫn bắt 12/12 |
| Bản Việt: mất chữ đầu thành lỗi cứng | Trước đây được bỏ qua, nên "0 lỗi" của các tập VI cũ không chứng minh là sạch |

## 4. Điểm yếu còn lại

1. **Cổng đầu câu có thể báo oan.** 4/6 câu JA mở đầu bằng 「加害者」, Whisper vẫn nghe ra một từ ở đúng chỗ đó. Nhiều câu VI cũng chỉ lệch dấu. Chưa có tai người xác nhận.
2. **UTMOS chỉ để báo cáo.** Nó không chặn câu nào, không tham gia chọn bản đọc, và không phát hiện mất chữ (Tập 51 EN: câu bị cắt đầu 3,62, câu thường 3,42).
3. **Bản Việt chưa bao giờ đạt 3,0:** 0/21 tập đã đo. Giọng Chuyên gia (2,29) và Host (2,52) thấp nhất. Chưa rõ do giọng kém hay do mô hình chấm thấp tiếng Việt.
4. **G9 không nằm trong luồng tự động** (đã thêm 25/12/2026, luật G16)**.** Bản JA: Host–Điều tra viên cách 1,6 nửa cung (6 chỗ nối), Chuyên gia–N2 cách 3,5 (1 chỗ). Chỉ lộ ra khi đo riêng sau khi trộn.
5. **Nội dung không được kiểm trước khi sinh giọng.** Kịch bản có "bốn thi thể lạnh lẽo", "đẫm máu", câu tả thi thể anh Mikio (trái K4/V9), và lời kể không nguồn gán cho bà Haruko ở 4.03, 5.03 (trái K3).

## 5. Lỗi vận hành trong đợt này

- Tìm clip mẫu bằng glob lấy nhầm giọng Host của bộ tiếng Hàn cho bản Việt. Một lượt chạy phải bỏ. Đã sửa và đối chiếu 15 giọng.
- Giả thuyết ban đầu "fade 30 ms là nguyên nhân chính" sai; nguyên nhân chính là clip mẫu vào tiếng ngay từ 0 ms.

## 6. Đề xuất cải tiến (chưa áp dụng)

1. Nghe 16 câu lỗi cứng rồi chỉnh cổng đầu câu theo kết quả nghe.
2. Dùng thẻ ngắt nhịp từ lượt đầu cho cả bản Việt.
3. Dừng sinh lại khi không còn lỗi cứng, nhất là bản Anh.
4. ~~Đưa G9 lên trước bước sinh giọng~~: đã làm 25/12/2026. Bộ quét từ cấm V9: người dùng chọn không thêm.
5. Bạn chấm mù 20 câu Việt để biết ngưỡng UTMOS 3,0 có dùng được không.

## 7. Đang chờ quyết

- Các câu trong `02_SAN_XUAT/Ho_So_Toi_Pham/Tap52/nghe_duyet/DANH_SACH_NGHE.md`.
- ~~Đổi giọng Host/Điều tra viên bản Nhật~~: người dùng nghe thấy khác hẳn, giữ nguyên (25/12/2026). Cặp Chuyên gia–N2 (3,5 nửa cung) cũng đã duyệt bằng tai.
- Có sửa kịch bản (mục 4.5) trước khi dựng hình không.

Nguồn số liệu: `.work/run_audio_qc*_t51|t52.state.json`, `.work/_qc_summary_t51|t52_*.json`, `.work/quality_qc_utmos_ep*.json`, log `.work/logs/run_audio_qc*_t52_*.log`, `.work/_t52_g9_nghe.py`.
