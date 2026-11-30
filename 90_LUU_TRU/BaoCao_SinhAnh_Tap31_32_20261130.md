# BÁO CÁO ẢNH NỀN TẬP 31 + TẬP 32 — 30/11/2026 (Cloudflare FLUX)

## 1. Kết quả cuối cùng

| Tập | Shot | Ảnh có file | Cổng H28 | Ghi chú |
|---|---:|---:|---|---|
| 31 | 170 | **170/170** | ĐẠT | Kịch bản đã thêm 8 câu thoại ở hồi 2 — đã bổ sung ảnh |
| 32 | 143 | **143/143** | ĐẠT | Hoàn tất từ lượt 28/11 + 30/11 |
| **Tổng** | **313** | **313/313 (100%)** | **ĐẠT** | 0 lỗi mapping, 0 lặp ảnh, 0 ảnh thiếu file |

Lệnh sinh: `py -3 .work/gen_images_cf_tap3739.py 31 32` · Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell`,
steps=4, out 2112×1188 PNG, hậu kỳ Deep Noir H21/H25/H26 (crop 16:9 + Lanczos, bão hoà ×0,65, tương phản ×1,15,
vignette 4 góc, hạt phim 35 mm).

## 2. Kịch bản Tập 31 đã thay đổi — đọc và bổ sung

Kịch bản mới `01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026.md` (cập nhật 27/11 22:22)
giờ có **242 câu**, element `2.05` dài **16 câu** (cũ 8 câu).

### 2.1. 8 câu mới (2.05#9 → #16) — trước khi bổ sung CHƯA có ảnh

| Câu | Nội dung | Ảnh đã gán |
|---|---|---|
| #9 | Hiệu ứng buồng vang của hội nhóm ẩn danh; ngoài đời thực gia đình/xã hội lập tức phản bác | `t31_a2_09_echo_chamber_dark_room` (dựng lại vai trò) |
| #10 | Trong buồng vang kín đáo của mạng xã hội, ý nghĩ lệch lạc được cổ súy và bình thường hóa | `t31_a2_09_echo_chamber_dark_room` |
| #11 | Hiện tượng khớp khóa bệnh lý giữa hai tâm trí lệch lạc | `t31_a2_10c_pathological_lock_and_key` |
| #12 | Hàng loạt người dừng lại vì ranh giới đạo đức và nỗi sợ pháp luật còn nguyên vẹn | `t31_a2_07b_rejected_messages_dark_screen` |
| #13 | Chỉ khi lời đề nghị chạm đúng vào Đoàn Văn Sáng thì hai nửa lệch lạc mới khớp như ổ khóa và chìa khóa | `t31_a2_07b_rejected_messages_dark_screen` |
| #14 | Kẻ gây án tự huyễn rằng mình chỉ đáp ứng một yêu cầu có sẵn để triệt tiêu cảm giác tội lỗi | `t31_a2_10d_moral_neutralization_self_deception` **(ảnh MỚI)** |
| #15 | Sinh mạng con người là bất khả xâm phạm, không thể đem ra thỏa thuận | `t31_a2_10e_inviolable_life_no_bargain` **(ảnh MỚI)** |
| #16 | Sự đồng thuận của nạn nhân không bao giờ hợp pháp hóa hành vi tước đoạt mạng sống | `t31_a2_10e_inviolable_life_no_bargain` |

### 2.2. Việc đã làm

1. **Gán metadata cho 3 ảnh phiên trước thêm vào** — `a2_07b`, `a2_08b`, `a2_10c` chỉ có `name` + `prompt`,
   thiếu `act` / `sentences` / `desc` ⇒ mapping không gắn được câu nào ⇒ mapping báo "3 ảnh không shot nào dùng"
   và 8 câu mới bị dồn vào ảnh trước (một shot dài **95 s**).
2. **Sửa phân bổ ảnh cho element 2.05** theo các đoạn câu liên tiếp, đúng ngữ nghĩa:
   `a2_07`(#1-2) · `a2_08`(#3-4) · `a2_08b`(#5-6) · `a2_10`(#7) · `a2_10b`(#8) ·
   `a2_09`(#9-10) · `a2_10c`(#11) · `a2_07b`(#12-13) · `a2_10d`(#14) · `a2_10e`(#15-16).
3. **Thêm 2 ảnh mới** (2 job, prompt viết theo chuẩn chống chữ T37-39):
   - `t31_a2_10d_moral_neutralization_self_deception` — bóng người áo khoác trắng trơn, tay rỗng đưa ra,
     đầu là khối bầu dục trơn không nét mặt (tự huyễn, triệt tiêu tội lỗi).
   - `t31_a2_10e_inviolable_life_no_bargain` — bàn tay trần trên mặt đá lạnh, đường sáng trắng sắc chia hai bên
     sáng/tối (ranh giới bất khả xâm phạm, không thể thỏa thuận).
4. **Viết lại prompt `a2_07b`**: bỏ "smartphone screens" (màn hình là cơ hội vẽ chữ) → hàng bóng người giơ
   tay từ chối, một bóng tách ra phía trước. **Xoá file cũ và sinh lại.**
5. **Đổi tên 2 job mới** từ `a2_11`/`a2_12` → `a2_10d`/`a2_10e`: tiền tố `a2_11`/`a2_12` đã thuộc nhóm
   element 2.07 (`a2_11_calendar_pages_2020_to_2025`, `a2_12_escalation_spiral_staircase`) — tránh trùng.

### 2.3. Lỗi phát hiện & sửa trong lúc làm

| Lỗi | Cách phát hiện | Xử lý |
|---|---|---|
| 3 job thiếu metadata ⇒ 8 câu không có ảnh, 1 shot dài 95 s | `map_shot_anh.py` + script rà phủ câu | Gán metadata, phân bổ lại |
| **LẶP ẢNH** `a2_10c` ở 2 shot rời nhau (2-049, 2-051) — vi phạm H28 | `map_shot_anh.py` báo "LẶP ẢNH" | Gán lại `#11` (a2_10c) + `#12,#13` (a2_07b) |
| Trùng tiền tố `a2_11`/`a2_12` với nhóm element 2.07 | tự rà tiền tố | Đổi tên → `a2_10d`/`a2_10e` |

