# HỒ SƠ SẢN XUẤT TẬP 34 · "TED KACZYNSKI" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap34/kichban_tap34_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap34/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 34: Hồ Sơ Ted Kaczynski (Unabomber) — Cơn Cuồng Nộ Trí Thức & Bước Đột Phá Của Giám Định Ngôn Ngữ Học Pháp Y |
| **Đề tài** | Giáo sư toán học Harvard sống ẩn dật gửi 16 bom thư phản đối văn minh công nghệ (1978-1995) |
| **Trọng tâm tâm lý (K10)** | Giám định ngôn ngữ học pháp y (Forensic Linguistics), Hoang tưởng cứu thế, Sự tự cô lập cực đoan. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap34/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap34_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap34_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap34_KO/)
- [ ] Tách câu (`parse_kichban.py`)
- [ ] Diễn xuất & sinh audio TTS (`tts_sentences.py`)
- [ ] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`)
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

## B4. Nhật ký đóng gói (06/12/2026)

- Audio: giải mã `TapXX_master.mp3` (giao 29/11) → `.work/audio_master{,_EN,_JA}_t34.wav` PCM 48 kHz; chạy `subtitles.py` + `package.py --mux` cho VI/EN/JA bằng `.work/_pkg_t34.ps1` (log `.work/_pkg_t34.log`).
- `edition.py` thêm `thumb_bg = t34_a1_05_montana_log_cabin_deep_pines_dusk` (trước đó `None` ⇒ thumbnail lỗi). Bản lưu: `.work/_cu/t34_render_20261206/edition_truoc_thumb_t34_20261206.py`.
- QC `.work/_qc_pkg_t34.py` (đo trên mp4 cuối):

| Bản | Video | Audio | timeline | Lệch V-A | LUFS | True peak | Lỗi giải mã | Thẻ kết |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| VI | 1747,70 s | 1747,69 s | 1747,72 | 10 ms | −16,3 | −4,5 dBTP | 0 | có |
| EN | 1645,03 s | 1645,01 s | 1645,06 | 20 ms | −16,3 | −4,4 dBTP | 0 | có |
| JA | 2044,03 s | 2044,03 s | 2044,04 | 0 ms | −16,3 | −4,4 dBTP | 0 | có |

- Phụ đề: VI 485 cue · EN 484 cue · JA 459 cue (54 cue > 6 s bị rút thời gian hiển thị).
- Mô tả YouTube VI/EN/JA/KO theo khuôn Tập 27 (người dùng chốt 06/12/2026): `.work/_make_desc_t34.py` (`--check` chỉ đo). Ghi ra `Tap34/mo_ta.txt` + `xuat_ban/mo_ta.txt` · `Tap34_EN/mo_ta_EN.txt` + `xuat_ban/{description,mo_ta}.txt` · `Tap34_JA/mo_ta_JA.txt` + `xuat_ban/{description,mo_ta}.txt` · `Tap34_KO/mo_ta_KO.txt`. Bản cũ: `.work/_cu/t34_desc_20261206/`. Độ dài VI 4936 · EN 4963 · JA 3148 · KO 3374 / 5000; chương đo từ timeline; có ghi công Higgs; tên hồi đã dịch cho EN/JA/KO.
- Nguồn mô tả (đối chiếu 06/12 qua kết quả tìm kiếm — webfetch bị 403, **người dùng cần bấm mở từng link trước khi đăng**): FBI Famous Cases, FBI 2021 "The Words of a Killer", DOJ 18/6/1996, NYT 5/5/1998, Washington Post 19/9/1995, The Atlantic 6/2000, Language Log 2006.
- **Kịch bản có dữ kiện chưa có nguồn / lệch nguồn — KHÔNG đưa vào mô tả:** "99 % tương quan" (3.06#4) · Gelernter "mất hẳn bàn tay phải" (2.06#5) · chết tại ADX Florence (5.02#7 — nguồn: mất 10/6/2023 tại cơ sở y tế nhà tù liên bang) · "lần đầu tiên lệnh khám chỉ dựa vào ngôn ngữ" (4.02#2 — chỉ có lời kể của Fitzgerald).
- **KO chưa có audio/video ⇒ mốc chương để `[측정 전]`, chưa đăng được.**
