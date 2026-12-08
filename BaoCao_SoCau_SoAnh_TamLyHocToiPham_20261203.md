# BÁO CÁO SỐ CÂU ĐỌC & SỐ ẢNH CẦN SINH — TÂM LÝ HỌC TỘI PHẠM (45 tập + chuyên đề)

*Đo ngày 03/12/2026 trực tiếp từ `01_KICH_BAN/TamLyHocToiPham/kichban_tap*.md` bằng `parse_lines()` của `.work/parse_kichban.py` (cùng bộ tách câu pipeline dùng; tiêu đề hồi dạng chữ "một/hai…" đã chuẩn hoá số vì parser gốc chỉ nhận chữ số).*

## Tổng
- **Số câu đọc (bản VN): 10,966** · trung bình **238 câu mỗi tập** (46 file = 45 tập + chuyên đề).
- **Số shot (ước): ≈ 10,027** — 3 tập đã có bảng shot (42/44/45) lấy số thật, còn lại ước = số câu × 0,918.
- **Số ảnh cần sinh:** theo cách 3 bảng shot hiện có làm (1 shot = 1 ảnh) ≈ **10,027**; theo chuẩn H25 (≈1,64 shot/ảnh, riêng Tập 45 đã chốt **160 ảnh**) ≈ **6,200**.

## Cách tính (nói rõ phần ước lượng)
- **Câu đọc: ĐO THẬT.**
- **Shot: ƯỚC.** Chỉ 3 tập có `Bang_Shot_Anh_*`: T42 = 210 shot/225 câu, T44 = 213/218, T45 = 160/240 → tỉ lệ chung **0,918 shot/câu**. Tập chưa lập bảng chưa có số thật; số thật chỉ có sau khi lập bảng shot (H25) hoặc chạy `map_shot_anh.py`.
- **Ảnh: ƯỚC theo 2 kịch bản** vì hai quy ước đang lệch nhau (AGENTS.md H25 mục tiêu 120–160 nền/tập ~240 shot; bảng shot Tập 44/45 gán 1 ảnh cho mỗi shot). Cần bạn chốt.

## Bảng từng tập
| Tập | Số câu | Số từ | Câu theo hồi 1/2/3/4/5 | Shot | Ảnh (H25, ÷1,64) |
|---|---:|---:|---|---:|---:|
| 01 | 233 | 6,021 | 22/52/74/44/41 | 214 | 131 |
| 02 | 226 | 6,071 | 27/50/73/38/38 | 208 | 127 |
| 03 | 221 | 5,810 | 26/51/66/39/39 | 203 | 124 |
| 04 | 211 | 5,472 | 31/46/62/36/36 | 194 | 119 |
| 05 | 218 | 5,288 | 27/56/58/35/42 | 200 | 122 |
| 06 | 244 | 5,799 | 40/52/58/50/44 | 224 | 137 |
| 07 | 245 | 5,478 | 40/52/59/50/44 | 225 | 138 |
| 08 | 244 | 5,381 | 40/52/58/50/44 | 224 | 137 |
| 09 | 246 | 5,168 | 40/52/60/50/44 | 226 | 138 |
| 10 | 245 | 5,091 | 40/52/59/50/44 | 225 | 138 |
| 11 | 246 | 6,522 | 40/52/59/50/45 | 226 | 138 |
| 12 | 245 | 6,034 | 40/51/60/50/44 | 225 | 138 |
| 13 | 244 | 5,784 | 40/51/59/50/44 | 224 | 137 |
| 14 | 245 | 6,933 | 40/52/58/50/45 | 225 | 138 |
| 15 | 245 | 6,496 | 40/52/59/50/44 | 225 | 138 |
| 16 | 245 | 6,381 | 40/52/59/50/44 | 225 | 138 |
| 17 | 245 | 7,117 | 40/52/59/50/44 | 225 | 138 |
| 18 | 250 | 6,430 | 40/55/59/52/44 | 230 | 141 |
| 19 | 243 | 6,070 | 40/51/58/50/44 | 223 | 136 |
| 20 | 246 | 6,713 | 40/51/58/53/44 | 226 | 138 |
| 21 | 243 | 6,451 | 40/51/58/50/44 | 223 | 136 |
| 22 | 243 | 6,079 | 40/51/58/50/44 | 223 | 136 |
| 23 | 247 | 7,028 | 40/54/59/50/44 | 227 | 139 |
| 24 | 245 | 6,766 | 40/52/59/50/44 | 225 | 138 |
| 25 | 244 | 6,575 | 40/51/59/50/44 | 224 | 137 |
| 26 | 244 | 7,697 | 40/52/58/50/44 | 224 | 137 |
| 27 | 245 | 6,975 | 40/52/59/50/44 | 225 | 138 |
| 28 | 245 | 6,637 | 40/52/59/50/44 | 225 | 138 |
| 29 | 245 | 5,859 | 40/52/58/51/44 | 225 | 138 |
| 30 | 248 | 5,760 | 40/53/58/51/46 | 228 | 140 |
| 31 | 243 | 5,574 | 40/51/58/50/44 | 223 | 136 |
| 32 | 247 | 5,431 | 41/51/58/52/45 | 227 | 139 |
| 33 | 245 | 5,182 | 41/51/58/50/45 | 225 | 138 |
| 34 | 246 | 4,990 | 41/51/59/51/44 | 226 | 138 |
| 35 | 243 | 7,400 | 25/60/87/36/35 | 223 | 136 |
| 36 | 233 | 7,466 | 25/60/82/33/33 | 214 | 131 |
| 37 | 230 | 6,882 | 27/64/79/29/31 | 211 | 129 |
| 38 | 223 | 6,923 | 25/66/69/32/31 | 205 | 126 |
| 39 | 225 | 5,112 | 32/55/60/42/36 | 207 | 127 |
| 40 | 246 | 5,276 | 45/49/59/46/47 | 226 | 138 |
| 41 | 240 | 6,659 | 45/50/60/45/40 | 160 (bg_jobs thật) | 160 |
| 42 | 225 | 5,626 | 51/44/59/37/34 | 210 (bảng shot thật) | 129 |
| 43 | 245 | 5,223 | 59/52/73/38/23 | 225 | 138 |
| 44 | 218 | 5,014 | 46/45/58/33/36 | 213 (bảng shot thật) | 130 |
| 45 | 240 | — | 44/51/56/44/45 | 160 (bảng shot thật) | 160 |
| CĐ | 240 | 7,274 | — | 220 | 135 |
| **Tổng** | **10,966** | **—** | | **10,027** | **6,200** |