## 3. Hồ sơ

- `provenance.json`: gộp 313 dòng (t31: 170, t32: 143) → tổng **7427 dòng**. Mỗi dòng ghi công cụ, prompt,
  ngày, kích thước gốc, điều khoản, trạng thái kiểm thương mại (L7).
- `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/Bang_Shot_Anh_Tap31.md` — 170 shot / 170 ảnh, lỗi mapping 0.
- `02_SAN_XUAT/Ho_So_Toi_Pham/Tap32/Bang_Shot_Anh_Tap32.md` — 143 shot / 143 ảnh, lỗi mapping 0.
- `BaoCao_Anh_Tap31_20261130.md` · `BaoCao_Anh_Tap32_20261130.md` — báo cáo chi tiết từng ảnh theo hồi.
- Backup `bg_jobs_tap31.json` trước khi vá: `.work/_cu_20261130/`.

## 4. Cổng kiểm đã chạy

```
py -3 .work/map_shot_anh.py --check 31 32
Tập 31: ĐẠT · 170 shot · lỗi mapping 0 · bảng cũ/lệch không · ảnh thiếu file 0
Tập 32: ĐẠT · 143 shot · lỗi mapping 0 · bảng cũ/lệch không · ảnh thiếu file 0
EXIT=0
```

Rà phủ câu t31: **242/242 câu có ảnh**, 0 job thiếu metadata, 0 câu bị nhiều ảnh, 0 job không gắc được câu nào.

## 5. Việc còn lại của người dùng

1. **QC hình ảnh** (AI được yêu cầu bỏ QC đúng/sai): soi 313 ảnh trong `assets/bg/`.
   Ưu tiên soi trước nhóm element 2.05 của T31 (10 ảnh vừa gán lại, gồm 2 ảnh mới) và nhóm T32 đã viết lại prompt.
2. Media không commit vào git theo luật L10.
