# Báo cáo: Xoá file `.zip` + rà audio Tập 1–33 — 07/12/2026

## 1. Yêu cầu

Người dùng yêu cầu: **"xoá file zip, và những file audio từ tập 1 đến 33"**.

## 2. Quyết định (có xin ý kiến trước)

Đã hỏi người dùng về phạm vi audio. **Người dùng chọn: xoá `.work` trung gian Tập 1–33 + toàn bộ file zip, giữ nguyên bộ mẫu giọng trong `assets/`.**

## 3. Kết quả xoá

**3 file zip** (tạo 05/12) — chuyển vào thùng rác bằng `mavis-trash` (khôi phục được):

| File zip | Dung lượng | Đối chiếu SHA-256 với bản trên đĩa |
|---|---|---|
| `02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JensenHuang_3lang.zip` | 90 MB | 6/6 file trùng byte |
| `02_SAN_XUAT/TIKTOK/TinNong_JensenHuang/TinNong_JensenHuang_TikTok_audio_3lang.zip` | 91 MB | 289/306 trùng; 17 file khác (bản trên đĩa mới hơn) |
| `.work/audio_s_higgs_jh_all.zip` | 133 MB | 759/777 trùng; 18 file khác (bản trên đĩa mới hơn) |

Không script nào trong repo tham chiếu 3 file zip này (đã grep toàn bộ).

## 4. Phát hiện quan trọng: audio Tập 1–33 gần như không còn

Trước khi xoá audio, rà soát toàn dự án (11 ngày sau lần dọn trước, 25/11):

| Nhóm | Tình trạng ngày 07/12 |
|---|---|
| **Thành phẩm xuất bản Tập 1–33** | **Đã không còn** — `02_SAN_XUAT/Tap*` không còn thư mục nào; TIKTOK Tap01–15 sạch; master Tập 24/25 đã bị xoá trước đó |
| `.work/` trung gian Tập 1–33 | Chỉ còn **8 file / 6,8 MiB** tại `.work/voxcpm_raw/N1_T30` — mẫu giọng thô, được `pack_n1_t30.py` + `generate_female_young_voice.py` tham chiếu → **giữ lại** |
| `assets/voice_ref_*` (mẫu giọng clone) | 262 file / 287 MiB, gắn nhãn `_t01`–`_t10` → **giữ lại** theo lựa chọn của người dùng |

Các audio còn lại trong `.work/` thuộc **Tập 41, Tập 70, JensenHuang** — ngoài phạm vi.

### Bẫy nhận diện: `_tNN` trong tên file KHÔNG phải luôn là số tập

Nhiều file Higgs có đuôi `_t02_v0`, `_t03_v0` — đây là **tham số nhiệt độ sampling (t=0.2 / 0.3)**, không phải "Tập 02 / Tập 03". Ví dụ:
`.work/kaggle_higgs/out_higgs_jh_vi/1_03_1_D_D_NEW_subbass-husky_t02_v0.wav` thuộc JensenHuang, không phải Tập 2.

Nếu lọc bằng regex `_t\d{2}` sẽ xoá nhầm **363 file** (99,3 MiB) thuộc JensenHuang và Tập 41. Quy ước đúng của dự án là **tên thư mục** (`audio_s_higgs_tNN`, `out_higgs_prod_tNN`, `stems_tNN`).

## 5. Kiểm chứng sau khi xoá

- `find . -type f -iname '*.zip'` → **0 file**.
- JensenHuang còn nguyên: 3 master `.mp3` trong `BayTamLyVaHanhVi/`, 258 file wav trong `TIKTOK/TinNong_JensenHuang/audio/`, 1.624 file wav trong `.work/*jh*`.
- Tập 41 còn nguyên: `audio_s_higgs_t41` 230 file, `Ho_So_Toi_Pham/Tap41/xuat_ban/` đủ mp3 + wav + srt + báo cáo nghe.
- Tiến trình đang chạy (`generate_higgs_prod_t41ja.py --gen-only`, khởi động 09:06) **không bị ảnh hưởng** — nằm ngoài phạm vi xoá.

## 6. Bài học

- Quy ước nhận diện tập của dự án là **tên thư mục**, không phải hậu tố trong tên file. Suy ra tập từ tên file sẽ bắt nhầm tham số kỹ thuật (temperature, seed, version).
- Tập 1–33 trong `02_SAN_XUAT/` đã được dọn từ trước; phần còn lại trong `.work/` là Tập 41/70 và JensenHuang — **không được xoá theo yêu cầu "tập 1 đến 33"**.
- `assets/voice_ref_*` là hạ tầng clone giọng (có trong `00_TIEU_CHUAN/QUY_TAC_AUDIO_HIGGS.md`), git-track, đang được script dùng → không xoá.
