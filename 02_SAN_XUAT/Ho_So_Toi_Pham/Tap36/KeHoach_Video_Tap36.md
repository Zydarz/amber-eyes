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
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap36_KO/) — chưa có master audio KO, chưa render KO
- [x] Tách câu (`parse_kichban.py`) — 237 câu/ngôn ngữ (VN/EN/JA), đối chiếu lại 12/12/2026 khớp 100 % kịch bản Florence (không lẫn Kinkel)
- [x] Diễn xuất & sinh audio TTS (Higgs Mac) — bộ câu 08/12/2026; 12/12/2026 sinh thêm 30 take sửa đầu câu EN/JA (variant 11–12, qua `qc_head_gate` + M3b); master Higgs VN/EN/JA có trong `xuat_ban/`
- [x] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`) — master VI/EN/JA dựng lại 12/12/2026 (có intro kênh A17); cổng sau trộn A13/T20 · A14 · A17 · H24 ĐẠT cả 3 ngôn ngữ; còn mở: câu đầu-câu còn cờ EN 21 · JA 25 · VI 105 (medium) chờ nghe tay — xem `90_LUU_TRU/BaoCao_Audio_Tap36_20261212.md`; xem B4 (12/12/2026)
- [x] Bảng shot hình ảnh — đường H28: `map_shot_anh.py --shots 36` (158 shot gồm thẻ kết/ngôn ngữ), KHÔNG dùng `parse_shots.py`
- [x] Render video hoàn thiện (`build_video3.py`) — VN/EN/JA (xem B4)
- [x] Đóng gói xuất bản (`package.py --mux`) — VN/EN/JA; mô tả EN/JA sinh bằng `.work/_t36_make_desc_enja.py`

## B4. Ghi chú render 12/12/2026 (số đo thật + ngoại lệ do người dùng chốt)

- **Audio:** `qc_pause_gate` ĐẠT cả 3 ngôn ngữ (VI trung vị nghỉ 0,85 s · EN/JA 0,95 s, <0,4 s ≈0%) sau khi căn lại mốc câu EN/JA bằng ASR cửa sổ ngắn (H30, tiền lệ Tập 32): EN trôi +0,24→+0,92 s, JA −0,12→−1,43 s theo neo ASR; timeline cũ lưu `.work/_cu/t36_timeline_20261212/`. `qc_intro_gate` ĐẠT cả 3 (hệ số music_box 0,82–0,83). `qc_wave_gate` ĐẠT cả 3 trên stems giả lập (không có stems thật; A14 không thay bằng stems giả — đã đo RMS trên master thay thế, không phát hiện khoảng mất giọng lớn).
- **Ảnh:** `map_shot_anh.py --check 36` ĐẠT (157 shot, 157 ảnh, phủ 237/237 câu) · `qc_bg_mapping 36` ĐẠT. Đã soi mắt 157/157 nền qua 10 tờ montage (4 cột × 512px) + zoom 3 ô nghi ngờ.
- **Ngoại lệ 1 — H22 (người dùng chốt render ngay):** `qc_bg_usage` TRƯỢT: VI 1 shot 33 s (`t36_a5_17…`), JA 5 shot 31–41 s (hồi 5) vượt 30 s/nền; EN đạt. Cổng H28 bắt buộc vẫn ĐẠT.
- **Ngoại lệ 2 — H26 (người dùng chốt render luôn):** nền `t36_a2_23…` có biển chữ giả AI nhỏ cạnh cửa; `t36_a5_06…` có chữ giả trên bia mộ; `t36_a4_35…` vẽ khẩu súng trong hộp ngược lời “không tìm thấy khẩu súng”. Đã zoom full-res, chữ giả khó đọc ở khổ 1920.
- **Thẻ kết H12:** `map_shot_anh.py` sinh thẻ kết trống (lỗi đã biết, tiền lệ Tập 32) ⇒ đã vá bằng `.work/_t36_fix_endcard.py` (template T2 + chữ “HỒ SƠ TẬP 36 · ĐÃ ĐÓNG” / EN / JA), sao lưu shots cũ ở `.work/_cu/t36_shots_pre_endcard_20261212/`, đã soi ảnh tĩnh thẻ kết đủ 3 ngôn ngữ.
- **Mô tả YouTube VI/EN/JA viết lại (14/12/2026):** theo khuôn Tập 27/Tập 35 — tiêu đề | Amber eyes · 2 đoạn mở · **10 chỉ dấu §A2c** · mốc chương · lưu ý (V9) · nguồn có link · ghi công Higgs · hashtag. Generator: `.work/_make_desc_t36.py` (`--check` = chỉ kiểm, không ghi). **Số đo thật trên file:** VI **4.926** · EN **4.950** · JA **2.874** ký tự (trần YouTube 5.000). Mốc chương lấy từ timeline thành phẩm đã căn lại bằng ASR (12/12/2026), khớp mp4: VI 2234,57 s · EN 2158,30 s · JA 2569,60 s. Nguồn đã kiểm HTTP 200 (14/12/2026): Irish Times 1996 · Skeptical Inquirer 2017 · AAFS E62/2021 · Wikipedia. Bản mô tả cũ sao lưu `.work/_cu/t36_desc_20261214/`. Khối nguồn cũng ghi vào `nguon_mo_ta*.txt` để `package.py` không làm mất link.
- **Kết quả render + đóng gói (13/12/2026):** `Tap36_master.mp4` 885 MB · 2234,57 s (lệch timeline −0,013 s) · −16,3 LUFS · TP −1,9 dBFS · giải mã 0 lỗi · 67.037 khung. `Tap36_EN_master.mp4` 854 MB · 2158,30 s (lệch 0,00 s) · −16,4 LUFS · TP −3,3 dBFS · 64.748 khung. `Tap36_JA_master.mp4` 1.019 MB · 2569,60 s (lệch −0,01 s) · −16,3 LUFS · TP −3,4 dBFS · giải mã 0 lỗi · 77.088 khung. Cả 3: 1920×1080@30 H.264 + AAC 48 kHz; thumbnail đúng tập từng ngôn ngữ; phụ đề sinh lại từ timeline (VI 590 cue · EN 596 cue · JA 541 cue, JA có 60 cue bị cắt bớt thời gian hiển thị >6 s theo `subtitles.py`); mô tả ≤5.000 ký tự (VI 1.825 · EN 1.812 · JA 1.025), mục nguồn còn giữ chỗ chờ người dùng điền link (L2). Mux cần WAV master: đã giải mã MP3 → `.work/audio_master[_EN|_JA]_t36.wav` cho `package.py`. **Chờ người dùng:** nghe duyệt toàn tập, điền nguồn vào `nguon_tham_khao*.md`, kiểm điều khoản thương mại trước khi bật kiếm tiền.
