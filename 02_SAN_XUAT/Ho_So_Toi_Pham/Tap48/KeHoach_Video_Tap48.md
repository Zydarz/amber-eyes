# HỒ SƠ SẢN XUẤT TẬP 48 · "DAVID BAIN" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap48/kichban_tap48_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap48/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 48: Hồ Sơ David Bain — Giai Điệu Buổi Bình Minh Đẫm Máu & Cuộc Chiến Pháp Đình Lịch Sử |
| **Đề tài** | 5 thành viên gia đình Bain tại Dunedin, New Zealand bị sát hại sáng sớm năm 1994 |
| **Trọng tâm tâm lý (K10)** | Hiện trường nội bộ gia đình, Chứng mất trí nhớ phân ly (Dissociative Amnesia). |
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

- [x] Kịch bản Tiếng Việt 240 câu chuẩn A2 & K10 (`01_KICH_BAN/Ho_So_Toi_Pham/Tap48/kichban_tap48_19112026.md`)
- [x] Báo cáo nghiên cứu tâm lý & đối chiếu tư pháp (`01_KICH_BAN/Ho_So_Toi_Pham/Tap48/NghienCuu_TamLy_BoSung_KichBan_Tap48.md`)
- [x] Báo cáo review chính tả, ngôn từ và kiểm định tư pháp (`01_KICH_BAN/Ho_So_Toi_Pham/Tap48/REVIEW_kichban_tap48.md`)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap48_EN/) — 240 câu, khớp 1-1 với bản VN
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap48_JA/) — 240 câu, khớp 1-1 với bản VN
- [ ] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap48_KO/)
- [x] Tách câu (`parse_kichban.py`) — 240 câu / 31 elements × 3 ngôn ngữ · `qc_script_vs_kichban.py 48` ĐẠT (21/12/2026)
- [x] Diễn xuất (`make_acting_tap48.py`) — 240/240 câu × 3 ngôn ngữ · `qc_pause_gate.py --pre` ĐẠT cả 3 ngôn ngữ (100% câu có `_pause_after`, 0 mã lạ)
- [x] Sinh audio Higgs Mac (`run_audio_qc.py --ep 48`, tuần tự VI→EN→JA + RAM watchdog `.work/_ram_watchdog_t48.py`) — **hoàn tất 22/12/2026**: VI 1983,45 s · EN 1817,97 s · JA 2133,57 s (ffprobe) · −16,2 LUFS · TP −1,7 dBFS cả 3 · cổng hậu kiểm ĐẠT cả 3 ngôn ngữ (A13 `qc_pause_gate`: trung vị nghỉ 0,75/0,65/0,65 s, 0% <0,4 s · A14 `qc_voice_gap`: 0 mất giọng, 0 câm trong câu · A17 `qc_intro_gate`: 5/5 mục · H24 `qc_wave_gate`: mọi vai ĐẠT). **Còn lỗi cứng chờ người quyết:** VI 1 (`1.04#6` M3b 69%) + 19 CER>15% · EN 28 (đa số cắt đầu offset 2–4) + 10 CER>2% · JA 16 (gồm `3.02#8` đọc thừa đuôi) + 1 UNKNOWN + 11 CER>15% — chi tiết: `.work/logs/run_audio_qc_<TAG>_ketqua.md`, danh sách nghe: `Tap48*/xuat_ban/CanNghe_Tap48*_higgs.md`. **G9 (đo F0 trung vị từng vai):** VI mọi cặp liền kề ≥5,4 nửa cung ĐẠT · EN cặp N1→C chỉ 1,98 nửa cung · JA cặp H→D 2,40 và N1→C 1,71 nửa cung — hạn chế đã ghi nhận (G14c), giọng mẫu không đổi. VI UTMOS TB 2,61 (<3,0 cảnh báo) · EN 3,46 · JA 3,19. **Vận hành:** lượt 1–2 chết vì swap nền của máy phình ~36 GB (VS Code tích lũy trang swap nhiều ngày) — đã giải phóng bằng cách quit VS Code (đĩa trống 5,6→40 GiB), watchdog bản 2 đo theo mức tăng swap + tự khởi chạy lại driver; bài học này nên ghi vào tiêu chuẩn khi có dịp.

> **Ghi chú vận hành audio (21/12/2026):** (1) Tập 48 chưa có mục trong `edition.py` — đã thêm mục `"48"` theo khuôn Tập 47 (bed theo cue `[BGM]` đầu mỗi hồi; `n_element` = 1.05/2.06/4.05 đều là **N1** vì bảng phân vai kịch bản chỉ có 1 vai NGƯỜI BÌNH THƯỜNG — giọng mẫu giữ nguyên của kênh, không đổi giọng). (2) Thư mục `.work/kaggle_higgs/dataset_voxcpm2_en|ja` đã bị dọn mất trước đó — đã khôi phục từ nguồn trong `provenance.json` (EN: H/D/C từ `voice_ref_voxcpm2_en2/*_vnctrl|enctrl_t01`, N1 từ `W6_LOW_vnctrl_t01`, N2 từ `W5_HIGH_enctrl_t01`; JA: H từ `ja2/H_vnctrl_ja_t02`, D/C/N1 từ `ja3/*_t01|t03|t04`, N2 từ `ja2/W5_HIGH_vnctrl_ja_t02`). (3) `sfx_tap48.json` lập theo khuôn Tập 47 với khoảng hồi theo `script_tap48.json`.
- [x] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`) — đều ĐẠT cả 3 ngôn ngữ (xem dòng Sinh audio ở trên); còn bước nghe duyệt của người dùng trước khi dựng hình
- [x] Bảng shot hình ảnh (`map_shot_anh.py --shots 48`, H28) — `--check` ĐẠT, 135 shot + thẻ kết; `qc_bg_usage` + `qc_wave_gate` ĐẠT (23/12/2026)
- [x] Render video (`build_video3.py`) VI/EN/JA 23/12/2026: 1983,43 / 1817,97 / 2133,57 s · −16,0 LUFS · TP −1,8 / −1,6 / −1,9 dBFS · giải mã 0 lỗi
- [ ] Đóng gói xuất bản (`package.py --mux`)
