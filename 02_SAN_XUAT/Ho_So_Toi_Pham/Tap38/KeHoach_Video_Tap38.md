# HỒ SƠ SẢN XUẤT TẬP 38 · "AILEEN WUORNOS" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap38/kichban_tap38_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap38/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 38: Hồ Sơ Aileen Wuornos — Vòng Xoáy Bạo Lực Phòng Vệ & Bi Kịch Gắn Kết Bị Phản Bội |
| **Đề tài** | Nữ sát nhân hàng loạt hạ sát 7 người đàn ông dọc các tuyến quốc lộ Florida (1989-1990) |
| **Trọng tâm tâm lý (K10)** | Rối loạn nhân cách ranh giới (BPD), Sang chấn gắn bó thời thơ ấu, Cơ chế phân tách (Splitting), Tâm lý học về sự phản bội và cơ chế hối hận của đồng phạm (Tyria Moore). |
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
- [x] Tách câu (`parse_kichban.py`) — 14/12/2026: VI 218 · EN 216 · JA 232 câu (23 LOI/ngôn ngữ; số câu EN/JA lệch VI ở một số phần tử — xem mục B4)
- [x] Diễn xuất + SFX (`_make_acting_sfx_t38.py`) — acting/sfx VI/EN/JA 14/12/2026
- [ ] Sinh audio TTS — **CHỜ sinh lại** (audio cũ là của vụ án Kampusch, đã dời vào `.work/_cu/t38_kampusch_old_20261214/`)
- [ ] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`) — chạy lại sau khi sinh audio mới
- [ ] Bảng shot hình ảnh: `map_shot_anh.py --shots 38` (H28; `bg_jobs_tap38.json` 188 job · `qc_bg_mapping.py 38` ĐẠT 14/12/2026)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

## B4. Ghi chú đổi vụ án (14/12/2026)

- Người dùng chốt Tập 38 = **Aileen Wuornos**. Bản sản xuất cũ của Tập 38 là vụ án **Natascha Kampusch** (thực chất là kịch bản Tập 33) — đã dời toàn bộ vào `.work/_cu/t38_kampusch_old_20261214/`.
- Số câu: **VI 218 · EN 218 · JA 218** (khớp 1:1 theo mã câu từng phần tử). Ngày 14/12/2026 đã chỉnh bản EN (thêm 1 câu ở 3.05, tách 1 câu ở 4.06) và bản JA (thêm 1 câu ở 3.05, gộp 14 chỗ ở 2.05, 3.04, 4.02, 4.04, 4.06, 4.07, 5.02, 5.04, 5.05) để khớp VI; bản gốc trước khi sửa ở `scratchpad/bak_dich/*.pre_parity`.
- Vai N: 1.07 = N1 (người thân nạn nhân), 2.06 = N2 (Tyria Moore), 4.05 = N2, 5.03 = N1. Bảng gán giọng `g9_role_map_{EN,JA}_t38.json` **giữ nguyên clip cũ** (N1 = W_MALE_YOUNG, N2 = W6_LOW) theo quyết định người dùng 14/12/2026; chỉ cần đo lại G9 sau khi sinh audio.
