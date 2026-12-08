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
- [ ] Tách câu (`parse_kichban.py`)
- [ ] Diễn xuất & sinh audio TTS (`tts_sentences.py`)
- [ ] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`)
- [ ] Bảng shot hình ảnh (`parse_shots.py`)
- [ ] Render video hoàn thiện (`build_video3.py`)
- [ ] Đóng gói xuất bản (`package.py --mux`)

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 (Tiếng Việt) — 2026-12-08

| Mục | Số đo | Tiêu chuẩn | Kết quả |
|---|---|---|---|
| Số câu thoại | 240 | — | — |
| Thời lượng master | 2067.2 s (~34.5 phút) | — | — |
| Integrated loudness | **-16.2 LUFS** | −16 ± 1 LUFS | ĐẠT |
| True peak | **-1.8 dBFS** | ≤ −1,5 dBFS | ĐẠT |
| LRA | 3.2 LU | — | — |
| Nhịp nghỉ (A13) | trung vị **0.75 s** · < 0,40 s: **0%** | ≥ 0,60 s · ≤ 25% | ĐẠT |
| Tách bạch vai (G9) | 28/28 cặp vai liền kề (12 cặp cùng giới) | ≥ 4,0 nửa cung | ĐẠT |
| Mất giọng trong câu (M3b) | 240 câu · {'OK': 237, 'NGHE': 0, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 3} · tốc độ nói (từ/s): C 4.47, D 4.04, H 3.49, N1 3.96, N2 3.59 | 0 REGEN, 0 TRIM | TRƯỢT |
| CER (Whisper Base) | median **11.04%** · mean 11.99% · max 99.2% | EN > 2% · VI/JA > 15% kích hoạt take | — |
| UTMOSv2 MOS | TB **2.63 / 5,0** (min 1.70 · max 3.51) | ≥ 3,0 | CẢNH BÁO |
| F0 trung vị theo vai | {'H': 119.6, 'N1': 181.8, 'D': 86.9, 'C': 206.9, 'N2': 287.4} | đo trên bản đọc | — |

**Thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.mp3` + `.wav` + `Tap43.srt`
**Báo cáo nghe:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/CanNghe_Tap43_higgs.md`
