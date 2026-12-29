# BÁO CÁO QC TẬP 52 — RENDER VIDEO 25/12/2026

**File thành phẩm:**
- `Tap52/xuat_ban/Tap52_master.mp4` — 811,4 MB
- `Tap52_EN/xuat_ban/Tap52_EN_master.mp4` — 724,9 MB
- `Tap52_JA/xuat_ban/Tap52_JA_master.mp4` — 859,0 MB

Render bằng `.work/_run_t52_render.sh` (build_video3 --workers 6 → subtitles → mux alimiter latency=1), chạy 10:40–17:41 ngày 25/12/2026. Lượt render 09:01 cùng ngày của phiên trước chết ở frame 600/10730 ("broken pipe") nên đã chạy lại từ đầu.

## Cổng trước render (đo lại 25/12 trước khi bấm render)

| Cổng | Kết quả |
|---|---|
| H28 `map_shot_anh.py --check 52` | ĐẠT — 154 shot, 0 lỗi mapping, đủ file ảnh |
| `qc_script_vs_kichban.py 52` | ĐẠT |
| T20 timeline = mp3 | VI 2145,90s · EN 1918,43s · JA 2270,85s khớp tuyệt đối |
| H24 `qc_wave_gate.py` | ĐẠT 3/3 (chạm trần 1,5–2,9% · p95 0,90 mọi vai) |
| A14 mất giọng | ĐẠT theo **kiểm thay thế** `qc_master_voice_presence.py` trên master (217 câu × 3, 0 câu <40% giọng, 0 lặng >1s). `qc_voice_gap.py` ①② = 0 nhưng ③ trượt hình thức vì stems là pseudo-stems (lệch mtime ~680s) |
| A17 `qc_intro_gate.py` | ĐẠT 3/3 (hệ số music_box 0,81–0,84) |
| A13 nhịp nghỉ / âm thanh (qc_summary cũ) | −16,2 LUFS · TP −1,7 · pause median VI 0,75 / EN 0,75 / JA 0,65 s |
| Thẻ kết ảnh tĩnh (H33 bước 8) | Đã soi: “HỒ SƠ TẬP 52 · ĐÃ ĐÓNG” + AMBER EYES |

## Đo trên mp4 thành phẩm (25/12/2026 17:41–18:00)

| Bản | Thời lượng mp4 | Timeline | Lệch | LUFS | True peak | Giải mã |
|---|---|---|---|---|---|---|
| VI | 2145,90 s | 2145,90 s | 0,00 s | −16,02 | −1,96 dB | 0 lỗi |
| EN | 1918,40 s | 1918,43 s | 0,03 s | −16,18 | −3,69 dB | 0 lỗi |
| JA | 2270,83 s | 2270,85 s | 0,02 s | −16,11 | −3,63 dB | 0 lỗi |

- **H14 ĐẠT** cả 3 bản (±0,05 s).
- **H33 thẻ kết ĐẠT** cả 3 bản — trích khung `total−6s` từ mp4 thật và đọc bằng mắt: VI “HỒ SƠ TẬP 52 · ĐÃ ĐÓNG”, EN “CASE FILE 52 · CONCLUDED”, JA “事件ファイル・終結 / 第52話”. Ảnh lưu ở `qc_20261225/`.
- **H24 trên mp4:** vùng badge đổi hình giữa 2 khung cách 1s (VI MAE 4,99 · EN 12,39 · JA 5,06); khung JA tại 61s thấy sóng lên cao rõ (lưu `qc_20261225/ja_w61.png`).
- **H29 logo:** có mặt ở góc dưới-phải khung nội dung (đã thấy trên khung JA 60s/61s và thẻ kết cả 3 bản).
- **Phụ đề (cảnh báo, không chặn):** VI 538 cue — 4 cue >6s bị cắt bớt thời gian hiển thị; EN 541 cue — 0 cue; JA 464 cue — **56 cue >6s bị cắt** (cần xem lại nếu muốn phụ đề JA đủ thời lượng trên màn hình).

## Ghi chú vận hành

- Lúc 15:14, file EN mới mux được 521MB, ffprobe báo “moov atom not found” — **báo động giả**: file đang ghi dở. 15:15:03 `MUX_OK`, đo lại hoàn chỉnh 724,9MB/1918,40s. Bài học: không kết luận hỏng khi mux chưa có `MUX_OK` trong log và file còn lớn dần.
- RAM máy xuống thấp nhất 0,4GB trống lúc 14:13 (người dùng đã tắt bớt tác vụ; render vẫn tăng đều nên không dừng). Đã kiểm tra 15–30 phút/lần theo L11 trong suốt quá trình.
- Mốc "mux" trong lượt này làm bằng ffmpeg trực tiếp như `package.py --mux` (alimiter giới hạn VI 0,7943 / EN·JA 0,63, `latency=1`); thumbnail + mô tả đã có từ trước trong thư mục tập.

## Việc còn chờ người dùng

1. Nghe duyệt các câu trong `nghe_duyet/DANH_SACH_NGHE.md` (10 câu VI + 6 câu JA còn CER cao; G9 JA trượt như ghi ở KeHoach B3). CER Whisper tiếng Việt là cận trên (A15) — nghe thật trước khi quyết sinh lại.
2. Điền link nguồn thật vào `xuat_ban/nguon_tham_khao*.md` (AI không tự bịa nguồn, L2).
3. Xem lại 56 cue phụ đề JA >6s bị cắt thời gian hiển thị nếu muốn sửa.