*Cột Ảnh kịch bản "1 shot = 1 ảnh" = cột Shot.*

## Phát hiện cần xử lý
1. **Tập 42 có 210 shot nhưng chỉ 10 prompt khác nhau** (bảng shot dùng prompt mẫu chung) → trượt H27 M4 và H22/H25. Bảng này phải viết lại trước khi sinh ảnh. Tập 44 (175 prompt khác nhau/213 shot) và Tập 45 (160/160) không có lỗi này.
2. **Bảng tổng hợp cũ `02_SAN_XUAT/TamLyHocToiPham/BANG_TONG_HOP_SAN_XUAT_45_TAP.md` (26/11) đã lỗi thời:** tổng 10.545 câu, nay đo ra 10,933; ví dụ Tập 45 ghi 183 câu, nay 207; Tập 11–28 ghi ~4.400–4.600 từ, nay 5.000–7.700 từ. Nên sinh lại sau khi chốt kịch bản.
3. **Số câu Tập 01–05, 35–38, 40 trước đây không đếm được** nếu dùng parser nguyên bản (tiêu đề "HỒI một:") — nay đã đếm được bằng cách chuẩn hoá. `build_video3.py` có thể gặp lỗi tương tự với 10 tập này, chưa kiểm.
4. Số câu của Tập 41 (181) thấp hơn hẳn mặt bằng ~245 → thời lượng ngắn hơn. Tập 45 đã được bổ sung từ 207 lên 240 câu (160 shot/160 ảnh).
5. **Chưa kiểm:** thời lượng thật mỗi shot (cần audio/timeline), và tuân thủ H10 (3–15 s/shot).

## Việc bạn cần quyết
- Chốt quy ước ảnh: **1 shot = 1 ảnh** (~10,041 ảnh) hay **chuẩn H25** (~6,147 ảnh). Chênh ~3,894 ảnh.
- Cho phép lập bảng shot cho tập còn thiếu và viết lại bảng Tập 42.


---

## CẬP NHẬT 03/12/2026 (sau khi xử lý) — số liệu thật từ file JSON

Các mục "Shot (ước)" và "Ảnh (ước)" ở trên đã **lỗi thời**: nay **mọi tập đều có file `bg_jobs_*.json` và `Bang_Shot_Anh_*.md` cùng định dạng** (cả Tập 41, 42, 44, 45 và Chuyên đề). Số ảnh cần sinh = số job thật.

### Đã làm
- Viết lại / mở rộng prompt cho Tập 07–28, 39, 43 (113–140 job/tập), sửa Tập 06 và 29–34 (thêm câu thiếu, tách job quá 3 câu, sửa prompt trùng).
- Tập 41, 42, 44, 45: JSON gốc ở `.work/bg_jobs_tapNN.json` (qua `qc_bg_mapping.py` và `map_shot_anh.py --check`: ĐẠT, 0 lỗi mapping). Đã chép vào thư mục TamLyHocToiPham và sinh bảng.
- **Tập 42 không còn là 10 prompt như báo cáo trên:** bg_jobs thật có 151 job, 151 prompt khác nhau.
- Tạo lại 46 bảng `Bang_Shot_Anh_*.md` cùng định dạng; xóa 3 bảng trùng trong `01_KICH_BAN/TamLyHocToiPham/` (bản sao ở `.work/_cu/bang_shot_old_20261203/`).
- Kiểm bằng `validate.py` (tự viết): Tập 06–34, 39, 43 đều 0 câu thiếu, 0 trùng, 0 prompt trùng, 0 từ cấm V9.

### Số job thật (= số ảnh cần sinh)
**Tổng 47 file JSON · 6,855 job.**

| Tập | Job (ảnh) | Prompt khác nhau | Số câu phủ |
|---|---:|---:|---:|
| CĐ | 176 | 176 | 240 |
| 01 | 177 | 177 | 238 |
| 02 | 171 | 171 | 229 |
| 03 | 187 | 187 | 224 |
| 04 | 167 | 167 | 215 |
| 05 | 162 | 162 | 221 |
| 06 | 177 | 177 | 241 |
| 07 | 129 | 129 | 242 |
| 08 | 121 | 121 | 241 |
| 09 | 115 | 115 | 243 |
| 10 | 115 | 115 | 242 |
| 11 | 114 | 114 | 243 |
| 12 | 113 | 113 | 242 |
| 13 | 114 | 114 | 241 |
| 14 | 113 | 113 | 242 |
| 15 | 114 | 114 | 242 |
| 16 | 115 | 115 | 242 |
| 17 | 121 | 121 | 242 |
| 18 | 123 | 123 | 247 |
| 19 | 120 | 120 | 240 |
| 20 | 122 | 122 | 243 |
| 21 | 120 | 120 | 240 |
| 22 | 120 | 120 | 240 |
| 23 | 123 | 123 | 244 |
| 24 | 121 | 121 | 242 |
| 25 | 121 | 121 | 241 |
| 26 | 120 | 120 | 241 |
| 27 | 122 | 122 | 242 |
| 28 | 122 | 122 | 242 |
| 29 | 175 | 175 | 242 |
| 30 | 175 | 175 | 245 |
| 31 | 175 | 175 | 240 |
| 32 | 175 | 175 | 244 |
| 33 | 175 | 175 | 242 |
| 34 | 175 | 175 | 243 |
| 35 | 166 | 166 | 240 |
| 36 | 139 | 139 | 230 |
| 37 | 140 | 140 | 227 |
| 38 | 208 | 208 | 220 |
| 39 | 140 | 140 | 222 |
| 40 | 175 | 175 | 240 |
| 40 | 175 | 175 | 240 |
| 41 | 157 | 157 | 227 |
| 42 | 151 | 151 | 215 |
| 43 | 126 | 126 | 242 |
| 44 | 231 | 231 | 240 |
| 45 | 162 | 162 | 240 |

