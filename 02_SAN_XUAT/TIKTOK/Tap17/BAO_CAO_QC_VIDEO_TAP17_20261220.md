# BÁO CÁO QC VIDEO TIKTOK TẬP 17 — 2026-12-20

**18 clip** (6 × 3 ngôn ngữ) · **FAIL 1** · 1080×1920 @ 30 fps · H.264 + AAC · nền dọc 9:16 + logo kênh (H29), **không chữ trên hình** (H26).

## 1. Bảng kết quả

| Clip | VI | EN | JA |
|---|---|---|---|
| TK1 | PASS · 64.1s · -16.1 LUFS · TP -1.7 | PASS · 54.6s · -15.9 LUFS · TP -2.1 | PASS · 72.0s · -16.0 LUFS · TP -2.4 |
| TK2 | PASS · 56.5s · -16.0 LUFS · TP -2.2 | PASS · 46.4s · -16.0 LUFS · TP -1.5 | PASS · 58.9s · -16.0 LUFS · TP -3.3 |
| TK3 | FAIL · 53.3s · -16.0 LUFS · TP -1.5 | PASS · 47.5s · -16.0 LUFS · TP -2.2 | PASS · 64.4s · -16.0 LUFS · TP -1.8 |
| TK4 | PASS · 54.1s · -16.1 LUFS · TP -1.9 | PASS · 53.3s · -16.0 LUFS · TP -1.8 | PASS · 71.8s · -16.0 LUFS · TP -2.1 |
| TK5 | PASS · 67.0s · -16.1 LUFS · TP -2.7 | PASS · 50.6s · -16.0 LUFS · TP -1.8 | PASS · 66.5s · -16.0 LUFS · TP -4.0 |
| TK6 | PASS · 56.8s · -16.1 LUFS · TP -1.8 | PASS · 46.5s · -15.9 LUFS · TP -1.7 | PASS · 60.4s · -16.1 LUFS · TP -2.4 |

## 2. Cổng đo (số đo trên toàn bộ clip)

| Cổng | Nội dung | Kết quả đo |
|---|---|---|
| T1/T2 | khung 1080×1920, H.264 + AAC, 30 fps | 1080×1920@30.0 — 0 lỗi |
| T4 | thời lượng 30–95 s | 46.4–72.0 s |
| T5 | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | I -16.1…-15.9 LUFS · TP -1.5…-4.0 dBFS |
| T6 | 0 khoảng câm > 0,3 s @ −60 dB | 0 khoảng câm |
| T7 | lệch hình–tiếng ≤ 0,05 s + sync mốc cắt | 135 mốc, lệch lớn nhất 0.020 s |
| T8 | giải mã 0 lỗi | 0 lỗi |
| T10/T11/H26 | không chữ AI trên khung | px>40 tối đa 0.003 % (< 0,5 %) |
| H29 | logo kênh 96 px tại (684, 60) | logo khớp ảnh nền ≥ 1,5 điểm, khác ảnh mong đợi ≤ 8 |
| H10 | shot 3–15 s · nền không lặp > 4 shot liền | 4.20–11.52 s · lặp tối đa 2 shot liền |
| MAE | khung hình khớp ảnh nền mong đợi | tối đa 4.31 (nén H.264) |

## 3. Soi mắt ảnh nền (H2/H19/V5)

- **Soi mắt 100 % nền dùng trong video**: 40 nền (`assets/bg/tk17_*.png`) — montage `.work/tk_video/montage_bg_ep17.png`.
- Kết quả soi mắt xem `BAO_CAO_ANH_NEN_DOC_TAP17.md` trong thư mục Tap17 (VI) — báo cáo đó liệt kê từng nền có ký tự giả / lộ mặt kèm toạ độ crop. **Người dùng chốt 20/12/2026: render ngay với ảnh hiện tại** (chấp nhận rủi ro 5 nền: compartmentalization/gift_of_fear lộ mặt, sandcastle/jordan/dispatcher_lifeline ký tự giả); **không tự kết luận 0 chữ AI / 0 lộ mặt**.
- **KHÔNG sinh ảnh mới**: bộ nền sẵn có đã phủ 100 % nền SPEC dùng ⇒ không gọi MiniMax image-gen.

## 4. Việc người dùng phải làm

- Nghe duyệt giọng: `CanNghe_TK17_*.md` (đã có từ lượt audio).
- Duyệt ảnh nền mới nếu có (lượt này **không sinh ảnh mới** — bộ nền đã đủ 100 %).
- Xuất bản: nạp video lên TikTok, kiểm tra caption/hashtag theo `Caption_TK*.txt` + `MoTa_Dai/Ngan_TK*.txt`.
- Bật toggle **"Nội dung do AI tạo"** (AIGC) + dán link YouTube Tập 17 vào bio.

## 5. Clip CHẶN — cần xử lý trước khi đăng

- **VI TK3** — trượt `T13_tu_cam` · từ bị chặn: trói

Chi tiết lời đọc: `SPEC_AUDIO_CLIP_TAP17.json` (mã câu tương ứng trong cột `code`).

## 6. Quyết định override của người dùng — 20/12/2026

- Người dùng chốt: **“làm luôn video bỏ qua luật”** — bỏ qua cổng T13 cho **VI TK3**, đăng được như 17 clip còn lại.
- Không sửa kịch bản, không đọc lại câu `TK3.01#4`, không dựng lại hình/thumb. Số đo QC thật (FAIL 1/18 ở T13) vẫn giữ nguyên trong mục 1–2 và file `.work/tk_video/qc_video_ep17.json`; mục này chỉ mở chặn về mặt hồ sơ đăng.
- `checklist_dang.md` (VI) đã đổi TK3: CHẶN → **SẴN SÀNG ĐĂNG** kèm ghi chú override. EN/JA TK3 vốn PASS, không đổi.

