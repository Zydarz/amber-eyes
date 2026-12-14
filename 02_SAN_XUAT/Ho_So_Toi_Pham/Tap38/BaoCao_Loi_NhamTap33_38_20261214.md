# BÁO CÁO LỖI NHẦM TẬP 33 ↔ 38 — TẬP 38 ĐANG MANG AUDIO KAMPUSCH (TẬP 33)

**Ngày phát hiện:** 14/12/2026 (khi chuẩn bị render Tập 38 VI/EN/JA + thumbnail).
**Quyết định của người dùng cùng ngày:** **ghi nhận lỗi, chưa làm tiếp** — chưa sinh lại audio, chưa render. Báo cáo này là hồ sơ để lượt sau làm tiếp đúng hướng.

## 1. Kết luận ngắn

- **Tập 33 = Natascha Kampusch — đã làm xong** (kịch bản 240 câu, 152 ảnh Vienna, stems/shots/video3 đã dựng, `xuat_ban/` còn SRT + thumbnail, media đã dọn sau đăng theo AGENTS mục 11).
- **Tập 38 vụ thật = Aileen Wuornos (Florida)** — kịch bản `.md` 218 câu (VI), 188 ảnh nền và `Bang_Shot_Anh_Tap38.md` đều thuộc vụ này, **đúng**.
- **Phần bị nhầm:** `.work/script_tap38.json` / `script_tap38_EN.json` / `script_tap38_JA.json` là bản sao **nguyên văn từng chữ** của `script_tap33*.json` (đã so khớp 240/240 câu VI; EN/JA cùng cấu trúc). Audio Higgs trộn 13/12/2026 sinh từ bản sao đó ⇒ **audio hiện tại của Tập 38 đọc kịch bản Kampusch của Tập 33**, không phải Wuornos.
- Hệ quả: `BaoCao_QC_Audio_Higgs_Tap38.md` (13/12) đo đúng bộ audio Kampusch đó, **không áp dụng được** cho Tập 38 (Wuornos) khi sinh lại audio.

## 2. Số đo đã kiểm (14/12/2026)

| Hạng mục | Kết quả |
|---|---|
| `01_KICH_BAN/Ho_So_Toi_Pham/Tap38/kichban_tap38_19112026.md` | Wuornos/Aileen, **218 câu** (parse_kichban) |
| `Tap38_EN/kichban_tap38_EN.md` | Wuornos, **216 câu** — lệch −2 so với VI |
| `Tap38_JA/kichban_tap38_JA.md` | **232 câu** — lệch +14 so với VI (cần rà parity trước khi TTS) |
| `Tap33/kichban_tap33_19112026.md` + `script_tap33.json` | Kampusch, 240 câu |
| `script_tap38.json` vs `script_tap33.json` | **Giống hệt 240/240 câu** (id + text) — bản sao của Tập 33 |
| Bản Kampusch trong `.work/_backup_before_shuffle/01_KICH_BAN/Tap38/` | Parse ra đúng 240 câu = `script_tap33.json` (nguồn gốc bản sao) |
| Master mp3 Tập 38 hiện tại (đo bằng ffmpeg) | VI **2120,02 s** · EN **1987,18 s** · JA **2376,29 s** — đều là giọng đọc Kampusch 240 câu |
| `assets/bg/t38_*.png` | **188 file = 188 job** trong `bg_jobs_tap38.json`, 0 thiếu, 0 thừa |
| `map_shot_anh.py --check 38` | **ĐẠT** về cơ học (188 shot, 0 lỗi mapping, 0 ảnh thiếu) — nhưng mapping theo mã câu Wuornos 218, không khớp timeline Kampusch |
| `map_shot_anh.py --shots 38` (mọi ngôn ngữ) | **TRƯỢT**: 81 mã câu của bảng shot không có trong timeline (timeline đang là Kampusch 240) |

## 3. Việc đã sửa trong lượt 14/12 (có sao lưu)

Timeline `.work/timeline_s*_t38.json` trên đĩa là bản 30/11 (VI 1923,65 s · EN 1700,29 s · JA 2214,77 s), lệch master mp3 mới 13/12 tới **196,4 s (VI) · 286,9 s (EN) · 161,5 s (JA)** — vi phạm T20/H14 nếu dựng ngay.

- Sao lưu bản cũ → `.work/_cu/t38_timeline_old_20261214/`.
- Dựng lại timeline từ SRT 13/12 + `script_tap38*.json` bằng `.work/_rebuild_timeline_t38_from_srt.py`: **240/240 câu khớp chữ ở cả 3 ngôn ngữ**, total = đúng mp3 (VI 2119,98 · EN 1987,14 · JA 2376,26 s).
- Lưu ý: timeline mới này khớp **bộ audio Kampusch hiện tại**; khi sinh audio Wuornos phải dựng lại timeline (và SRT) từ audio mới.

## 4. Vấn đề còn tồn đọng trước khi render Tập 38 (Wuornos)

1. **Sinh lại audio Wuornos 218 câu × VI/EN/JA** bằng Higgs (đường Mac MLX `generate_higgs_prod_t38.py` như lượt 13/12, hoặc Kaggle theo `QUY_TAC_AUDIO_HIGGS.md`) — máy Windows hiện tại chưa chạy đường này trong lượt này. Trước khi sinh: dựng lại `script_tap38*.json` từ `.md` Wuornos (sao lưu bản Kampusch hiện tại vào `_cu/`), rà parity EN (216) / JA (232) về đúng 218 câu.
2. **Soi chữ AI trong ảnh ở full-res (H2/H26)** cho các nền đã thấy ký tự giả ở cỡ montage (chưa kết luận cuối): `t38_a1_02_roadside_diner...` (biển "DINER"), `t38_a1_08_driver_silhouette...` (biển số xe), `t38_a1_10_electronics_repair_shop...` ("POX SCREP"), `t38_a2_10_balcony...` (biển "HOTEL MOTEL"), `t38_a3_13_pawn_shops_row...`, `t38_a3_15_blank_receipt...` ("PAWN SHOP/RECEIPT"). Nền lỗi ⇒ sinh lại cùng tên (H27), dời ảnh cũ vào `_cu/`.
3. **`thumb_bg` sai:** cấu hình `EPISODES["38"]["thumb_bg"] = t38_subterranean_vault_door` — file không tồn tại trong `assets/bg/` ⇒ `package.py` sẽ lỗi khi làm thumbnail. Chọn lại nền Wuornos có thật khi render.
4. Audio Kampusch hiện tại (VI/EN/JA 13/12) là bản đọc trùng kịch bản Tập 33 — khi thay bằng audio Wuornos, **sao lưu vào `.work/_cu/` trước** (L5), đừng xoá.

## 5. Trạng thái chốt

- Người dùng chốt 14/12/2026: **ghi nhận, chưa làm tiếp**.
- Chưa có video Tập 38 nào được render từ bộ file lẫn lộn này; không có file thành phẩm nào bị ghi đè ngoài 3 timeline (đã sao lưu).
