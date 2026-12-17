# HỒ SƠ SẢN XUẤT TẬP 42 · "TSUTOMU MIYAZAKI" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap42/kichban_tap42_19112026.md`
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42/xuat_ban/`

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 42: Hồ Sơ Tsutomu Miyazaki — Căn Phòng 5.000 Cuốn Băng & Vực Thẳm Tách Rời Thực Tại |
| **Đề tài** | Sát nhân Otaku bắt cóc 4 bé gái gây chấn động dư luận Nhật Bản năm 1988-1989 |
| **Trọng tâm tâm lý (K10)** | Mặc cảm khiếm khuyết cơ thể, Hikikomori thoái lui xã hội, Ranh giới thực - ảo. |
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

- [x] Kịch bản Tiếng Việt (01_KICH_BAN/Ho_So_Toi_Pham/Tap42/)
- [x] Kịch bản Tiếng Anh (01_KICH_BAN/Ho_So_Toi_Pham/Tap42_EN/)
- [x] Kịch bản Tiếng Nhật (01_KICH_BAN/Ho_So_Toi_Pham/Tap42_JA/)
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap42_KO/)
- [x] Tách câu (`parse_kichban.py`) — 211 câu × 3 ngôn ngữ, `qc_script_vs_kichban` ĐẠT
- [x] Diễn xuất & sinh audio TTS (Higgs Mac, `run_audio_qc.py --fresh`) — 15–16/12/2026
- [x] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`, A14/A17/H24) — xem B5
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

---

---

---

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 (Tiếng Việt) — 2026-12-07

| Mục | Số đo | Tiêu chuẩn | Kết quả |
|---|---|---|---|
| Số câu thoại | 211 | — | — |
| Thời lượng master | 2059.7 s (~34.3 phút) | — | — |
| Integrated loudness | **-16.2 LUFS** | −16 ± 1 LUFS | ĐẠT |
| True peak | **-1.7 dBFS** | ≤ −1,5 dBFS | ĐẠT |
| LRA | 3.3 LU | — | — |
| Nhịp nghỉ (A13) | trung vị **0.75 s** · < 0,40 s: **0%** | ≥ 0,60 s · ≤ 25% | ĐẠT |
| Tách bạch vai (G9) | 24/24 cặp vai liền kề (8 cặp cùng giới) | ≥ 4,0 nửa cung | ĐẠT |
| Mất giọng trong câu (M3b) | 211 câu · {'OK': 211, 'NGHE': 0, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 4.42, D 3.89, H 3.42, N1 3.93, N2 3.60 | 0 REGEN, 0 TRIM | ĐẠT |
| CER (Whisper Base) | median **10.76%** · mean 10.70% · max 25.8% | EN > 2% · VI/JA > 15% kích hoạt take | — |
| UTMOSv2 MOS | TB **2.61 / 5,0** (min 1.46 · max 3.57) | ≥ 3,0 | CẢNH BÁO |
| F0 trung vị theo vai | {'H': 121.8, 'D': 86.3, 'N2': 282.4, 'C': 206.9, 'N1': 181.1} | đo trên bản đọc | — |

**Thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42/xuat_ban/Tap42_master.mp3` + `.wav` + `Tap42.srt`
**Báo cáo nghe:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42/xuat_ban/CanNghe_Tap42_higgs.md`

## B5. Số đo AUDIO chốt 16/12/2026 — sinh lại từ kịch bản mới nhất (211 câu × 3 ngôn ngữ)

Kịch bản: VI `kichban_tap42_19112026.md` · EN `kichban_tap42_EN.md` · JA `kichban_tap42_JA.md` (khớp 1:1 ngày 14/12).
Script cũ (07/12) lưu ở `.work/_cu/t42_audio_20261215/`. Cổng `qc_script_vs_kichban.py 42` ĐẠT · nhịp nghỉ `--pre` ĐẠT 3/3.

| Mục | VI | EN | JA |
|---|---|---|---|
| Thời lượng master | 2058,6 s | 1686,7 s | 2149,8 s |
| Loudness / True peak | −16,2 LUFS / −1,7 dBFS | −16,2 / −1,7 | −16,2 / −1,8 |
| Nhịp nghỉ A13 (trung vị · <0,4 s) | 0,75 s · 0% | 0,65 s · 0% | 0,65 s · 0% |
| CER trung vị (Whisper Base) | 10,88% (16 câu >15%) | 0,00% (14 câu >2%) | 10,23% (27 câu >15%) |
| UTMOS MOS | 2,63 (cảnh báo) | 3,41 | 3,00 |
| Cổng sau trộn A13/A14/A17/H24 | ĐẠT 4/4 | ĐẠT 4/4 | ĐẠT 4/4 (sau khi sinh lại 2 câu) |

Ghi chú quyết định:
- VI `3.03#3` (vai D, F0 85 Hz): M3b báo "có lời 68%" nhưng khoảng câm thật lớn nhất chỉ 0,60 s ⇒ hiện tượng đo của giọng trầm (M3c), giữ nguyên, đưa vào danh sách nghe.
- JA `4.06#10` + `5.04#5`: cổng mất giọng A14 bắt câm giữa 16,6 s / 1,1 s → sinh lại variant 8/7 (đều M3b OK), trộn lại, A14 ĐẠT. Take JA `4.06#10` còn bị cổng đầu câu cờ CUT off=5 nhưng ASR chép đủ từ đầu câu ("あがいしゃが…", CER 5,4%) ⇒ lỗi nhận diện kanji của Whisper JA, không phải cắt đầu câu; vẫn liệt vào danh sách nghe.
- EN còn 16 câu cờ đầu câu CUT (offset 2–5) + JA 36 câu — Whisper Base trên crop ngắn, cần người nghe xác nhận trong `CanNghe_*_higgs.md`, không tự kết luận sạch.
- Clip giọng mẫu N1/N2 EN/JA trong dataset đã bị dọn trước đó; đã khôi phục **nguyên bản** từ `assets/voice_ref_voxcpm2_en2/ja2/ja3` theo mapping trong `provenance.json` (không đổi giọng).
- JA finalize lần đầu chết vì `higgs_manifest.json` còn 10 mã câu cũ của kịch bản 221 câu; đã cắt 10 mã thừa (bản cũ lưu `.work/_cu/t42_audio_20261215/higgs_manifest_JA_221cu.json`).

**Thành phẩm:** `Tap42/xuat_ban/Tap42_master.mp3` (+wav) · `Tap42_EN/xuat_ban/Tap42_EN_master.mp3` · `Tap42_JA/xuat_ban/Tap42_JA_master.mp3` · phụ đề `.srt` cả 3 · báo cáo nghe `CanNghe_Tap42*_higgs.md`.
