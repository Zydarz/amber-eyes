# HỒ SƠ SẢN XUẤT TẬP 36 · "QUÁI VẬT FLORENCE" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36/kichban_tap36_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 36: Hồ Sơ Quái Vật Florence — Cơn Ác Mộng Đồi Tuscany & Phân Tích Địa Lý Hành Vi |
| **Đề tài** | 8 vụ sát hại các cặp tình nhân nơi vắng vẻ quanh vùng Florence, Ý suốt 17 năm (1968-1985) |
| **Trọng tâm tâm lý (K10)** | Định vị địa lý hành vi (Geographic Profiling), Chữ ký đêm không trăng, Mặc cảm bất lực. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap36/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap36_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap36_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap36_KO/)
- [x] Tách câu (`parse_kichban.py`) — 237 câu/ngôn ngữ, đối chiếu lại 12/12/2026 khớp 100% kịch bản Florence (không lẫn Kinkel)
- [x] Diễn xuất & sinh audio TTS (Higgs Mac) — bộ câu 08/12/2026; 12/12/2026 chỉ sinh thêm 30 take sửa đầu câu EN/JA (variant 11–12, qua `qc_head_gate` + M3b)
- [x] QC âm thanh, nhịp nghỉ, LUFS — master VI/EN/JA dựng lại 12/12/2026 (có intro kênh A17); cổng sau trộn A13/T20 · A14 · A17 · H24 ĐẠT cả 3 ngôn ngữ. Còn mở: câu đầu-câu còn cờ EN 21 · JA 25 · VI 105 (medium) chờ nghe tay — xem `90_LUU_TRU/BaoCao_Audio_Tap36_20261212.md`
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)
