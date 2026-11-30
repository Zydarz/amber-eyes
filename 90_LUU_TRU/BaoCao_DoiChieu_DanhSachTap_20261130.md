# BÁO CÁO ĐỐI CHIẾU DANH SÁCH TẬP ↔ KỊCH BẢN — 30/11/2026 (bản 2, thay bản đầu)

**Nguồn danh sách tập (người dùng chốt):** thư mục `01_KICH_BAN/Ho_So_Toi_Pham` — **69 thư mục `Tap01…Tap69`, đủ, không thiếu/thừa số**; báo cáo thống kê cũng đủ 69 dòng Series 1.
Bản kịch bản chuẩn của mỗi tập = file `kichban_tapNN_<ngày>[_v2].md` **không có hậu tố** `_cu / _ban_goc / _truoc_review / _pre_directors / _backup`, ngày mới nhất. Đếm câu bằng `parse_kichban.py`.

## 0. Đính chính báo cáo bản đầu
- **Tập 02, 03, 04 KHÔNG lệch** (bản đầu báo lệch là sai): script chọn nhầm bản `_truoc_review`/`_ban_goc`. Bản chuẩn (05/11): **203 / 218 / 212 câu = đúng báo cáo thống kê**. Tập 01 chuẩn là `_v2` = 205 câu, đúng.
- Lần sửa nhầm Series 2 đã hoàn tác (Series 2 khớp 45/45).

## 1. Kết quả
- **48/69 tập khớp số câu**; **21/69 tập lệch** (bảng mục 2).
- **Tên hồ sơ:** 0 tập sai vụ án (so tên riêng trong tiêu đề báo cáo với nội dung kịch bản). **Quốc gia: chưa kiểm.**

## 2. Tập lệch số câu (báo cáo → kịch bản chuẩn)
| Tập | Báo cáo | Kịch bản thật | Chênh | File |
|---:|---:|---:|---:|---|
| 31 | 234 | **242** | +8 | `kichban_tap31_27112026.md` |
| 36 | 240 | **237** | -3 | `kichban_tap36_19112026.md` |
| 38 | 240 | **218** | -22 | `kichban_tap38_19112026.md` |
| 41 | 240 | **227** | -13 | `kichban_tap41_19112026.md` |
| 42 | 240 | **215** | -25 | `kichban_tap42_19112026.md` |
| 46 | 240 | **241** | +1 | `kichban_tap46_19112026.md` |
| 48 | 61 | **240** | +179 | `kichban_tap48_19112026.md` |
| 49 | 61 | **243** | +182 | `kichban_tap49_19112026.md` |
| 51 | 55 | **240** | +185 | `kichban_tap51_22112026.md` |
| 52 | 240 | **221** | -19 | `kichban_tap52_19112026.md` |
| 55 | 240 | **242** | +2 | `kichban_tap55_19112026.md` |
| 56 | 240 | **221** | -19 | `kichban_tap56_19112026.md` |
| 57 | 240 | **227** | -13 | `kichban_tap57_19112026.md` |
| 59 | 240 | **216** | -24 | `kichban_tap59_19112026.md` |
| 60 | 60 | **240** | +180 | `kichban_tap60_22112026.md` |
| 62 | 240 | **207** | -33 | `kichban_tap62_19112026.md` |
| 63 | 240 | **231** | -9 | `kichban_tap63_19112026.md` |
| 64 | 48 | **52** | +4 | `kichban_tap64_22112026.md` |
| 65 | 240 | **211** | -29 | `kichban_tap65_19112026.md` |
| 67 | 240 | **220** | -20 | `kichban_tap67_19112026.md` |
| 68 | 46 | **49** | +3 | `kichban_tap68_22112026.md` |

Nhóm nguyên nhân:
- **Số cũ khi kịch bản chưa mở rộng** (cần cập nhật): Tập 48 (61→240), 49 (61→243), 51 (55→240), 60 (60→240); Tập 64 (48→52), 68 (46→49).
- **Báo cáo ghi mặc định 240**, kịch bản thật ngắn hơn: Tập 36, 38, 41, 42, 52, 56, 57, 59, 62, 63, 65, 67 (207–237 câu); dài hơn: 46 (241), 55 (242).
- Tập 31: 234→242 (thêm 8 câu 27/11). Tập 34 đã sửa thành 210.

## 3. Lỗi nghiêm trọng khác: `bg_jobs` lệch kịch bản (cổng `qc_bg_mapping.py` TRƯỢT)
| Tập | Kịch bản | Cổng | Bằng chứng |
|---|---|---|---|
| 42 | Tsutomu Miyazaki, 215 câu | M1 sai 130/210 · M5 chưa phủ 208/215 · M4 114/210 mẫu chung | shot_map chỉ 8 shot |
| 44 | Kipland Kinkel, 240 câu | M1 sai 178/175 · M5 chưa phủ 205/240 | job đầu "chú voi buộc dây vào cọc" = nội dung Series 2 |
| 45 | Lâm Quá Vân, 240 câu | M1 sai 81/174 · M5 chưa phủ 147/240 | job đầu "THE HOOK…" kiểu Series 2 |
Tập 26–41, 43, 46–63, 65, 67 còn lại: cổng ĐẠT. Gốc rễ chưa kiểm chứng (nghi file `bg_jobs` Series 2 ghi trùng tên). Chưa sinh ảnh 3 tập này.

## 4. Cột Số shot / Số ảnh
- "Số shot" Tập 26–67 là công thức 245 (240 câu + 5 thẻ), **không phải** số shot thật (116–210 theo `shot_map`/Bảng Shot H28).
- "Số ảnh": Tập 31 (đĩa 170), 32 (143) còn ghi 0; Tập 33, 34 đã sửa.

## 5. Chờ người dùng quyết
1. Cho phép cập nhật hàng loạt cột câu / shot / ảnh trong `BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md` theo bảng mục 2 và 4.
2. Tập 44, 45: viết lại `bg_jobs` đúng vụ (H27); Tập 42: viết lại bộ prompt mẫu chung — trước khi sinh ảnh.
