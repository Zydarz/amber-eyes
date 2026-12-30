# HỒ SƠ SẢN XUẤT TẬP 56 · "BỘ BA GARANHUNS" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap56/kichban_tap56_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap56/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 56: Hồ Sơ Bộ Ba Garanhuns — Ảo Tưởng Tẩy Rửa Dân Số & Thảm Kịch Cuồng Giáo Gia Đình |
| **Đề tài** | Giáo phái thanh trừng thu nhỏ gồm 3 người tại Brazil thao túng và sát hại nạn nhân |
| **Trọng tâm tâm lý (K10)** | Loạn thần chia sẻ 3 người (Folie à Trois), Ảo tưởng cứu rỗi dị giáo, Thao túng nội bộ. |
| **Thời lượng dự kiến** | 24:00 – 27:00 (~1.500 giây) |
| **Giọng đọc phân bổ** | Host (Cú) · Điều tra viên (Sói) · Chuyên gia tâm lý (Cáo) · Người trong cuộc (N) |
| **Quy tắc kiểm duyệt** | 100% YouTube Safe theo Tiêu chuẩn V9 (Không mô tả bạo lực ghê rợn, tập trung tâm lý học và hành vi). |

## B2. Kế hoạch sản xuất chi tiết 5 Hồi

* **Hồi 1:** Khởi nguồn vụ việc, tín hiệu cảnh báo ban đầu và sự vào cuộc của cơ quan chức năng.
* **Hồi 2:** Bóc tách vỏ bọc ngụy trang, cuộc sống đời thường và cơ chế phân ngăn tâm trí bệnh lý.
* **Hồi 3:** Cuộc đấu trí trong phòng thẩm vấn, phân tích vi biểu cảm và sự sụp đổ của các lời khai ngụy biện.
* **Hồi 4:** Khoa học hình sự, phân tích dấu vết vi mô, dữ liệu công nghệ và bước ngoặt phá án.
* **Hồi 5:** Bản án nghiêm minh của tòa án và 3 bài học cảnh báo đỏ sinh tồn đắt giá cho cộng đồng.

## B3. Trạng thái các bước kỹ thuật (Checklist)

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap56/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap56_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap56_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap56_KO/)
- [x] Tách câu (`parse_kichban.py`)
- [ ] Diễn xuất & sinh audio TTS (Higgs Mac, 28/12/2026: đã sinh VI/EN/JA; còn lỗi câu VI 6 · JA 10, chờ người quyết)
- [x] QC master 4 cổng (nhịp nghỉ, mất giọng, sóng giọng, nhạc intro) — 3 ngôn ngữ ĐẠT; chưa nghe duyệt
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

## Dựng video 3 bản — 30/12/2026 (3 worker)

**Cổng audio:** T20 timeline = master (VI 1948,91 · EN 1697,64 · JA 2122,72 s) · intro A17 ĐẠT ×3 · nhịp nghỉ A13 ĐẠT ×3 (trung vị 0,75/0,75/0,65 s, 0 % < 0,4 s) · H24 ĐẠT ×3 (stem giả `make_pseudo_stems.py`) · A14 kiểm thay thế: VI/EN ĐẠT, **JA TRƯỢT** — câu `2.05#1` (D) dài 23,8 s, CER 343 %: Higgs đọc ra đoạn văn KHÔNG có trong kịch bản (ảo giác). Câu này cũng làm nền `t56_a2_11…` đứng 32 s (> 30 s H22). **Người dùng chốt 30/12/2026: dựng JA luôn dù có lỗi** ⇒ sinh lại câu này sau thì phải trộn lại master JA + dựng lại hình (H14).
**Ảnh nền:** `qc_bg_mapping` + `map_shot_anh --check` ĐẠT (116 ảnh). Soi mắt 116/116: `t56_a4_26_olinda_courthouse_sunrise_steps` có chữ AI "OUINDA OUDAI" ⇒ xoá bằng vá gương cục bộ (PIL, không AI), bản gốc `.work/_cu/t56_bg_fix_20261230/`. Còn nét giả-chữ không đọc được ở `a1_17` (băng cảnh sát), `a1_20` (biển cửa hàng), `a5_09` (tờ giấy) — để nguyên.
**Shots:** `map_shot_anh.py --shots 56 --endcard t56_a5_16_closing_card_amber_eyes_file_closed` + `_patch_endcard_t56.py` (H33).
**Thành phẩm (đo trên mp4):**
| Bản | Hình / tiếng (s) | LUFS · đỉnh | Giải mã | Thẻ kết | Sóng đổi 3 khung |
|---|---|---|---|---|---|
| VI | 1948,900 / 1948,885 | −16,0 · −1,9 dBFS | 0 lỗi | ✅ | ✅ |
| EN | 1697,633 / 1697,621 | −16,1 · −3,7 dBFS | 0 lỗi | ✅ | ✅ |
| JA | 2122,700 / 2122,688 | −16,0 · −3,7 dBFS | 0 lỗi | ✅ | ✅ |
Log ffmpeg "Broken pipe" lúc kết thúc part là vô hại (Tập 55 cũng có).