### Còn tồn đọng
- Prompt Tập 29–34 trùng được tách bằng đuôi góc máy tự động, cảnh vẫn gần lặp → nên viết lại tay.
- Tập 29–34 (175 job) và 06 (177) vẫn theo mẫu cũ, cao hơn mặt bằng 113–140.
- Chưa soi bằng mắt prompt nào; chưa sinh ảnh (chưa tốn credit).
- `qc_bg_mapping.py` / `map_shot_anh.py` chưa chạy cho bộ TamLyHocToiPham ngoài 41/42/44/45.
- Quyết định quy ước ảnh (1 shot = 1 ảnh hay H25) vẫn chờ anh.


---

## CẬP NHẬT 05/12/2026 — SỐ CÂU THOẠI HIỆN TẠI TỪNG TẬP (đo lại)

*Đo lại trực tiếp từ `01_KICH_BAN/TamLyHocToiPham/kichban_*.md` bằng `parse_lines()` của `.work/parse_kichban.py` (tiêu đề "HỒI một…năm" chuẩn hoá thành số). Chỉ đếm câu thuộc lời thoại (LOI); không đếm thẻ SFX/BGM/Nghỉ.*

- **Tổng hiện tại: 11,027 câu · 282,168 từ · 46 file** (báo cáo ngày 03/12 ghi 10,966 câu).
- **Thay đổi so với bảng đo 03/12:** Tập 41: 240 → **243** câu (6,659 → 6,695 từ) · Tập 45: 240 → **239** câu (nay có số từ 6,214; hồi 4: 44 → 43) · Chuyên đề: bổ sung câu theo hồi 40/58/50/51/41. Mọi tập khác **không đổi**.

| Tập | Số câu hiện tại | Số từ | Câu theo hồi 1/2/3/4/5 |
|---|---:|---:|---|
| CD | 240 | 7,274 | 40/58/50/51/41 |
| 01 | 233 | 6,021 | 22/52/74/44/41 |
| 02 | 226 | 6,071 | 27/50/73/38/38 |
| 03 | 221 | 5,810 | 26/51/66/39/39 |
| 04 | 211 | 5,472 | 31/46/62/36/36 |
| 05 | 218 | 5,288 | 27/56/58/35/42 |
| 06 | 244 | 5,799 | 40/52/58/50/44 |
| 07 | 245 | 5,478 | 40/52/59/50/44 |
| 08 | 244 | 5,381 | 40/52/58/50/44 |
| 09 | 246 | 5,168 | 40/52/60/50/44 |
| 10 | 245 | 5,091 | 40/52/59/50/44 |
| 11 | 246 | 6,522 | 40/52/59/50/45 |
| 12 | 245 | 6,034 | 40/51/60/50/44 |
| 13 | 244 | 5,784 | 40/51/59/50/44 |
| 14 | 245 | 6,933 | 40/52/58/50/45 |
| 15 | 245 | 6,496 | 40/52/59/50/44 |
| 16 | 245 | 6,381 | 40/52/59/50/44 |
| 17 | 245 | 7,117 | 40/52/59/50/44 |
| 18 | 250 | 6,430 | 40/55/59/52/44 |
| 19 | 243 | 6,070 | 40/51/58/50/44 |
| 20 | 246 | 6,713 | 40/51/58/53/44 |
| 21 | 243 | 6,451 | 40/51/58/50/44 |
| 22 | 243 | 6,079 | 40/51/58/50/44 |
| 23 | 247 | 7,028 | 40/54/59/50/44 |
| 24 | 245 | 6,766 | 40/52/59/50/44 |
| 25 | 244 | 6,575 | 40/51/59/50/44 |
| 26 | 244 | 7,697 | 40/52/58/50/44 |
| 27 | 245 | 6,975 | 40/52/59/50/44 |
| 28 | 245 | 6,637 | 40/52/59/50/44 |
| 29 | 245 | 5,859 | 40/52/58/51/44 |
| 30 | 248 | 5,760 | 40/53/58/51/46 |
| 31 | 243 | 5,574 | 40/51/58/50/44 |
| 32 | 247 | 5,431 | 41/51/58/52/45 |
| 33 | 245 | 5,182 | 41/51/58/50/45 |
| 34 | 246 | 4,990 | 41/51/59/51/44 |
| 35 | 243 | 7,400 | 25/60/87/36/35 |
| 36 | 233 | 7,466 | 25/60/82/33/33 |
| 37 | 230 | 6,882 | 27/64/79/29/31 |
| 38 | 223 | 6,923 | 25/66/69/32/31 |
| 39 | 225 | 5,112 | 32/55/60/42/36 |
| 40 | 246 | 5,276 | 45/49/59/46/47 |
| 41 | 243 | 6,695 | 45/53/60/45/40 |
| 42 | 225 | 5,626 | 51/44/59/37/34 |
| 43 | 245 | 5,223 | 59/52/73/38/23 |
| 44 | 218 | 5,014 | 46/45/58/33/36 |
| 45 | 239 | 6,214 | 44/51/56/43/45 |
| **Tổng** | **11,027** | **282,168** | |

*Lưu ý: cột "Số câu phủ" ở bảng job phía trên là số câu mà các job `bg_jobs` bao phủ (có thể lệch vài câu so với số câu đọc thật do cách tách câu theo mã `#`); khi chạy `map_shot_anh.py --check` mới là cổng quyết định. Tập 41 và 45 vừa đổi số câu ⇒ phải chạy lại `map_shot_anh.py XX` + `--check` (H28d) trước khi sinh ảnh.*


---

## BẢNG MAPPING 05/12/2026 — Job (ảnh) ↔ Số câu thoại hiện tại

