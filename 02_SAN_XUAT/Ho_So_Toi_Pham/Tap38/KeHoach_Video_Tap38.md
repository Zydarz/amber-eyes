# HỒ SƠ SẢN XUẤT TẬP 38 · "NATASCHA KAMPUSCH" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap38/kichban_tap38_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap38/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 38: Hồ Sơ Natascha Kampusch — 3.096 Ngày Dưới Lòng Đất & Ý Chí Sinh Tồn Đánh Bại Thao Túng |
| **Đề tài** | Bé gái 10 tuổi Natascha Kampusch bị bắt cóc ở Vienna ngày 02/03/1998, giam giữ 3.096 ngày dưới hầm ngầm (1989–1990 trong bản mẫu cũ là sai — đã sửa 13/12/2026 theo kịch bản thật) |
| **Trọng tâm tâm lý (K10)** | Sang chấn gắn bó tuổi thơ, chiến lược sinh tồn kép, sụp đổ ảo tưởng toàn năng của kẻ giam giữ. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap38/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap38_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap38_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap38_KO/)
- [x] Tách câu (`parse_kichban.py`) — VI/EN/JA 240 câu (13/12/2026)
- [x] Diễn xuất & sinh audio TTS — VI + EN + JA xong 13/12/2026 (Higgs Mac, 240 câu/ngôn ngữ)
- [x] QC âm thanh, nhịp nghỉ, LUFS — VI/EN/JA đều đạt 4 cổng sau trộn (`qc_pause_gate`, `qc_voice_gap`, `qc_intro_gate`, `qc_wave_gate`); xem `BaoCao_QC_Audio_Higgs_Tap38.md`
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

> ⚠️ **14/12/2026 — LỖI NHẦM TẬP 33/38, DỪNG RENDER:** Tập 33 = Kampusch (đã xong); Tập 38 vụ thật = Aileen Wuornos. `script_tap38*.json` và audio Higgs 13/12 hiện tại là bản sao kịch bản Kampusch của Tập 33 (240 câu), trong khi `.md` (218 câu) + 188 ảnh là Wuornos (đúng vụ 38). Chi tiết + đường làm tiếp: `BaoCao_Loi_NhamTap33_38_20261214.md`. Người dùng chốt: ghi nhận, chưa sinh lại audio/render.
