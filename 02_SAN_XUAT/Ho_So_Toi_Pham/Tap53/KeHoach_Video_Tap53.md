# HỒ SƠ SẢN XUẤT TẬP 53 · "ROSEMARY NDLOVU" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap53/kichban_tap53_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap53/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 53: Hồ Sơ Rosemary Ndlovu — NỮ CẢNH SÁT LÒNG THAM & BẢN HỢP ĐỒNG BẢO HIỂM ĐẪM MÁU |
| **Đề tài** | Nữ cảnh sát tại Tembisa sát hại người thân trục lợi tiền bảo hiểm nhân thọ |
| **Trọng tâm tâm lý (K10)** | Tha hóa quyền lực hành pháp, Coi người thân là công cụ tài chính, Diễn xuất vô cảm. |
| **Thời lượng dự kiến** | 28:00 – 32:00 (~1.800 giây) |
| **Giọng đọc phân bổ** | Host (Cú) · Điều tra viên (Sói) · Chuyên gia tâm lý (Cáo) · Người trong cuộc (N1: Đồng nghiệp Tembisa, N2: Njabulo Kunene) |
| **Quy tắc kiểm duyệt** | 100% YouTube Safe theo Tiêu chuẩn V9 (Không mô tả bạo lực ghê rợn, tập trung tâm lý học và hành vi). Đạt Hệ sinh thái 10 chỉ dấu tâm lý (A2c/K10), 242 câu thoại chuẩn parity 1:1:1 cho cả 3 ngôn ngữ (VN, EN, JA). |

## B2. Kế hoạch sản xuất chi tiết 5 Hồi

* **Hồi 1:** Khởi nguồn vụ việc, tín hiệu cảnh báo ban đầu và sự vào cuộc của cơ quan chức năng.
* **Hồi 2:** Bóc tách vỏ bọc ngụy trang, cuộc sống đời thường và cơ chế phân ngăn tâm trí bệnh lý.
* **Hồi 3:** Cuộc đấu trí trong phòng thẩm vấn, phân tích vi biểu cảm và sự sụp đổ của các lời khai ngụy biện.
* **Hồi 4:** Khoa học hình sự, phân tích dấu vết vi mô, dữ liệu công nghệ và bước ngoặt phá án.
* **Hồi 5:** Bản án nghiêm minh của tòa án và 3 bài học cảnh báo đỏ sinh tồn đắt giá cho cộng đồng.

## B3. Trạng thái các bước kỹ thuật (Checklist)

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap53/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap53_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap53_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap53_KO/)
- [x] Tách câu: 242 câu mỗi bản VI/EN/JA
- [x] Diễn xuất & sinh audio TTS (Higgs v3 trên Mac, `generate_higgs_prod_t53.py`)
- [ ] QC âm thanh: cổng master ĐẠT cả 3 bản; còn 13 câu VI + 2 câu EN + 1 câu JA chờ nghe (`nghe_duyet/DANH_SACH_NGHE.md`). Kịch bản còn câu trái K3/K4/K5 chờ người dùng quyết: `90_LUU_TRU/BaoCao_QC_Audio_Tap53_20261225.md`
- [x] Bảng shot (`map_shot_anh.py --shots 53`, H28): 145 ảnh + thẻ kết
- [x] Render video 3 ngôn ngữ (`_run_t53_render.sh`, 25/12/2026)
- [ ] Đóng gói: đã mux + SRT + thumbnail; mô tả (mốc chương, nguồn) CHƯA cập nhật

## B4. Dựng video 25/12/2026

| Bản | File | Timeline / hình (s) | LUFS | TP (dBFS) |
|---|---|---|---|---|
| VI | `Tap53_master.mp4` (897 MB) | 2261,66 / 2261,63 | −16,0 | −1,8 |
| EN | `Tap53_EN_master.mp4` (805 MB) | 2029,53 / 2029,50 | −16,1 | −3,3 |
| JA | `Tap53_JA_master.mp4` (1013 MB) | 2551,26 / 2551,23 | −16,1 | −3,6 |

- **Người dùng yêu cầu dựng với audio và ảnh hiện có.** Hạn chế: ảnh đứng lâu, trung bình VI 15,3 · EN 13,7 · JA 17,3 s; shot > 15 s: 85 / 79 / 95; dài nhất 29,4 s (JA), quá mức H10.
- Timeline dựng từ CanNghe + SRT (`_t53_build_timeline.py`), không có timeline gốc của máy Mac; stems giả lập ⇒ A14 chỉ là kiểm thay thế (`qc_master_voice_presence.py` ĐẠT). H24, A17, H22, H28 ĐẠT cả 3 bản.
- 20 nền hậu kỳ tại chỗ (`_t53_fix_bg.py`); bản gốc `.work/_cu/bg_old_20261225/t53_goc`. Câu 1.11#3 chuyển sang nền a1_27 (H22 bản JA).
- `EPISODES["53"]["bed"]` là suy đoán theo thẻ [BGM], chưa đối chiếu máy Mac.
- Mốc chương thật: VI 00:23 07:44 16:19 23:32 31:28 · EN 00:23 06:35 14:42 21:22 28:38 · JA 00:23 08:00 17:50 26:48 35:43.
- Bằng chứng khung thật (intro, sóng giọng, thẻ kết): `.work/_t53/final_{vi,en,ja}.png`.

### B5. Tiêu đề + mô tả YouTube (28/12/2026)
- Viết lại cả 3 bản theo mẫu Tập 45: `mo_ta.txt` · `description_EN.txt` · `description_JA.txt` (bản sao trong `xuat_ban/`). Tiêu đề VI 97 · EN 98 · JA 95 ký tự; mô tả VI 4.561 · EN 4.829 · JA ~2.617 ký tự; 15 hashtag mỗi bản. Bản cũ: `.work/_cu/t53_20261225/mo_ta_truoc_20261228/`.
- Kịch bản lệch nguồn, đã ghi mục ĐÍNH CHÍNH trong mô tả (lời đọc CHƯA sửa): nơi bị bắt (sau khi lên taxi), tổng án kèm theo, mẹ làm chứng bênh con, cấp hàm Mabunda và cáo buộc thuê giết ông.
- Chưa tìm được nguồn: đổ lỗi "thầy phù thủy" (Hồi 4), kế hoạch chuốc thuốc mê (Hồi 2), "sáu mươi lăm nghìn Rand".

## Dọn đĩa (28/12/2026, người dùng duyệt xoá vĩnh viễn)
- Đã xoá stems, bản đọc từng câu và output thô, `.wav` master. Còn `.mp3` + `.srt` (VI/EN/JA).
- Sửa câu hoặc trộn lại: phải sinh giọng từ đầu. Dựng video: dùng `.mp3`, chạy `make_pseudo_stems.py` rồi `qc_wave_gate.py`.
- 28/12/2026: người dùng báo đã làm video và cho xoá nốt `.mp3`, clip nghe duyệt, `.zip`. Dự án không còn audio của tập này; ghi chú "còn .mp3" ở trên hết hiệu lực.
