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

## Dọn đĩa (28/12/2026, người dùng duyệt xoá vĩnh viễn)
- Đã xoá stems, bản đọc từng câu và output thô, `.wav` master. Còn `.mp3` + `.srt` (VI/EN/JA).
- Sửa câu hoặc trộn lại: phải sinh giọng từ đầu. Dựng video: dùng `.mp3`, chạy `make_pseudo_stems.py` rồi `qc_wave_gate.py`.
- 28/12/2026: người dùng báo đã làm video và cho xoá nốt `.mp3`, clip nghe duyệt, `.zip`. Dự án không còn audio của tập này; ghi chú "còn .mp3" ở trên hết hiệu lực.
