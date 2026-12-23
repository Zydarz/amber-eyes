# BÁO CÁO QC VIDEO TIKTOK TẬP 19 — 2026-12-20

**18 clip** (6 × 3 ngôn ngữ) · **FAIL 0** · 1080×1920 @ 30 fps · H.264 + AAC · nền dọc 9:16 + logo kênh (H29), **không chữ trên hình** (H26).

## 1. Bảng kết quả

| Clip | VI | EN | JA |
|---|---|---|---|
| TK1 | PASS · 67.8s · -16.1 LUFS · TP -2.2 | PASS · 50.3s · -16.0 LUFS · TP -1.7 | PASS · 60.0s · -16.0 LUFS · TP -2.8 |
| TK2 | PASS · 57.0s · -16.1 LUFS · TP -2.0 | PASS · 45.8s · -16.0 LUFS · TP -2.2 | PASS · 58.5s · -16.0 LUFS · TP -2.3 |
| TK3 | PASS · 56.7s · -16.1 LUFS · TP -2.2 | PASS · 45.7s · -15.9 LUFS · TP -1.6 | PASS · 57.0s · -16.0 LUFS · TP -3.2 |
| TK4 | PASS · 60.9s · -16.1 LUFS · TP -1.8 | PASS · 53.1s · -16.0 LUFS · TP -1.5 | PASS · 69.8s · -16.0 LUFS · TP -3.2 |
| TK5 | PASS · 64.6s · -16.0 LUFS · TP -2.7 | PASS · 52.6s · -15.9 LUFS · TP -1.5 | PASS · 62.0s · -16.0 LUFS · TP -3.1 |
| TK6 | PASS · 55.8s · -16.1 LUFS · TP -2.2 | PASS · 45.4s · -16.0 LUFS · TP -1.6 | PASS · 53.5s · -16.0 LUFS · TP -3.8 |

## 2. Cổng đo (số đo trên toàn bộ clip)

| Cổng | Nội dung | Kết quả đo |
|---|---|---|
| T1/T2 | khung 1080×1920, H.264 + AAC, 30 fps | 1080×1920@30.0 — 0 lỗi |
| T4 | thời lượng 30–95 s | 45.4–69.8 s |
| T5 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | I -16.1…-15.9 LUFS · TP -1.5…-3.8 dBFS |
| T6 | 0 khoảng câm > 0,3 s @ −60 dB | 0 khoảng câm |
| T7 | lệch hình–tiếng ≤ 0,05 s + sync mốc cắt | 135 mốc, lệch lớn nhất 0.020 s |
| T8 | giải mã 0 lỗi | 0 lỗi |
| T10/T11/H26 | không chữ AI trên khung | px>40 tối đa 0.001 % (< 0,5 %) |
| H29 | logo kênh 96 px tại (684, 60) | logo khớp ảnh nền ≥ 1,5 điểm, khác ảnh mong đợi ≤ 8 |
| H10 | shot 3–15 s · nền không lặp > 4 shot liền | 3.92–10.56 s · lặp tối đa 1 shot liền |
| MAE | khung hình khớp ảnh nền mong đợi | tối đa 4.31 (nén H.264) |

## 3. Soi mắt ảnh nền (H2/H19/V5)

- **Soi mắt 100 % nền dùng trong video**: 46 nền (`assets/bg/tk19_*.png`) — montage `.work/tk_video/montage_bg_ep19.png`.
- Soi montage 46 nền ngày 20/12/2026: không thấy chữ đọc được/watermark ở cỡ montage; người đều là bóng lưng/bóng tối giấu mặt; tượng bán thân và phù điêu tưởng niệm là vật thể đúng prompt, không phải người thật. (Tập 19 chưa từng có báo cáo nền MiniMax — toàn bộ 46 nền sinh mới bằng FLUX.2, prompt đã làm sạch H26 trước khi gửi.)
- Nguồn ảnh từng nền: xem `provenance.json` (công cụ ghi theo từng file; lượt này sinh mới hay dùng sẵn ghi rõ ở đó).

## 4. Việc người dùng phải làm

- Nghe duyệt giọng: `CanNghe_TK19_*.md` (đã có từ lượt audio).
- Duyệt ảnh nền mới ghi trong `provenance.json` (nếu lượt này có sinh mới).
- Xuất bản: nạp video lên TikTok, kiểm tra caption/hashtag theo `Caption_TK*.txt` + `MoTa_Dai/Ngan_TK*.txt`.
- Bật toggle **"Nội dung do AI tạo"** (AIGC) + dán link YouTube Tập 19 vào bio.

