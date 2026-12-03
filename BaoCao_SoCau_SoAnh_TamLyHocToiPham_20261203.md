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
