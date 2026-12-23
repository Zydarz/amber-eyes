# HỒ SƠ SẢN XUẤT TẬP 43 · "SUZANE VON RICHTHOFEN" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap43/kichban_tap43_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 43: Hồ Sơ Suzane von Richthofen — Nghịch Tử Dinh Thự Sao Paulo & Màn Kịch Đẫm Nước Mắt |
| **Đề tài** | Nữ sinh luật 18 tuổi cùng bạn trai sát hại cha mẹ ruột để chiếm đoạt gia tài thừa kế |
| **Trọng tâm tâm lý (K10)** | Nổi loạn ái kỷ thượng lưu, Màn kịch giả vờ đau đớn tại đám tang, Thao túng đồng phạm. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap43/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap43_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap43_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap43_KO/)
- [x] Tách câu (`parse_kichban.py`) — 240 câu ×3 ngôn ngữ
- [x] Diễn xuất & sinh audio TTS (Higgs Mac, `run_audio_qc.py`) — 17–18/12/2026
- [x] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`, `qc_intro_gate.py`, `qc_voice_gap.py`, `qc_wave_gate.py`) — ĐẠT cả 3 ngôn ngữ (18/12/2026)
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 (3 ngôn ngữ) — sinh lại 17–18/12/2026

Sinh bằng `.work/run_audio_qc.py --ep 43` (gen → M3b → ASR/CER → `qc_head_gate` → tối đa 3 vòng chọn take → A16 → UTMOS → finalize/build_audio3 có intro A17). Số đo từ `.work/_qc_summary_t43_<lang>.json` + các cổng chạy trên master 18/12/2026:

| Mục | VI | EN | JA | Tiêu chuẩn |
|---|---|---|---|---|
| Số câu | 240 | 240 | 240 | — |
| Master (s) | 2058,01 | 1989,93 | 2262,23 | — |
| Loudness / True peak / LRA | −16,2 LUFS / −1,8 / 3,3 | −16,2 / −1,7 / 3,4 | −16,2 / −1,7 / 4,2 | −16 ± 1 · ≤ −1,5 |
| Nhịp nghỉ A13 (`qc_pause_gate`) | TV 0,75 s · <0,4 s 0% | 0,65 s · 0% | 0,65 s · 0% | ≥ 0,60 · ≤ 25% — **ĐẠT** |
| Intro kênh A17 (`qc_intro_gate`) | ĐẠT (nl 99,7% · corr 0,999) | ĐẠT | ĐẠT | **ĐẠT** |
| Mất giọng A14 (`qc_voice_gap`) | 0 · 0 · cùng lượt 34 s | 0 · 0 · 32 s | 0 · 0 · 39 s | **ĐẠT** |
| Sóng giọng H24 (`qc_wave_gate`) | ĐẠT đủ 5 vai | ĐẠT | ĐẠT | **ĐẠT** |
| CER Whisper median/mean | 10,82% / 10,60% | **0,00% / 1,06%** | 9,85% / 10,05% | VI/JA là cận trên (A15) |
| UTMOS TB | 2,61 | **3,43** | 2,98 | ≥ 3,0 (VI/JA: cảnh báo) |
| F0 trung vị H/D/C/N1/N2 (Hz) | 119,6/86,5/206,9/179,1/287,4 | 110,9/84,4/187,5/173,9/240,0 | 123,7/85,5/228,6/206,9/280,7 | G9: cặp liền kề ≥ 4 nửa cung |

**Lỗi cứng đầu câu còn sót — phân loại bằng chứng (18/12/2026):** EN còn 21 câu, JA còn 35 câu bị `qc_head_gate` gắn CUT (offset 2–8) sau 3 vòng + 1 vòng bổ sung + lottery. Offset **giống hệt nhau qua 6 take khác seed** trên cùng câu (vd "Her…" luôn off=3, "The…" luôn off=4) ⇒ lệch hệ thống của Whisper trên crop đầu ở từ chức năng yếu, không phải cắt ngẫu nhiên; ASR toàn file có đủ nội dung đầu câu (EN `5.03#4/#5` CER 0,00% vẫn bị cờ). Hai ngoại lệ lỗi thật đã xử lý/xác minh: EN `4.09#6` đọc thừa đuôi "Servin Youa" ⇒ đã thay take var15 (CER 0,00%, sạch đuôi) và dựng lại master; VI `2.08#2` + JA `3.07#2` cờ M3b "có lời ~65%" là hiện tượng đo của giọng trầm D (khoảng câm thật lớn nhất 0,58 s / 0,52 s ≤ 1,0 s, ASR đủ chữ — luật M3c). Rủi ro còn lại: một số câu EN mở đầu bằng "The/Her/When" có thể bị nuốt nhẹ từ đầu trong audio (không mất nội dung câu) — đưa người dùng nghe xác nhận qua `CanNghe_Tap43_EN_higgs.md`.

**Thành phẩm:** `Tap43/xuat_ban/Tap43_master.mp3` · `Tap43_EN/xuat_ban/Tap43_EN_master.mp3` · `Tap43_JA/xuat_ban/Tap43_JA_master.mp3` (+ `.wav`, `.srt`, `CanNghe_*_higgs.md` từng ngôn ngữ)
**Báo cáo vòng chọn take:** `.work/logs/run_audio_qc_t43_ketqua.md` · `run_audio_qc_EN_t43_ketqua.md` · `run_audio_qc_JA_t43_ketqua.md`; vòng bổ sung: `.work/logs/t43_extra_20261217.log`, `.work/logs/t43_en_lottery.log`
