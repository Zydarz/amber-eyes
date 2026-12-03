# BÁO CÁO DỰNG VIDEO · TẬP 32 (VI / EN / JA) · 03/12/2026

## Quyết định của người dùng
- Dựng video với audio master hiện có, **dù cổng A13 (nhịp nghỉ) TRƯỢT**: trung vị nghỉ 0,35 s (cần ≥ 0,6 s), 87 % chỗ nghỉ < 0,4 s (cần ≤ 25 %), cả 3 ngôn ngữ. Đã tạo `.work/acting_tap32{,_EN,_JA}.json` (200/240 mục `_pause_after`, dự đoán trung vị 0,75/0,75/0,65 s) nhưng **CHƯA trộn lại audio**. Nếu sau này trộn lại thì thời lượng đổi (+74…82 s) ⇒ phải chạy lại `map_shot_anh.py --shots 32` và dựng lại hình (H14).

## Thành phẩm (đã ghép từ master mp3 hiện có, KHÔNG qua `package.py --mux` vì không còn `audio_master_t32.wav`)
| | VI | EN | JA |
|---|---|---|---|
| File | `Tap32/xuat_ban/Tap32_master.mp4` | `Tap32_EN/xuat_ban/Tap32_EN_master.mp4` | `Tap32_JA/xuat_ban/Tap32_JA_master.mp4` |
| Hình / tiếng / timeline (s) | 2093,133 / 2093,120 / 2093,14 | 1953,033 / 1953,024 / 1953,04 | 2424,567 / 2424,555 / 2424,57 |
| Số khung | 62 794 | 58 591 | 72 737 |
| Giải mã | 0 lỗi | 0 lỗi | 0 lỗi |
| LUFS / đỉnh (dBFS) | −16,3 / −4,5 | −16,4 / −3,6 | −16,3 / −4,5 |
| Dung lượng | 790 MB | 737 MB | 914 MB |

- Khoảng câm > 0,3 s @ −60 dB: VI 2, EN 2 (đều ở 6,4–6,9 s và 18,3–18,8 s = hai thẻ miễn trừ trong intro, cố định mọi tập); **JA có thêm 1 chỗ 0,34 s ở 815,8 s** (nội dung, vượt ngưỡng V4 một chút).
- Cổng đã chạy: H24 (stems giả lập) ĐẠT 3 ngôn ngữ · `qc_bg_usage.py` ĐẠT · `map_shot_anh.py --check 32` ĐẠT · `qc_bg_mapping.py 32` ĐẠT · `qc_master_voice_presence.py` ĐẠT (kiểm thay thế A14, không phải A14 thật).
- Logo kênh (H29): hiện ở góc dưới-phải (khung mẫu shot đầu, hồi 2, hồi 4, thẻ kết); sóng badge đổi hình giữa 3 khung liên tiếp.
- Thẻ kết (H12): có chữ đủ 3 ngôn ngữ (khung total−8 s và total−5 s). Khung total−2 s **đen** do hiệu ứng mờ ra đen của shot cuối (bình thường).

## Sự cố đã xử lý (bài học, cần ghi A11)
1. **`map_shot_anh.py --shots` tạo thẻ kết KHÔNG có chữ** (`template: null`, `segments: []`) ⇒ vi phạm H12. Đã vá riêng 3 file `shots_*_t32.json` (template T2, mẫu T25). Bản gốc: `.work/_cu/t32_endcard_20261203/shots*_t32.json`. **Script dùng chung chưa sửa** — mọi tập 26+ dựng bằng đường này đều dính.
2. `build_video3.py --from/--to --out X` **ghi đè `part_00..05.mp4` của thư mục video3** (không ghi vào thư mục của `--out`). Lượt dựng đuôi đầu tiên đã làm hỏng các part VI; `picture.mp4` còn nguyên nhờ bản sao. Cách làm đúng: sao lưu `picture.mp4` → cắt đầu bằng `-c copy` tại keyframe → dựng đuôi → nối. Script: `.work/_retail2_t32.sh`.
3. Đã dừng nhầm không hết tiến trình con khi `TaskStop`; xác định bằng CommandLine rồi dừng (T16).

