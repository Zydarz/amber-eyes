# Báo cáo: Xoá toàn bộ file `.zip` trong dự án — 25/11/2026

## 1. Yêu cầu

Người dùng yêu cầu: **"Xoá tất cả các file zip trong dự án"**.

## 2. Quyết định (có xin ý kiến trước)

Trước khi xoá, đã kiểm tra hash từng entry trong zip so với file trên đĩa. Kết quả cho thấy **9 file `.zip` xuất bản Tập 25/26/27 (× VI/EN/JA) chứa 18 file chỉ tồn tại duy nhất trong zip**:

| Nhóm | Số lượng | Ghi chú |
|---|---|---|
| `.srt` — Tap25/26/27 × VI/EN/JA | 9 | Dự án chỉ có `.srt` tới Tập 23; Tập 24 trở đi nằm trong zip |
| `CanNghe_TapXX[_EN|_JA]_higgs.md` | 9 | Báo cáo nghe thử Higgs, ~94 KB/tập, không có bản khác |

Đã hỏi người dùng: giải nén giữ lại hay xoá luôn. **Người dùng chọn: xoá hết zip, không giữ 18 file này.**
→ 18 file đã mất vĩnh viễn theo quyết định rõ ràng của người dùng.

## 3. Cổng kiểm trước khi xoá (đo thật)

| File zip | Kích thước | Kết quả đối chiếu |
|---|---|---|
| `02_SAN_XUAT/TIKTOK/Audio_Master_TikTok_Tap03_Multilingual.zip` | 164 MB | 30/30 file trùng byte (SHA-256) |
| `02_SAN_XUAT/TIKTOK/Audio_TikTok_Tap04_Multilingual.zip` | 163 MB | 30/30 file trùng byte (SHA-256) |
| `assets/assets.zip` | 713 MB | 280/290 file trùng byte; 10 file `sfx/` khác (bản trên đĩa mới hơn: 18/11 so với bản trong zip 22/10) |
| `02_SAN_XUAT/Tap25{,_EN,_JA}/xuat_ban_*.zip` | 264–308 MB | Chỉ thiếu `.srt` + `CanNghe_*` |
| `02_SAN_XUAT/Tap26{,_EN,_JA}/xuat_ban_*.zip` | 46–55 MB | Chỉ thiếu `.srt` + `CanNghe_*` |
| `02_SAN_XUAT/Tap27{,_EN,_JA}/xuat_ban_*.zip` | 387–427 MB | Chỉ thiếu `.srt` + `CanNghe_*` |

Tổng: **12 file zip, ~3,2 GB**.

## 4. Cách xoá

Dùng `mavis-trash` (chuyển vào thùng rác, **khôi phục được**) thay vì `rm` vĩnh viễn — tuân thủ L5 (sao lưu trước khi ghi đè/xoá).

Lệnh: `find . -type f -iname '*.zip' -not -path './.git/*' -print0 | xargs -0 ~/.minimax/bin/mavis-trash --`

## 5. Kiểm chứng sau khi xoá

- `find . -type f -iname '*.zip'` → **0 file** (không sót thư mục `.zip`).
- `assets/`: còn nguyên 1.058 file (279 `sfx/` + 11 `bgm/` + các `voice_ref_*`), khớp đúng 290 entry của zip đã xoá.
- TIKTOK: `Tap03/Tap03_EN/Tap03_JA/Tap04/Tap04_EN/Tap04_JA` — mỗi thư mục còn đủ 10 file `TK*_master_audio.{mp3,wav}`.
- Tập 25/26/27: `xuat_ban/` còn nguyên `*_master.mp3` / `*_master.wav`; `mo_ta.txt`, `nguon_tham_khao*.md`, `description.txt` vẫn còn trong `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX/`.
- `git status`: không phát sinh thay đổi nào từ thao tác xoá (zip vốn chưa được git track).

## 6. Bài học

- Lệnh `unzip -Z1` + đối chiếu theo **đường dẫn đầy đủ** cho kết quả sai; phải đối chiếu theo **tên file + kích thước + SHA-256** trên toàn dự án mới kết luận chắc chắn "xoá không mất gì".
- Ở dự án này **file trùng tên giữa các tập rất phổ biến** (`TK1_master_audio.wav` tồn tại ở Tap01→Tap15). Đối chiếu bằng "tên đầu tiên tìm thấy" sẽ cho kết luận sai.
- Zip **không được git track** → xoá zip đồng nghĩa mất luôn khỏi repo, không có undo bằng git. Với file chỉ tồn tại trong zip thì phải hỏi trước khi xoá.
