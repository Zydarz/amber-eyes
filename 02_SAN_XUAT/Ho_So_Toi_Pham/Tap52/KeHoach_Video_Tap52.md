# HỒ SƠ SẢN XUẤT TẬP 52 · "GIA ĐÌNH SETAGAYA" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap52/kichban_tap52_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap52/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 52: Hồ Sơ Gia Đình Setagaya — Bí Ẩn Đêm Giao Thừa & Hành Vi Kỳ Dị Của Kẻ Xâm Nhập |
| **Đề tài** | 4 thành viên gia đình Miyazawa bị sát hại tại Tokyo đêm 30/12/2000 |
| **Trọng tâm tâm lý (K10)** | Hành vi lưu trú tại hiện trường (Resident Behavior), Đóng băng cảm xúc, Kỳ án bế tắc. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap52/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap52_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap52_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap52_KO/)
- [x] Tách câu: 217 câu mỗi bản VI/EN/JA
- [x] Diễn xuất & sinh audio TTS (Higgs v3 trên Mac, `generate_higgs_prod_t52.py`)
- [ ] QC âm thanh: cổng master ĐẠT cả 3 bản; còn 10 câu VI + 6 câu JA chờ nghe, G9 JA trượt (`nghe_duyet/DANH_SACH_NGHE.md`)
- [x] Bảng shot hình ảnh (`map_shot_anh.py --shots`)
- [x] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

## B4. Nhật ký dựng video 3 ngôn ngữ (25/12/2026)

| Bản | File `xuat_ban/*_master.mp4` | Hình / timeline (s) | LUFS | True peak (dBFS) | Lỗi giải mã |
|---|---|---|---:|---:|---:|
| VI | `Tap52_master.mp4` (851 MB) | 2145,87 / 2145,90 | −16,0 | −2,0 | 0 |
| EN | `Tap52_EN_master.mp4` (760 MB) | 1918,40 / 1918,43 | −16,1 | −3,7 | 0 |
| JA | `Tap52_JA_master.mp4` (901 MB) | 2270,83 / 2270,85 | −16,1 | −3,6 | 0 |

- 154 shot + thẻ kết, 154 ảnh. Cổng `map_shot_anh --check`, `qc_bg_usage`, `qc_wave_gate` (stem giả), `qc_intro_gate`, `qc_pause_gate` ĐẠT. Mất giọng chỉ kiểm thay thế bằng `qc_master_voice_presence.py`, A14 đầy đủ chưa chạy.
- **Người dùng chốt dựng ngay với ảnh hiện có (25/12/2026).** Hạn chế đã biết: 63 ảnh gánh 2 câu, shot > 15 s: VI 63 · EN 52 · JA 64 (dài nhất 26,5 s, quá mức H10); khoảng 29 ảnh có chữ AI, lộ mặt, khung chia đôi hoặc sai cảnh (danh sách `FIX` trong `.work/_t52_new_shots.py`); 92 ảnh thay/thêm đã đẩy sinh trên Kaggle (kernel `amber-eyes-flux2-t52-a/b`), chưa dùng.
- Phụ đề JA có 56 cue > 6 s bị cắt bớt thời gian hiển thị.
- Còn lại: nghe 19 câu trong `nghe_duyet/`, xem toàn tập.

## Dọn đĩa (28/12/2026, người dùng duyệt xoá vĩnh viễn)
- Đã xoá stems, bản đọc từng câu và output thô, `.wav` master. Còn `.mp3` + `.srt` (VI/EN/JA).
- Sửa câu hoặc trộn lại: phải sinh giọng từ đầu. Dựng video: dùng `.mp3`, chạy `make_pseudo_stems.py` rồi `qc_wave_gate.py`.
- 28/12/2026: người dùng báo đã làm video và cho xoá nốt `.mp3`, clip nghe duyệt, `.zip`. Dự án không còn audio của tập này; ghi chú "còn .mp3" ở trên hết hiệu lực.