*Ghép bảng "Số job thật" (03/12) với số câu đọc đo lại 05/12. **Chênh** = Số câu hiện tại − Số câu phủ: dương = kịch bản có câu chưa job nào phủ; âm = job còn mã câu không còn tồn tại (vi phạm H27 M1/M5, H28). Bảng job liệt kê Tập 40 hai lần (hai dòng giống hệt); giữ nguyên, chỉ ghép 1 lần.*

| Tập | Job (ảnh) | Prompt khác nhau | Số câu phủ | Số câu hiện tại | Chênh | Câu/ảnh | Đã sinh | Còn thiếu | Tiến độ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CĐ | 176 | 176 | 240 | 240 | +0 | 1.36 | 0 | 176 | 0% |
| 01 | 177 | 177 | 238 | 233 | -5 | 1.32 | 177 | 0 | 100% |
| 02 | 171 | 171 | 229 | 226 | -3 | 1.32 | 171 | 0 | 100% |
| 03 | 187 | 187 | 224 | 221 | -3 | 1.18 | 187 | 0 | 100% |
| 04 | 167 | 167 | 215 | 211 | -4 | 1.26 | 167 | 0 | 100% |
| 05 | 162 | 162 | 221 | 218 | -3 | 1.35 | 115 | 47 | 70% |
| 06 | 177 | 177 | 241 | 244 | +3 | 1.38 | 0 | 177 | 0% |
| 07 | 129 | 129 | 242 | 245 | +3 | 1.90 | 0 | 129 | 0% |
| 08 | 121 | 121 | 241 | 244 | +3 | 2.02 | 0 | 121 | 0% |
| 09 | 115 | 115 | 243 | 246 | +3 | 2.14 | 0 | 115 | 0% |
| 10 | 115 | 115 | 242 | 245 | +3 | 2.13 | 0 | 115 | 0% |
| 11 | 114 | 114 | 243 | 246 | +3 | 2.16 | 0 | 114 | 0% |
| 12 | 113 | 113 | 242 | 245 | +3 | 2.17 | 0 | 113 | 0% |
| 13 | 114 | 114 | 241 | 244 | +3 | 2.14 | 0 | 114 | 0% |
| 14 | 113 | 113 | 242 | 245 | +3 | 2.17 | 0 | 113 | 0% |
| 15 | 114 | 114 | 242 | 245 | +3 | 2.15 | 0 | 114 | 0% |
| 16 | 115 | 115 | 242 | 245 | +3 | 2.13 | 0 | 115 | 0% |
| 17 | 121 | 121 | 242 | 245 | +3 | 2.02 | 0 | 121 | 0% |
| 18 | 123 | 123 | 247 | 250 | +3 | 2.03 | 0 | 123 | 0% |
| 19 | 120 | 120 | 240 | 243 | +3 | 2.02 | 0 | 120 | 0% |
| 20 | 122 | 122 | 243 | 246 | +3 | 2.02 | 0 | 122 | 0% |
| 21 | 120 | 120 | 240 | 243 | +3 | 2.02 | 0 | 120 | 0% |
| 22 | 120 | 120 | 240 | 243 | +3 | 2.02 | 0 | 120 | 0% |
| 23 | 123 | 123 | 244 | 247 | +3 | 2.01 | 0 | 123 | 0% |
| 24 | 121 | 121 | 242 | 245 | +3 | 2.02 | 0 | 121 | 0% |
| 25 | 121 | 121 | 241 | 244 | +3 | 2.02 | 0 | 121 | 0% |
| 26 | 120 | 120 | 241 | 244 | +3 | 2.03 | 0 | 120 | 0% |
| 27 | 122 | 122 | 242 | 245 | +3 | 2.01 | 0 | 122 | 0% |
| 28 | 122 | 122 | 242 | 245 | +3 | 2.01 | 0 | 122 | 0% |
| 29 | 175 | 175 | 242 | 245 | +3 | 1.40 | 0 | 175 | 0% |
| 30 | 175 | 175 | 245 | 248 | +3 | 1.42 | 0 | 175 | 0% |
| 31 | 175 | 175 | 240 | 243 | +3 | 1.39 | 0 | 175 | 0% |
| 32 | 175 | 175 | 244 | 247 | +3 | 1.41 | 0 | 175 | 0% |
| 33 | 175 | 175 | 242 | 245 | +3 | 1.40 | 0 | 175 | 0% |
| 34 | 175 | 175 | 243 | 246 | +3 | 1.41 | 0 | 175 | 0% |
| 35 | 166 | 166 | 240 | 243 | +3 | 1.46 | 0 | 166 | 0% |
| 36 | 139 | 139 | 230 | 233 | +3 | 1.68 | 0 | 139 | 0% |
| 37 | 140 | 140 | 227 | 230 | +3 | 1.64 | 0 | 140 | 0% |
| 38 | 208 | 208 | 220 | 223 | +3 | 1.07 | 0 | 208 | 0% |
| 39 | 140 | 140 | 222 | 225 | +3 | 1.61 | 0 | 140 | 0% |
| 40 | 175 | 175 | 240 | 246 | +6 | 1.41 | 0 | 175 | 0% |
| 40 *(dòng lặp)* | 175 | 175 | 240 | 246 | +6 | 1.41 | 0 | 175 | 0% |
| 41 | 157 | 157 | 227 | 243 | +16 | 1.55 | 157 | 0 | 100% |
| 42 | 151 | 151 | 215 | 225 | +10 | 1.49 | 151 | 0 | 100% |
| 43 | 126 | 126 | 242 | 245 | +3 | 1.94 | 0 | 126 | 0% |
| 44 | 231 | 231 | 240 | 218 | -22 | 0.94 | 231 | 0 | 100% |
| 45 | 162 | 162 | 240 | 239 | -1 | 1.48 | 162 | 0 | 100% |

