# BÁO CÁO QC VIDEO TIKTOK TẬP 16 — 2026-12-18

**18 clip** (6 × 3 ngôn ngữ) · **FAIL 0** · 1080×1920 @ 30 fps · H.264 + AAC · nền dọc 9:16 + logo kênh (H29), **không chữ trên hình** (H26).

## 1. Bảng kết quả

| Clip | VI | EN | JA |
|---|---|---|---|
| TK1 | PASS · 66.3s · -16.0 LUFS · TP -2.3 | PASS · 51.8s · -16.0 LUFS · TP -1.9 | PASS · 69.5s · -16.0 LUFS · TP -3.0 |
| TK2 | PASS · 55.6s · -16.1 LUFS · TP -2.3 | PASS · 49.4s · -16.0 LUFS · TP -2.0 | PASS · 62.9s · -16.1 LUFS · TP -2.4 |
| TK3 | PASS · 60.9s · -16.1 LUFS · TP -2.0 | PASS · 51.7s · -16.0 LUFS · TP -1.8 | PASS · 63.6s · -16.1 LUFS · TP -2.3 |
| TK4 | PASS · 58.9s · -16.1 LUFS · TP -2.2 | PASS · 52.0s · -16.0 LUFS · TP -2.0 | PASS · 71.8s · -16.0 LUFS · TP -2.3 |
| TK5 | PASS · 66.3s · -16.0 LUFS · TP -2.0 | PASS · 57.0s · -16.0 LUFS · TP -1.9 | PASS · 80.2s · -16.1 LUFS · TP -2.7 |
| TK6 | PASS · 63.0s · -16.0 LUFS · TP -1.9 | PASS · 51.4s · -16.0 LUFS · TP -2.0 | PASS · 67.3s · -16.1 LUFS · TP -1.9 |

## 2. Cổng đo (số đo trên toàn bộ clip)

| Cổng | Nội dung | Kết quả đo |
|---|---|---|
| T1/T2 | khung 1080×1920, H.264 + AAC, 30 fps | 1080×1920@30.0 — 0 lỗi |
| T4 | thời lượng 30–95 s | 49.4–80.2 s |
| T5 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | I -16.1…-16.0 LUFS · TP -1.8…-3.0 dBFS |
| T6 | 0 khoảng câm > 0,3 s @ −60 dB | 0 khoảng câm |
| T7 | lệch hình–tiếng ≤ 0,05 s + sync mốc cắt | 135 mốc, lệch lớn nhất 0.009 s |
| T8 | giải mã 0 lỗi | 0 lỗi |
| T10/T11/H26 | không chữ AI trên khung | px>40 tối đa 0.005 % (< 0,5 %) |
| H29 | logo kênh 96 px tại (684, 60) | logo khớp ảnh nền ≥ 1,5 điểm, khác ảnh mong đợi ≤ 8 |
| H10 | shot 3–15 s · nền không lặp > 4 shot liền | 4.19–11.60 s · lặp tối đa 1 shot liền |
| MAE | khung hình khớp ảnh nền mong đợi | tối đa 4.35 (nén H.264) |

## 3. Soi mắt ảnh nền (H2/H19/V5)

- **Soi mắt 100 % nền dùng trong video**: 44 nền (`assets/bg/tk16_*.png`) — montage `.work/tk_video/montage_bg_ep16.png` + zoom các vùng nghi ngờ (`zoom_ep16_*.png`).
- Kết quả: **0 chữ AI vẽ** (biển số/nhãn/giấy tờ/màn hình đều sạch), **0 lộ mặt** (người thật chỉ hiện dạng bóng — V5), **0 viền đen/trắng**, **0 watermark**.
- **KHÔNG sinh ảnh mới**: bộ nền sẵn có đã phủ 100 % nền SPEC dùng ⇒ không gọi MiniMax image-gen.

## 4. Việc người dùng phải làm

- Nghe duyệt giọng: `CanNghe_TK13_*.md` (đã có từ lượt audio).
- Duyệt ảnh nền mới nếu có (lượt này **không sinh ảnh mới** — bộ nền đã đủ 100 %).
- Xuất bản: nạp video lên TikTok, kiểm tra caption/hashtag theo `Caption_TK*.txt` + `MoTa_Dai/Ngan_TK*.txt`.
- Bật toggle **"Nội dung do AI tạo"** (AIGC) + dán link YouTube Tập 16 vào bio.

