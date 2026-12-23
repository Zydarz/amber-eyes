# BÁO CÁO QC VIDEO TIKTOK TẬP 15 — 2026-12-18

**18 clip** (6 × 3 ngôn ngữ) · **FAIL 0** · 1080×1920 @ 30 fps · H.264 + AAC · nền dọc 9:16 + logo kênh (H29), **không chữ trên hình** (H26).

## 1. Bảng kết quả

| Clip | VI | EN | JA |
|---|---|---|---|
| TK1 | PASS · 73.5s · -16.0 LUFS · TP -2.4 | PASS · 54.7s · -16.0 LUFS · TP -1.5 | PASS · 69.3s · -16.0 LUFS · TP -3.1 |
| TK2 | PASS · 57.0s · -16.0 LUFS · TP -1.6 | PASS · 47.6s · -15.9 LUFS · TP -2.0 | PASS · 60.9s · -16.2 LUFS · TP -1.5 |
| TK3 | PASS · 69.6s · -16.1 LUFS · TP -1.6 | PASS · 54.8s · -16.0 LUFS · TP -1.5 | PASS · 71.4s · -16.0 LUFS · TP -2.7 |
| TK4 | PASS · 55.4s · -16.1 LUFS · TP -2.1 | PASS · 51.1s · -16.0 LUFS · TP -1.9 | PASS · 63.3s · -16.0 LUFS · TP -2.4 |
| TK5 | PASS · 67.9s · -16.1 LUFS · TP -1.5 | PASS · 55.0s · -16.0 LUFS · TP -1.6 | PASS · 67.3s · -16.1 LUFS · TP -1.6 |
| TK6 | PASS · 52.8s · -16.1 LUFS · TP -1.9 | PASS · 47.8s · -16.0 LUFS · TP -1.8 | PASS · 61.6s · -16.0 LUFS · TP -2.8 |

## 2. Cổng đo (số đo trên toàn bộ clip)

| Cổng | Nội dung | Kết quả đo |
|---|---|---|
| T1/T2 | khung 1080×1920, H.264 + AAC, 30 fps | 1080×1920@30.0 — 0 lỗi |
| T4 | thời lượng 30–95 s | 47.6–73.5 s |
| T5 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | I -16.2…-15.9 LUFS · TP -1.5…-3.1 dBFS |
| T6 | 0 khoảng câm > 0,3 s @ −60 dB | 0 khoảng câm |
| T7 | lệch hình–tiếng ≤ 0,05 s + sync mốc cắt | 135 mốc, lệch lớn nhất 0.010 s |
| T8 | giải mã 0 lỗi | 0 lỗi |
| T10/T11/H26 | không chữ AI trên khung | px>40 tối đa 0.005 % (< 0,5 %) |
| H29 | logo kênh 96 px tại (684, 60) | logo khớp ảnh nền ≥ 1,5 điểm, khác ảnh mong đợi ≤ 8 |
| H10 | shot 3–15 s · nền không lặp > 4 shot liền | 4.00–10.12 s · lặp tối đa 2 shot liền |
| MAE | khung hình khớp ảnh nền mong đợi | tối đa 4.38 (nén H.264) |

## 3. Soi mắt ảnh nền (H2/H19/V5)

- **Soi mắt 100 % nền dùng trong video**: 36 nền (`assets/bg/tk15_*.png`) — montage `.work/tk_video/montage_bg_ep15.png` + zoom các vùng nghi ngờ (`zoom_ep15_*.png`).
- Kết quả: **0 chữ AI vẽ** (biển số/nhãn/giấy tờ/màn hình đều sạch), **0 lộ mặt** (người thật chỉ hiện dạng bóng — V5), **0 viền đen/trắng**, **0 watermark**.
- **KHÔNG sinh ảnh mới**: bộ nền sẵn có đã phủ 100 % nền SPEC dùng ⇒ không gọi MiniMax image-gen.

## 4. Việc người dùng phải làm

- Nghe duyệt giọng: `CanNghe_TK13_*.md` (đã có từ lượt audio).
- Duyệt ảnh nền mới nếu có (lượt này **không sinh ảnh mới** — bộ nền đã đủ 100 %).
- Xuất bản: nạp video lên TikTok, kiểm tra caption/hashtag theo `Caption_TK*.txt` + `MoTa_Dai/Ngan_TK*.txt`.
- Bật toggle **"Nội dung do AI tạo"** (AIGC) + dán link YouTube Tập 15 vào bio.