- **Lệch (chênh ≠ 0): 45/46 tập** — T01 (-5), T02 (-3), T03 (-3), T04 (-4), T05 (-3), T06 (+3), T07 (+3), T08 (+3), T09 (+3), T10 (+3), T11 (+3), T12 (+3), T13 (+3), T14 (+3), T15 (+3), T16 (+3), T17 (+3), T18 (+3), T19 (+3), T20 (+3), T21 (+3), T22 (+3), T23 (+3), T24 (+3), T25 (+3), T26 (+3), T27 (+3), T28 (+3), T29 (+3), T30 (+3), T31 (+3), T32 (+3), T33 (+3), T34 (+3), T35 (+3), T36 (+3), T37 (+3), T38 (+3), T39 (+3), T40 (+6), T41 (+16), T42 (+10), T43 (+3), T44 (-22), T45 (-1).
- *Lưu ý:* "Số câu phủ" do `validate.py` đếm theo mã job, có thể khác cách đếm của `parse_lines()`; chênh ≠ 0 là dấu hiệu cần chạy `py -3 .work/map_shot_anh.py --check XX` để xác nhận, chưa phải kết luận lỗi.


---

## BẢNG TỔNG HỢP 05/12/2026 — số tập · số câu · số job · số ảnh

*1 job = 1 ảnh cần sinh. Số câu = đo lại 05/12; số job = bảng job 03/12, đã loại dòng Tập 40 bị lặp (báo cáo cũ ghi 6,855 là tính cả dòng lặp; đúng là **6,680**).*

| Nhóm | Số tập | Số câu | Số job | Số ảnh | Câu/ảnh | Đã sinh | Còn thiếu |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tập 01–05 | 5 | 1,109 | 864 | 864 | 1.28 | 817 | 47 |
| Tập 06–28 | 23 | 5,634 | 2,795 | 2,795 | 2.02 | 0 | 2795 |
| Tập 29–34 | 6 | 1,474 | 1,050 | 1,050 | 1.40 | 0 | 1050 |
| Tập 35–45 | 11 | 2,570 | 1,795 | 1,795 | 1.43 | 701 | 1094 |
| Chuyên đề | 1 | 240 | 176 | 176 | 1.36 | 0 | 176 |
| **Tổng** | **46** (45 tập + 1 chuyên đề) | **11,027** | **6,680** | **6,680** | **1.65** | **1518** | **5162** |



---

## CẬP NHẬT 05/12/2026 — ẢNH ĐÃ SINH: Tập 01 (Tâm lý học tội phạm)

