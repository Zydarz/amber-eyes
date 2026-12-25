# HỒ SƠ SẢN XUẤT TẬP 45 · "LÂM QUÁ VÂN" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap45/kichban_tap45_22112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap45/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 45: Hồ Sơ Lâm Quá Vân — Đồ Tể Đêm Mưa & Phức Cảm Bái Vật Giáo Hồng Kông |
| **Đề tài** | Vụ án sát nhân liên hoàn đầu tiên trong lịch sử hiện đại Hồng Kông do tài xế taxi Lâm Quá Vân (Lam Kor-wan / 雨夜屠夫) thực hiện năm 1982; bị bắt nhờ tiệm rửa ảnh phát hiện vật chứng |
| **Trọng tâm tâm lý (K10)** | Phức cảm Bái vật giáo cực đoan (Extreme Fetishism), Hội chứng phân ly cảm xúc (Dissociation) trong gia đình, Hành vi lưu giữ "chiến lợi phẩm" và Chiến thuật thẩm vấn tâm lý. |
| **Thời lượng dự kiến** | 24:00 – 27:00 (~1.500 giây) |
| **Giọng đọc phân bổ** | Host (Cú) · Điều tra viên (Sói) · Chuyên gia tâm lý (Cáo) · Nhân viên tiệm ảnh / Nhân chứng (N) |
| **Quy tắc kiểm duyệt** | 100% YouTube Safe theo Tiêu chuẩn V9 (Không mô tả bạo lực ghê rợn, tập trung toàn diện vào cơ chế tâm lý bái vật giáo, chiến thuật phá án và bài học an toàn di chuyển). |

## B2. Kế hoạch sản xuất chi tiết 5 Hồi

* **Hồi 1:** Những đêm mưa gió bão tại Hồng Kông năm 1982, sự biến mất của các nữ hành khách và bước ngoặt tại tiệm rửa ảnh Vịnh Mông Cổ.
* **Hồi 2:** Căn phòng ngủ bí mật khóa kín giữa khu chung cư chật chội Thổ Qua Loan và chân dung kẻ bái vật giáo cực đoan.
* **Hồi 3:** Cuộc đấu trí tâm lý tại phòng hỏi cung, đòn tâm lý đánh vào tình cảm gia đình và lời thú nhận lạnh lùng.
* **Hồi 4:** Đại chiến pháp đình năm 1983 về ranh giới tâm thần học pháp y và bản án nghiêm khắc của bồi thẩm đoàn.
* **Hồi 5:** Tổng kết vụ án và Hệ thống 3 bài học cảnh báo an toàn sinh tồn khi di chuyển taxi/xe dịch vụ ban đêm.

## B3. Trạng thái các bước kỹ thuật (Checklist)

- [x] Kịch bản Tiếng Việt (`01_KICH_BAN/Ho_So_Toi_Pham/Tap45/kichban_tap45_22112026.md`)
- [ ] Kịch bản Tiếng Anh (`01_KICH_BAN/Ho_So_Toi_Pham/Tap45_EN/`)
- [ ] Kịch bản Tiếng Nhật (`01_KICH_BAN/Ho_So_Toi_Pham/Tap45_JA/`)
- [ ] Kịch bản Tiếng Hàn (`01_KICH_BAN/Ho_So_Toi_Pham/Tap45_KO/`)
- [ ] Tách câu (`parse_kichban.py`)
- [ ] Diễn xuất & sinh audio TTS (`tts_sentences.py`)
- [ ] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`)
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

---
**Ngoại lệ H22 ④ — Tập 45 JA (21/12/2026, người dùng chấp nhận):** thẻ kết (shot 5-163) mượn ảnh `t45_a5_21_closed_dossier_amber_light_in_darkness_final` của shot 5-162; tổng 20,44 + 10,0 = 30,44 s (> 30 s, vượt 0,44 s). VN/EN không vượt. Không sinh thêm ảnh.