## Sao lưu (`.work/_cu/t32_endcard_20261203/`)
`picture_vi|en|ja.mp4` (hình trước khi sửa thẻ kết) · `Tap32*_master_truocthekt.mp4` (3 mp4 bản đầu) · `shots*_t32.json` (trước khi vá).

## T17 — hash đầu vào (SHA-256 12 ký tự)
`timeline_s_t32` 4C4287015B17 · `timeline_s_EN_t32` F201D175679A · `timeline_s_JA_t32` 1B831D41762D · `shots_t32`/`EN`/`JA` (trước vá) 821D48EA944A / A771F6842AC0 / EDDA43E8AA30 · `build_video3.py` 83DBE24BF9B3 · `edition.py` 0533D47D1D2B.

## CHƯA làm / chưa đạt
- Phụ đề `.srt`, thumbnail, `mo_ta.txt`, nguồn tham khảo (bước 10) · KO.
- A13 TRƯỢT (xem trên) · CER Whisper cao (VI 14,7 %, JA 26,3 %, EN 2,9 %), chưa có lượt ASR thứ hai (Q6) · chưa nghe duyệt giọng (G10) · A14 tầng 2 và `qc_voice_gap.py` chưa chạy được (không có stems/TTS từng câu thật).
- Chưa soi mắt 143 ảnh nền (H2/H20); đã thấy ở shot 1-003 có biển hiệu chữ Hán do AI vẽ (H26).
- `KeHoach_Video_Tap32.md` mục B3 và `REVIEW_kichban_tap32.md` (ghi 200 câu) đã cũ.

## Phụ lục — Phụ đề · thumbnail · mô tả (03/12/2026)
- **Phụ đề** `subtitles.py` ⇒ `xuat_ban/Tap32.srt` (617 cue) · `Tap32_EN/xuat_ban/Tap32_EN.srt` (577) · `Tap32_JA/xuat_ban/Tap32_JA.srt` (518). Cue cuối ≤ độ dài video, 0 cue chồng lấn. **JA: 76 cue > 6 s bị cắt bớt thời gian hiển thị** (câu tiếng Nhật dài); EN: 1.
- **Thumbnail** `package.thumbnail()` ⇒ `xuat_ban/thumbnail.png` (1280×720) cả 3 ngôn ngữ. Nền `t32_a1_02_shadow_man_over_neon_city` (khoá `thumb_bg`, trước đó thiếu ⇒ sẽ lấy nền Tập 01 — H11). Chữ: VI "TẬP 32 / TRƯƠNG TỬ CƯỜNG", EN "EP 32 / CHEUNG TZE-KEUNG", JA "第32話 / 張子強". Dòng VI hơi chạm hình sói/cáo hai bên. Sửa `edition.py` EPISODES["32"] (`thumb` theo ngôn ngữ + `thumb_bg`); bản trước: `.work/_cu/t32_endcard_20261203/edition_truoc_thumb.py`.
- **Mô tả** `.work/_make_desc_t32.py` (không dùng `package.py`: `description_en` cần `CHU_CO_DINH_EN.md` không có ở Tập 32; `description_ja` lấy tiêu đề VN) ⇒ `Tap32/mo_ta.txt` · `Tap32_EN/{description,mo_ta}.txt` · `Tap32_JA/{description,mo_ta}.txt` (2006 / 2037 / 1083 ký tự ≤ 5000). Mốc chương lấy từ timeline đo thật, lệch ≤ 0,5 s so với shot đầu mỗi hồi. Tóm tắt = nguyên văn mục Đề tài/Chủ đề của kịch bản.
- **NGUỒN: ô giữ chỗ** (`[CHƯA CÓ…]` / `[PENDING…]` / `[未確認…]`) ở cả 3 bản — K1 chưa đối chiếu cho bản 240 câu, L2 cấm bịa nguồn. **CHẶN đăng cho tới khi điền nguồn đã kiểm chứng.** Cũng chưa có `nguon_tham_khao.md`.
- Chưa có: `checklist_dang.md`, nhãn AIGC kiểu TikTok (không áp dụng YouTube), link bài đăng.