*Sinh bằng Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell` (pool account, tự chuyển khi 429), prompt gốc `02_SAN_XUAT/TamLyHocToiPham/Tap01/bg_jobs_tlhtp_tap01.json`, ảnh 2112x1188 + chỉnh màu noir; script `.work/gen_images_cloudflare_tlhtp_tap01.py`, log `.work/_logs/tlhtp_tap01_gen.log`. Đã ghi `provenance.json`.*

- **Kết quả: 126/177 ảnh đã sinh** · 51 ảnh chưa sinh (hết quota neurons của toàn bộ pool Cloudflare trong ngày).
- **Chưa soi mắt** (H2/H19/H20) trừ 3 ảnh đầu; **chưa chạy** `qc_bg_mapping.py` / `map_shot_anh.py --check`.
- Chạy tiếp khi quota reset: `py -3 .work/gen_images_cloudflare_tlhtp_tap01.py --set long` (bỏ qua ảnh đã có).

| Hồi | Job | Đã sinh | Chưa sinh |
|---|---:|---:|---:|
| 1 | 17 | 17 | 0 |
| 2 | 32 | 32 | 0 |
| 3 | 60 | 60 | 0 |
| 4 | 35 | 17 | 18 |
| 5 | 33 | 0 | 33 |
| **Tổng** | **177** | **126** | **51** |

### Danh sách ảnh đã sinh

1. `tl01_a1_01a_interrogation_room_doorway` — shot 1-001, câu 1.01#1
2. `tl01_a1_01b_suspect_crying_at_steel_table` — shot 1-002, câu 1.01#2
3. `tl01_a1_02_camera_lens_false_victim` — shot 1-003, câu 1.01#3,1.01#4
4. `tl01_a1_03_trembling_hands_absolute_belief` — shot 1-004, câu 1.01#5,1.01#6
5. `tl01_a1_04_inverted_moral_compass` — shot 1-005, câu 1.01#7,1.01#8
6. `tl01_a1_05a_defensive_hands_raised_in_alley` — shot 1-006, câu 1.01#9
7. `tl01_a1_05b_broken_balance_victim_and_predator` — shot 1-007, câu 1.01#10
8. `tl01_a1_06_mind_theater_stage` — shot 1-008, câu 1.01#11,1.01#12
9. `tl01_a1_07_ancient_survival_brain_box` — shot 1-009, câu 1.01#13,1.01#14
10. `tl01_a1_08_shattered_mirror_projection` — shot 1-010, câu 1.01#15,1.01#16
11. `tl01_a1_09_vintage_film_projector_beam` — shot 1-011, câu 1.01#17,1.01#18
12. `tl01_a1_10a_apartment_windows_night_arguments` — shot 1-012, câu 1.01#19
13. `tl01_a1_10b_shattering_glass_wall_extreme` — shot 1-013, câu 1.01#20
14. `tl01_a1_11a_office_corridor_stalker_shadow` — shot 1-014, câu 1.01#21
15. `tl01_a1_11b_forensic_timeline_desk_overview` — shot 1-015, câu 1.01#22
16. `tl01_a1_12a_courthouse_pillars_dusk_fog` — shot 1-016, câu 1.01#23
17. `tl01_a1_12b_city_street_vox_pop_transition` — shot 1-017, câu 1.01#24
18. `tl01_a2_01_street_interview_mic_dusk` — shot 2-018, câu 2.01#1,2.01#2
19. `tl01_a2_02a_rainy_crosswalk_commuters` — shot 2-019, câu 2.01#3,2.01#4
20. `tl01_a2_02b_sidewalk_cafe_listening` — shot 2-020, câu 2.01#5,2.01#6
21. `tl01_a2_03a_n1_cinema_marquee_glow` — shot 2-021, câu 2.02#1,2.02#2
22. `tl01_a2_03b_n1_thoughtful_pause_streetlamp` — shot 2-022, câu 2.02#3
23. `tl01_a2_04_n1_jealous_partner_doorway` — shot 2-023, câu 2.02#4,2.02#5
24. `tl01_a2_05_n1_late_night_clock_interrogation` — shot 2-024, câu 2.02#6,2.02#7
25. `tl01_a2_06_n1_glowing_phone_screen_table` — shot 2-025, câu 2.02#8,2.02#9
26. `tl01_a2_07a_n1_rainy_window_self_blame` — shot 2-026, câu 2.02#10
27. `tl01_a2_07b_n1_sudden_discovery_door_ajar` — shot 2-027, câu 2.02#11
28. `tl01_a2_08_n1_hidden_infidelity_three_shadows` — shot 2-028, câu 2.02#12,2.02#13
29. `tl01_a2_09_n1_shock_realization_cracked_glass` — shot 2-029, câu 2.02#14,2.02#15
30. `tl01_a2_10a_n2_quiet_cafe_man_silhouette` — shot 2-030, câu 2.03#1,2.03#2
31. `tl01_a2_10b_n2_heavy_pause_coffee_cup` — shot 2-031, câu 2.03#3
32. `tl01_a2_11a_n2_cluttered_desk_bills_night` — shot 2-032, câu 2.03#4,2.03#5
33. `tl01_a2_11b_n2_empty_wallet_dark_desk` — shot 2-033, câu 2.03#6
34. `tl01_a2_12_n2_silent_pride_heavy_door` — shot 2-034, câu 2.03#7,2.03#8
35. `tl01_a2_13_n2_dinner_table_tension_sigh` — shot 2-035, câu 2.03#9,2.03#10
36. `tl01_a2_14a_n2_exhausted_wife_kitchen_sink` — shot 2-036, câu 2.03#11
37. `tl01_a2_14b_n2_quiet_living_room_realization` — shot 2-037, câu 2.03#12
38. `tl01_a2_15_n2_fear_of_own_reflection` — shot 2-038, câu 2.03#13,2.03#14
39. `tl01_a2_16_n3_young_student_campus_dusk` — shot 2-039, câu 2.04#1,2.04#2
40. `tl01_a2_17_n3_bright_classmate_classroom_light` — shot 2-040, câu 2.04#3,2.04#4
41. `tl01_a2_18_n3_whispering_clique_isolation` — shot 2-041, câu 2.04#5,2.04#6
42. `tl01_a2_19_n3_grown_up_reflection_staircase` — shot 2-042, câu 2.04#7,2.04#8
43. `tl01_a2_20a_n3_envy_shadow_school_lockers` — shot 2-043, câu 2.04#9,2.04#10
44. `tl01_a2_20b_n3_crumpled_paper_mask_floor` — shot 2-044, câu 2.04#11
45. `tl01_a2_21_three_stories_urban_panorama` — shot 2-045, câu 2.05#1,2.05#2
46. `tl01_a2_22a_city_crowd_blind_steps` — shot 2-046, câu 2.05#3
47. `tl01_a2_22b_distorted_mirror_wet_sidewalk` — shot 2-047, câu 2.05#4
48. `tl01_a2_23a_brain_shadow_chalkboard_room` — shot 2-048, câu 2.05#5,2.05#6
49. `tl01_a2_23b_opening_psychology_chamber_door` — shot 2-049, câu 2.05#7
50. `tl01_a3_01a_century_old_bookshelves_shadow` — shot 3-050, câu 3.01#1
51. `tl01_a3_01b_vienna_psychoanalysis_armchair` — shot 3-051, câu 3.01#2
52. `tl01_a3_02a_1936_manuscript_and_spectacles` — shot 3-052, câu 3.01#3
53. `tl01_a3_02b_shield_of_ego_light_beam` — shot 3-053, câu 3.01#4
54. `tl01_a3_03_hate_reversal_two_silhouettes` — shot 3-054, câu 3.01#5,3.01#6
55. `tl01_a3_04a_intact_white_plaster_bust` — shot 3-055, câu 3.01#7
56. `tl01_a3_04b_cracking_plaster_bust_crisis` — shot 3-056, câu 3.01#8
57. `tl01_a3_05_externalizing_dark_emotion` — shot 3-057, câu 3.01#9,3.01#10
58. `tl01_a3_06a_empty_lecture_hall_debate` — shot 3-058, câu 3.01#11
59. `tl01_a3_06b_research_microscope_and_files` — shot 3-059, câu 3.01#12
60. `tl01_a3_07a_cognitive_lab_one_way_mirror` — shot 3-060, câu 3.01#13
61. `tl01_a3_07b_stacked_empirical_journals` — shot 3-061, câu 3.01#14
62. `tl01_a3_08_thought_suppression_locked_box` — shot 3-062, câu 3.01#15,3.01#16
63. `tl01_a3_09_hyper_accessible_mind_lens` — shot 3-063, câu 3.01#17,3.01#18
64. `tl01_a3_10_everyday_projection_split_frame` — shot 3-064, câu 3.01#19,3.01#20
65. `tl01_a3_11_forensic_psychiatry_dark_corridor` — shot 3-065, câu 3.01#21,3.01#22
66. `tl01_a3_12a_forensic_expert_desk_map` — shot 3-066, câu 3.01#23
67. `tl01_a3_12b_fractured_reality_glass_wall` — shot 3-067, câu 3.01#24
68. `tl01_a3_13a_isolated_person_distant_view` — shot 3-068, câu 3.01#25
69. `tl01_a3_13b_blank_screen_projected_shadows` — shot 3-069, câu 3.01#26
70. `tl01_a3_14_distorted_predator_hostility` — shot 3-070, câu 3.01#27,3.01#28
71. `tl01_a3_15a_distorted_reflection_glass_door` — shot 3-071, câu 3.01#29
72. `tl01_a3_15b_shadow_holding_inverted_shield` — shot 3-072, câu 3.01#30
73. `tl01_a3_16a_lab_to_real_street_transition` — shot 3-073, câu 3.02#1
74. `tl01_a3_16b_opening_weathered_manila_dossier` — shot 3-074, câu 3.02#2
75. `tl01_a3_17_sunnyvale_california_1984_skyline` — shot 3-075, câu 3.03#1,3.03#2
76. `tl01_a3_18a_esl_sunnyvale_building_mist` — shot 3-076, câu 3.03#3
77. `tl01_a3_18b_technician_workstation_1984` — shot 3-077, câu 3.03#4
78. `tl01_a3_19_office_cubicles_first_encounter` — shot 3-078, câu 3.03#5,3.03#6
79. `tl01_a3_20a_polite_rejection_corridor` — shot 3-079, câu 3.03#7,3.03#8
80. `tl01_a3_20b_four_year_shadow_clock` — shot 3-080, câu 3.03#9
81. `tl01_a3_21_unwanted_notes_and_gifts_desk` — shot 3-081, câu 3.03#10,3.03#11
82. `tl01_a3_22_ringing_telephone_dark_apartment` — shot 3-082, câu 3.03#12,3.03#13
83. `tl01_a3_23a_parked_sedan_under_trees` — shot 3-083, câu 3.03#14
84. `tl01_a3_23b_lit_apartment_window_watched` — shot 3-084, câu 3.03#15
85. `tl01_a3_24a_peering_through_venetian_blinds` — shot 3-085, câu 3.03#16
86. `tl01_a3_24b_tangled_obsession_dark_wall` — shot 3-086, câu 3.03#17
87. `tl01_a3_25a_hr_conference_room_termination` — shot 3-087, câu 3.03#18
88. `tl01_a3_25b_walking_out_parking_lot_anger` — shot 3-088, câu 3.03#19
89. `tl01_a3_26a_moving_boxes_new_apartment` — shot 3-089, câu 3.03#20
90. `tl01_a3_26b_mailbox_stuffed_envelopes` — shot 3-090, câu 3.03#21
91. `tl01_a3_27a_vintage_typewriter_night_desk` — shot 3-091, câu 3.03#22
92. `tl01_a3_27b_threatening_letter_shadow_hand` — shot 3-092, câu 3.03#23
93. `tl01_a3_28a_courthouse_steps_female_silhouette` — shot 3-093, câu 3.03#24
94. `tl01_a3_28b_court_stamp_temporary_order` — shot 3-094, câu 3.03#25
95. `tl01_a3_29_pressure_cooker_eve_of_hearing` — shot 3-095, câu 3.03#26,3.03#27
96. `tl01_a3_30a_rented_motorhome_cloudy_lot` — shot 3-096, câu 3.03#28
97. `tl01_a3_30b_locked_glass_entrance_tension` — shot 3-097, câu 3.03#29
98. `tl01_a3_31a_shattered_lobby_glass_strobe` — shot 3-098, câu 3.03#30
99. `tl01_a3_31b_seven_empty_office_chairs` — shot 3-099, câu 3.03#31
100. `tl01_a3_32a_police_perimeter_night_fog` — shot 3-100, câu 3.03#32
101. `tl01_a3_32b_negotiator_phone_dark_van` — shot 3-101, câu 3.03#33
102. `tl01_a3_33a_cassette_recorder_reels_turning` — shot 3-102, câu 3.03#34
103. `tl01_a3_33b_rigid_suspect_no_remorse` — shot 3-103, câu 3.03#35
104. `tl01_a3_34a_projected_blame_on_empty_building` — shot 3-104, câu 3.03#36
105. `tl01_a3_34b_gavel_and_blank_order_bench` — shot 3-105, câu 3.03#37,3.03#38
106. `tl01_a3_35a_1991_courtroom_defense_table` — shot 3-106, câu 3.03#39
107. `tl01_a3_35b_jury_box_silhouettes_verdict` — shot 3-107, câu 3.03#40
108. `tl01_a3_36a_empty_law_book_loophole` — shot 3-108, câu 3.03#41
109. `tl01_a3_36b_california_capitol_dawn_1990` — shot 3-109, câu 3.03#42
110. `tl01_a4_01a_clean_corporate_desk_shadow` — shot 4-110, câu 4.01#1
111. `tl01_a4_01b_downward_road_in_fog` — shot 4-111, câu 4.01#2
112. `tl01_a4_02a_spark_and_cracked_glass` — shot 4-112, câu 4.01#3
113. `tl01_a4_02b_narrow_bridge_over_foggy_abyss` — shot 4-113, câu 4.01#4,4.01#5
114. `tl01_a4_03_childhood_harsh_judgment_shadow` — shot 4-114, câu 4.02#1,4.02#2
115. `tl01_a4_04a_closed_bedroom_door_sliver_light` — shot 4-115, câu 4.02#3,4.02#4
116. `tl01_a4_04b_pushing_shadow_away_reflex` — shot 4-116, câu 4.02#5
117. `tl01_a4_05_fragile_narcissistic_glass_crown` — shot 4-117, câu 4.02#6,4.02#7
118. `tl01_a4_06_rejection_crack_in_perfect_image` — shot 4-118, câu 4.02#8,4.02#9
119. `tl01_a4_07a_fountain_pen_dark_paper` — shot 4-119, câu 4.02#10
120. `tl01_a4_07b_puppet_strings_in_shadow` — shot 4-120, câu 4.02#11
121. `tl01_a4_08_compartmentalization_two_rooms` — shot 4-121, câu 4.02#12,4.02#13
122. `tl01_a4_09a_suburban_walk_jagged_shadow` — shot 4-122, câu 4.02#14
123. `tl01_a4_09b_closed_curtains_dark_room_fantasy` — shot 4-123, câu 4.02#15
124. `tl01_a4_10_confirmation_bias_web_of_strings` — shot 4-124, câu 4.02#16,4.02#17
125. `tl01_a4_11a_foggy_city_plaza_silhouettes` — shot 4-125, câu 4.02#18
126. `tl01_a4_11b_dimming_lantern_awareness` — shot 4-126, câu 4.02#19

### Danh sách ảnh chưa sinh (chờ quota)

1. `tl01_a4_12a_office_cubicle_hostile_glare` — shot 4-127, câu 4.02#20
2. `tl01_a4_12b_back_to_back_family_argument` — shot 4-128, câu 4.02#21
3. `tl01_a4_13a_smartphone_blue_glow_bedroom` — shot 4-129, câu 4.02#22
4. `tl01_a4_13b_invisible_fingerprints_on_glass` — shot 4-130, câu 4.02#23
5. `tl01_a4_14a_first_step_onto_dark_path` — shot 4-131, câu 4.02#24
6. `tl01_a4_14b_pausing_before_conscience_mirror` — shot 4-132, câu 4.02#25
7. `tl01_a4_15_detective_escalation_staircase` — shot 4-133, câu 4.03#1,4.03#2
8. `tl01_a4_16a_quiet_morning_bedroom_window` — shot 4-134, câu 4.03#3
9. `tl01_a4_16b_tiny_cracks_on_clean_wall` — shot 4-135, câu 4.03#4
10. `tl01_a4_17a_folded_notes_office_hallway` — shot 4-136, câu 4.03#5
11. `tl01_a4_17b_closed_door_boundary_tension` — shot 4-137, câu 4.03#6
12. `tl01_a4_18a_legal_order_on_dark_table` — shot 4-138, câu 4.03#7
13. `tl01_a4_18b_clenched_fist_breaking_point` — shot 4-139, câu 4.03#8
14. `tl01_a4_19_social_blindspot_busy_street` — shot 4-140, câu 4.03#9,4.03#10
15. `tl01_a4_20a_neat_suit_jagged_shadow` — shot 4-141, câu 4.03#11
16. `tl01_a4_20b_unseen_danger_blindfold_statue` — shot 4-142, câu 4.03#12
17. `tl01_a4_21a_black_ink_drop_in_clear_glass` — shot 4-143, câu 4.03#13
18. `tl01_a4_21b_ink_clouded_water_darkness` — shot 4-144, câu 4.03#14
19. `tl01_a5_01_carl_jung_quiet_study_lake` — shot 5-145, câu 5.01#1,5.01#2
20. `tl01_a5_02a_mirror_lake_early_dawn` — shot 5-146, câu 5.01#3
21. `tl01_a5_02b_ripples_on_calm_water` — shot 5-147, câu 5.01#4
22. `tl01_a5_03a_silhouette_at_sunrise_window` — shot 5-148, câu 5.01#5
23. `tl01_a5_03b_stepping_past_shattered_glass` — shot 5-149, câu 5.01#6
24. `tl01_a5_04_tools_for_self_awareness` — shot 5-150, câu 5.01#7
25. `tl01_a5_05_three_second_pause_clock` — shot 5-151, câu 5.02#1,5.02#2
26. `tl01_a5_06a_open_window_morning_breeze` — shot 5-152, câu 5.02#3
27. `tl01_a5_06b_calm_hands_on_wooden_sill` — shot 5-153, câu 5.02#4
28. `tl01_a5_07_asking_own_responsibility` — shot 5-154, câu 5.02#5,5.02#6
29. `tl01_a5_08a_kintsugi_ceramic_bowl_gold` — shot 5-155, câu 5.02#7
30. `tl01_a5_08b_warm_light_embracing_shadow` — shot 5-156, câu 5.02#8
31. `tl01_a5_09_separating_emotion_from_fact` — shot 5-157, câu 5.02#9,5.02#10
32. `tl01_a5_10a_quiet_morning_table_two_cups` — shot 5-158, câu 5.02#11
33. `tl01_a5_10b_two_chairs_sunlit_dialogue` — shot 5-159, câu 5.02#12,5.02#13
34. `tl01_a5_11_red_flag_reversed_blame` — shot 5-160, câu 5.03#1,5.03#2
35. `tl01_a5_12a_clear_painted_boundary_line` — shot 5-161, câu 5.03#3
36. `tl01_a5_12b_intrusive_shadow_crossing_line` — shot 5-162, câu 5.03#4
37. `tl01_a5_13a_turning_away_from_broken_mirror` — shot 5-163, câu 5.03#5
38. `tl01_a5_13b_closing_door_on_delusion` — shot 5-164, câu 5.03#6
39. `tl01_a5_14a_pulling_open_dark_curtains` — shot 5-165, câu 5.03#7,5.03#8
40. `tl01_a5_14b_breaking_silence_open_corridor` — shot 5-166, câu 5.03#9
41. `tl01_a5_15a_evidence_folders_and_phone` — shot 5-167, câu 5.03#10
42. `tl01_a5_15b_locked_safe_records_protection` — shot 5-168, câu 5.03#11
43. `tl01_a5_16a_stepping_into_warm_plaza` — shot 5-169, câu 5.03#12
44. `tl01_a5_16b_circle_of_supportive_silhouettes` — shot 5-170, câu 5.03#13
45. `tl01_a5_17_legal_boundary_walking_away_safe` — shot 5-171, câu 5.03#14
46. `tl01_a5_18a_upright_silhouette_clear_mirror` — shot 5-172, câu 5.04#1
47. `tl01_a5_18b_hand_on_compass_self_mastery` — shot 5-173, câu 5.04#2
48. `tl01_a5_19_master_of_own_mind_dawn` — shot 5-174, câu 5.04#3,5.04#4
49. `tl01_a5_20a_closing_dossier_warm_lamp` — shot 5-175, câu 5.04#5
50. `tl01_a5_20b_quiet_city_evening_amber_glow` — shot 5-176, câu 5.04#6,5.04#7
51. `tl01_a5_21_next_episode_rationalization_teaser` — shot 5-177, câu 5.04#8,5.04#9


*Cập nhật 07/12/2026: Tập 01 177/177; Tập 02 171/171; Tập 03 187/187; Tập 04 167/167 (0 lỗi); Tập 05 115/162 — còn 47 ảnh (từ `tl05_a4_05_meek_employee_bowing_office_a` trở đi) do hết quota Cloudflare, chạy tiếp: `py -3 .work/gen_images_cloudflare_tlhtp.py --set long --ep 05`. Chưa soi mắt 100 % / chưa chạy `map_shot_anh.py --check`.*
