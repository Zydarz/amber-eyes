# BÁO CÁO QC VIDEO TIKTOK TẬP 18 — 2026-12-20

**18 clip** (6 × 3 ngôn ngữ) · **FAIL 0** · 1080×1920 @ 30 fps · H.264 + AAC · nền dọc 9:16 + logo kênh (H29), **không chữ trên hình** (H26).

## 1. Bảng kết quả

| Clip | VI | EN | JA |
|---|---|---|---|
| TK1 | PASS · 68.0s · -16.0 LUFS · TP -2.3 | PASS · 52.0s · -15.9 LUFS · TP -1.8 | PASS · 61.9s · -16.0 LUFS · TP -2.4 |
| TK2 | PASS · 58.4s · -16.1 LUFS · TP -2.4 | PASS · 47.1s · -16.0 LUFS · TP -1.7 | PASS · 55.0s · -16.0 LUFS · TP -2.4 |
| TK3 | PASS · 57.4s · -16.0 LUFS · TP -2.6 | PASS · 46.7s · -16.0 LUFS · TP -1.9 | PASS · 57.5s · -16.0 LUFS · TP -2.9 |
| TK4 | PASS · 59.9s · -16.1 LUFS · TP -1.7 | PASS · 52.2s · -16.0 LUFS · TP -1.7 | PASS · 64.3s · -16.0 LUFS · TP -2.3 |
| TK5 | PASS · 64.1s · -16.1 LUFS · TP -1.9 | PASS · 48.9s · -16.0 LUFS · TP -2.0 | PASS · 65.0s · -16.0 LUFS · TP -2.4 |
| TK6 | PASS · 57.8s · -16.1 LUFS · TP -2.1 | PASS · 46.7s · -15.9 LUFS · TP -1.6 | PASS · 57.6s · -16.0 LUFS · TP -2.7 |

## 2. Cổng đo (số đo trên toàn bộ clip)

| Cổng | Nội dung | Kết quả đo |
|---|---|---|
| T1/T2 | khung 1080×1920, H.264 + AAC, 30 fps | 1080×1920@30.0 — 0 lỗi |
| T4 | thời lượng 30–95 s | 46.7–68.0 s |
| T5 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | I -16.1…-15.9 LUFS · TP -1.6…-2.9 dBFS |
| T6 | 0 khoảng câm > 0,3 s @ −60 dB | 0 khoảng câm |
| T7 | lệch hình–tiếng ≤ 0,05 s + sync mốc cắt | 135 mốc, lệch lớn nhất 0.013 s |
| T8 | giải mã 0 lỗi | 0 lỗi |
| T10/T11/H26 | không chữ AI trên khung | px>40 tối đa 0.004 % (< 0,5 %) |
| H29 | logo kênh 96 px tại (684, 60) | logo khớp ảnh nền ≥ 1,5 điểm, khác ảnh mong đợi ≤ 8 |
| H10 | shot 3–15 s · nền không lặp > 4 shot liền | 3.90–9.60 s · lặp tối đa 2 shot liền |
| MAE | khung hình khớp ảnh nền mong đợi | tối đa 4.23 (nén H.264) |

## 3. Soi mắt ảnh nền (H2/H19/V5)

- **Soi mắt 100 % nền dùng trong video**: 44 nền (`assets/bg/tk18_*.png`) — montage `.work/tk_video/montage_bg_ep18.png`.
- Soi montage 44 nền ngày 20/12/2026: không thấy chữ đọc được/watermark ở cỡ montage; người đều là bóng lưng; mặt tượng bán thân (`narcissistic_collapse`) và mặt nạ (`zombie_doctrine`, `broken_clay_mask`) là vật thể đúng prompt, không phải người thật. Báo cáo nền cũ `BAO_CAO_ANH_NEN_DOC_TAP18.md` chỉ phủ 8 nền MiniMax đầu tiên.
- **Ảnh mới lượt này**: 36 nền (34 sinh bằng Cloudflare Workers AI FLUX.2 Klein 4b qua `.work/_tk_gen_bg_t18_cf2.py` + 2 JPG MiniMax thô hậu kỳ) — nguồn từng file ghi trong `provenance.json`; 8 nền MiniMax cũ giữ nguyên không ghi đè.

## 4. Việc người dùng phải làm

- Nghe duyệt giọng: `CanNghe_TK18_*.md` (đã có từ lượt audio).
- Duyệt 36 nền mới (FLUX.2) trong `QC_NEN_9x16/` + montage `.work/tk_video/montage_bg_ep18.png`.
- Xuất bản: nạp video lên TikTok, kiểm tra caption/hashtag theo `Caption_TK*.txt` + `MoTa_Dai/Ngan_TK*.txt`.
- Bật toggle **"Nội dung do AI tạo"** (AIGC) + dán link YouTube Tập 18 vào bio.

