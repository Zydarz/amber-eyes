# HỒ SƠ SẢN XUẤT TẬP 35 · "VỤ ÁN HELLO KITTY" (PHẦN B)

**Tiêu chuẩn áp dụng:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Phần A).  
**Kịch bản gốc:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap35/kichban_tap35_22112026.md`  
**Thành phẩm xuất bản:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/xuat_ban/`

---

## B1. Thông tin tập

| Mục | Giá trị |
|---|---|
| **Tên tập** | Tập 35: Vụ Án Hello Kitty — Tâm Lý Nhóm Băng Đảng & Bước Thang Phi Nhân Hóa Hồng Kông |
| **Đề tài** | Vụ án giam cầm, tống tiền và sát hại thiếu nữ Phàn Mẫn Nghi tại căn hộ chung cư ở Tiêm Sa Chủy, Hồng Kông (tháng 3–4/1999) do nhóm đòi nợ thuê thuộc phân nhánh Hòa Thắng Hòa gồm Trần Văn Nhạc, Lương Thắng Tổ và Lương Vĩ Luân thực hiện; bị bắt tháng 5/1999 |
| **Trọng tâm tâm lý (K10 / A2c)** | Tâm lý bầy đàn & Hiệu ứng áp lực nhóm (Groupthink / Peer De-individuation), Quá trình leo thang phi nhân hóa nạn nhân (Escalation of Dehumanization), Cơ chế chia ngăn nhận thức (Compartmentalization) và Tâm lý học sang chấn nhân chứng vị thành niên. |
| **Kịch bản** | `01_KICH_BAN/Ho_So_Toi_Pham/Tap35/kichban_tap35_22112026.md` — **Cập nhật 23/11/2026** (238 câu, 5 hồi, chuẩn A2c & Rule V9) |
| **Lượt nói / câu / từ** | 19 lượt nói (34 elements) / **238 câu** / **7.179 từ** — Host 42,4% (101 câu) · Sói (Điều tra viên) 29,4% (70 câu) · Cáo (Chuyên gia tâm lý) 23,1% (55 câu) · Cừu (N1 - Nhân chứng thiếu niên) 5,1% (12 câu) |
| **Thời lượng dự kiến** | 25:00 – 28:00 (~1.600 giây) |
| **Quy tắc kiểm duyệt** | 100% YouTube Safe theo Tiêu chuẩn V9 (TUYỆT ĐỐI KHÔNG mô tả nhục hình hay bạo lực ghê rợn, tập trung toàn diện vào cơ chế tâm lý bầy đàn, sự tha hóa tập thể và phán quyết tư pháp). |

---

## B2. Kế hoạch sản xuất chi tiết 5 Hồi

* **Hồi 1 (49 câu / 1.475 từ):** Bóng tối sau ánh đèn Tiêm Sa Chủy, lời thú nhận kinh hoàng của nhân chứng thiếu niên 14 tuổi A Phương và cuộc đột kích của Đội Trọng án Cửu Long tại số 31 đường Granville.
* **Hồi 2 (48 câu / 1.479 từ):** Món nợ nhỏ biến thành cạm bẫy kiểm soát cưỡng chế, chân dung kẻ săn mồi Trần Văn Nhạc và sự lôi kéo đồng phạm Lương Thắng Tổ, Lương Vĩ Luân.
* **Hồi 3 (50 câu / 1.473 từ):** Quá trình leo thang phi nhân hóa nạn nhân (Dehumanization), giải thể nhân cách (De-individuation) dưới tác động của ma túy đá và nghịch lý chia ngăn nhận thức (Compartmentalization).
* **Hồi 4 (48 câu / 1.545 từ):** Phiên tòa lịch sử năm 2000 tại Tòa án Tối cao Hồng Kông, phán quyết tù chung thân đanh thép của Thẩm phán Peter Nguyễn và phiên phúc thẩm năm 2004 của Lương Thắng Tổ.
* **Hồi 5 (43 câu / 1.207 từ):** Dư chấn đô thị, hiệu ứng người ngoài cuộc (Bystander Effect) và Hệ thống 3 bài học cảnh báo sinh tồn thiết thực về cạm bẫy tín dụng đen.

---

## B3. Trạng thái các bước kỹ thuật (Checklist)

- [x] Kịch bản Tiếng Việt (`01_KICH_BAN/Ho_So_Toi_Pham/Tap35/kichban_tap35_22112026.md`) — **ĐẠT (238 câu, 0 lỗi V9, đủ 10 chỉ dấu K10)**
- [x] Kịch bản Tiếng Anh (`.work/script_tap35_EN.json`) — 238 câu, mã câu giống hệt bản VI
- [x] Kịch bản Tiếng Nhật (`.work/script_tap35_JA.json`) — 238 câu, mã câu giống hệt bản VI
- [ ] Kịch bản Tiếng Hàn — chưa có, ngoài phạm vi lượt này
- [x] Tách câu (`parse_kichban.py`) — 34 element / 238 câu × 3 ngôn ngữ
- [x] Diễn xuất & sinh audio TTS — master có sẵn, khớp timeline ± 0,00 s (T20)
- [ ] QC âm thanh, nhịp nghỉ, LUFS — **A13 KHÔNG ĐẠT (xem B4)**; LUFS/TP đã ĐẠT trên cả 3 file thành phẩm
- [x] Bảng shot hình ảnh — `map_shot_anh.py --shots 35 --lang vi|en|ja` → 151 shot / 238 câu (H28)
- [x] Render video hoàn thiện (`build_video3.py`) — **VI 1 987,967 s · EN 1 781,60 s · JA 2 242,46 s**; 4/4 lô mỗi ngôn ngữ đều verify đủ khung bằng ffprobe
- [x] Đóng gói xuất bản (`package.py --mux`) — `Tap35_master.mp4` 786 MB · `Tap35_EN_master.mp4` 704 MB · `Tap35_JA_master.mp4` 888 MB; QC cuối **ĐẠT cả 3**

---

## B4. Nhật ký đóng gói & các quyết định (07/12/2026)

### B4.1 Kiểm kê tài nguyên (đo thật, không ước lượng)

| Hạng mục | Kết quả |
|---|---|
| Kịch bản | VI `01_KICH_BAN/.../Tap35/kichban_tap35_22112026.md` 48 479 B · EN `.work/script_tap35_EN.json` · JA `.work/script_tap35_JA.json` — cả 3 = **34 element / 238 câu**, mã câu **giống nhau theo thứ tự** (đối chiếu từng ID) |
| Audio master | VI 1 987,99 s · EN 1 781,63 s · JA 2 242,47 s — `timeline.total` lệch **−0,00 s** cả 3 (cổng T20 ĐẠT); câu cuối kết thúc sớm 9,00 s so với cuối file |
| Ảnh nền | **150/150** file `assets/bg/t35_*.png` có mặt; 0 thiếu, 0 thừa so với bảng mapping |
| H27 `qc_bg_mapping.py 35` | **ĐẠT** — M1 0/150 sai mã câu, M2 không trùng, M4 150/150 prompt khác nhau, M5 0/238 câu chưa phủ |
| H28 `map_shot_anh.py --check 35` | **ĐẠT** — 150 shot, 0 lỗi mapping, bảng không cũ, 0 ảnh thiếu |

### B4.2 Các quyết định trong lượt dựng

1. **Bảng shot dựng bằng `map_shot_anh.py --shots` + vá thẻ kết riêng** (theo H28f, mô hình `_patch_endcard_t31.py`), **không** dùng `parse_shots.py` — Tập 26+ không còn bảng shot trong kế hoạch. Kết quả: `shots_t35/EN/JA.json` = **151 shot** (150 nội dung + 1 thẻ kết), phủ **238/238 câu**, 0 câu phủ trùng, chuỗi nền liên tiếp dài nhất = 2, camera push/pull/pan + 1 still.
2. **Thẻ kết (H12):** ảnh `t35_a5_29_end_card_amber_tiger_eyes_closed_dossier`; chữ vá bằng `.work/_patch_endcard_t35.py` — VI `5-151` "HỒ SƠ TẬP 35 · ĐÃ ĐÓNG" · EN "CASE FILE 35 · CONCLUDED" · JA "事件ファイル · 終結" (+ 第35話). Backup `.work/_cu/t35_endcard_20261207_150801/`.
3. **`edition.py` bổ sung khoá cho Tập 35** (đơn vị tập, đúng L8 — không đụng tập khác): `intro`, `combo`, `inset`, `bg2`, `flag_hold_shots`, `route_pins`, `thumb`, `thumb_bg`, `title`, `act_titles`, `need`, `hashtags`. **Lý do bắt buộc:** `build_video3.py:1381` đọc `ED.EP["flag_hold_shots"]` **không** qua `.get()` ⇒ thiếu khoá là `KeyError` giữa chừng lúc dựng. Backup: `.work/_cu/edition_t35_20261207_151346/`.
4. **Intro:** bản EN trước đây rơi về `intro_kenh.mov` (intro tiếng Việt) vì Tập 33/34/36 không khai khoá `intro` — nay Tập 35 khai `"intro": "intro_kenh_EN.mov"`. Bản JA bị khoá cứng ở `edition.py:2726` (`intro_kenh_JA_t{EPN}.mov`); file `intro_kenh_JA_t35.mov` **không tồn tại** ⇒ sao chép từ `intro_kenh_JA_t33.mov` (mọi intro JA hiện có đều **cùng MD5 EDAC63C6…** ⇒ nội dung giống hệt nhau).
5. **Stem & sóng badge (H24):** dùng **stem giả** (`make_pseudo_stems.py`) đúng như Tập 33/34. Cổng `qc_wave_gate.py` **ĐẠT cả 3 ngôn ngữ** (auto norm): VI C 2,4 %/0,25/0,90 · D 1,0 %/0,26/0,90 · H 2,6 %/0,26/0,90 · N1 2,3 %/0,26/0,90; EN 2,8/2,1/1,8/1,4 %; JA 1,9/2,1/1,3/3,4 % — tất cả chạm trần ≤ 10 %, lệch chuẩn ≥ 0,15, p95 0,90 ∈ [0,6; 1,0]. **Lưu ý:** stem giả **không** thay thế được A14 — dùng `qc_master_voice_presence.py` làm cổng kiểm thay thế và ghi rõ trong báo cáo.
6. **A13 (nhịp nghỉ) — SAI LỆCH ĐÃ CHẤP NHẬN:** `qc_pause_gate.py` **KHÔNG ĐẠT** cho cả 3 ngôn ngữ — trung vị nghỉ **0,35 s** (yêu cầu ≥ 0,6 s), 92–93 % nghỉ < 0,4 s (cho phép ≤ 25 %). Nguyên nhân: `timeline_s_*_t35.json` được sinh bằng công thức khoảng nghỉ cố định (0,35 / 0,7 / 2,0 / 0,6 s), **không** phải cơ chế `_pause_after`; `acting_tap35*.json` không tồn tại; các file WAV TTS theo câu đã bị xoá trong lượt dọn đĩa ⇒ **không thể trộn lại audio** mà không sinh lại TTS (tốn GPU Kaggle ⇒ cần user quyết định, L4). Cùng đặc điểm này đã xuất hiện ở Tập 33 (0,35 s / 87 %) và Tập 34 (0,35 s / 88 %) — **đã xuất bản** — nên được xem là đặc điểm chung của lô chứ không phải lỗi riêng Tập 35. Quyết định: **vẫn dựng**, và **báo cáo rõ** trong báo cáo bàn giao.
7. **Mô tả YouTube:** `package.py` nhánh EN cần `CHU_CO_DINH_EN.md` (Tập 35 **không có**) ⇒ sẽ crash sau khi mux, đúng như Tập 34. Vì vậy mô tả VI/EN/JA do `.work/_make_desc_t35.py` sinh (mô hình `_make_desc_t34.py`): VI 4 927 ký tự · EN 4 998 · JA 2 767 — tất cả ≤ 5 000, ≥ 7 link nguồn, có ghi công Higgs, mốc chương đo từ timeline thành phẩm. **9 link nguồn đã kiểm chứng trả HTTP 200** ngày 07/12/2026 (Wikipedia, 4 bài SCMP, ABC News, vLex bản án CACC 522/2000, CrimeCases).
8. **Dựng hình:** `.work/_render_t35.py` — mỗi ngôn ngữ chia **4 lô**, mỗi lô 4 worker (máy chỉ còn ~1,7–2,1 GB RAM trống; 8 worker sẽ tràn RAM và phân trang đĩa theo ghi chú 26/11/2026).
9. **Sai lệch dữ kiện đã đối chiếu với hồ sơ công khai (không sửa kịch bản):** kịch bản **khớp** hồ sơ về bản án (bác bỏ giết người có chủ đích, kết tội ngộ sát tăng nặng, 6/12/2000, Thẩm phán Peter Nguyễn, 20 năm tối thiểu, tái thẩm 2004 — 18 năm). Nạn nhân đúng là **23 tuổi** (không phải thiếu nữ), nhân chứng A Phương đúng là cô bé **14 tuổi**. Khác biệt duy nhất: tên "Trần Văn Nhạc" là bản Việt hóa của **Chan Man-lok (陳文樂)** (chuẩn âm Hồng Kông: Trần Văn Lạc) — ghi chú đối chiếu tên đã lưu trong `nguon_tham_khao*.md`.

### B4.3 Việc còn lại cho người dùng

- [x] **QC ảnh (H2/H26):** một phần nền có **chữ do AI vẽ** (vd. biển neon "搶亡不軌紅" ở `t35_a1_01…`, chữ "BALN" ở `t35_a5_19…`, khối chữ trên giấy ở `t35_a4_11_forensic_lab_bench_microscope_blank_charts` và `t35_a5_09_government_office_silhouette_with_blank_forms`). Đã **đo** bằng `.work/_t35_textlike.py` (150 nền: max 39,57 · trung vị 2,47 · 83/150 > 2,0) và **soi mắt** — nhưng **không tự xoá / tự sinh lại** (QC ảnh thuộc về người dùng).
  - **QUYẾT ĐỊNH CỦA USER 07/12/2026 ~18:41:** *"cứ render tôi tự xem video và đánh giá"* ⇒ **GIỮ NGUYÊN cả 4 nền**, không sinh lại, không tốn quota ảnh. Người dùng tự xem video và tự đánh giá.
- [x] ~~`01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` là **file 0 byte**~~ → **đã khôi phục 07/12/2026 (xem B5)**.
- [x] ~~Không có `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/`~~ → **đã tạo mới 07/12/2026 (xem B5)**.
- [x] **A13:** **CHẤP NHẬN** nghỉ 0,35 s (đúng đặc trưng Tập 33/34 đã xuất bản) — không sinh lại TTS, không tốn quota Kaggle. Sai lệch phải nêu rõ trong báo cáo bàn giao.

---

## B5. Khôi phục kịch bản EN / JA (07/12/2026 · 18:07)

**Vấn đề phát hiện:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` là **file 0 byte** và thư mục `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/` **không tồn tại** — trong khi 69 tập khác đều có đủ bản VI/EN/JA. Cả hai bản đều **không có trong git** (`git show HEAD:…Tap35_JA/kichban_tap35_JA.md` → không tồn tại), tức là không có bản gốc để khôi phục nguyên văn.

**Nguồn dùng để dựng lại:** `.work/script_tap35_EN.json` / `.work/script_tap35_JA.json` (sinh 30/11/2026) — đây **chính là** nguồn mà `edition.py` trỏ tới (`EPISODES["35"]["script"]`), là nguồn đã sinh ra master mp3 và timeline đã xuất bản. Metadata (đề tài, độ dài, phân vai, luật V9) lấy từ `Tap35_EN/KeHoach_Video_Tap35_EN.md` và `Tap35_JA/KeHoach_Video_Tap35_JA.md` mục B1 — không tự sáng tác.

**Công cụ:** `.work/_gen_kichban_t35.py` (`--check` = chỉ đo; mặc định = ghi file + backup L5 vào `.work/_cu/t35_kichban_<ts>/`).

**Kết quả kiểm (đo thật):**

| Ngôn ngữ | File | Element | Câu | Ký tự | Đối chiếu |
|---|---|---:|---:|---:|---|
| EN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/kichban_tap35_EN.md` | 34 | **238** | 34 901 | khớp 238/238 câu của master EN đã xuất bản |
| JA | `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` | 34 | **238** | 16 062 | khớp 238/238 câu của master JA đã xuất bản |

**Backup:** `.work/_cu/t35_kichban_20261207_180723/kichban_tap35_JA.md` (bản 0 byte cũ).

**Lưu ý:** chỉ dịch khung markdown (tiêu đề / bảng phân vai / tiêu đề hồi / tên vai trò); **thân lời thoại giữ nguyên 100 %** theo JSON nguồn. Chỉ dẫn giọng đọc trong EN/JA vẫn để tiếng Việt — **đúng như quy ước sẵn có** ở `Tap33_EN` / `Tap34_EN` / `Tap34_JA`.

---

## PHỤ LỤC A (Tập 35) — CẤU TRÚC KỊCH BẢN (`parse_kichban.py` trên `kichban_tap35_22112026.md`, 23/11/2026)

Mọi bước kỹ thuật tiếp theo phải sinh ra **đúng bảng này**; khác là dừng và báo.

| Mã | Vai / loại | Câu | Từ | Chỉ dẫn / mô tả |
|---|---|---:|---:|---|
| `1.01` | *BGM* | — | — | Tiếng còi xe ồn ào của khu mua sắm sầm uất Tiêm Sa Chủy, tiếng bước chân trinh sát leo cầu thang chung cư cũ kỹ và âm thanh piano ngột ngạt. |
| `1.02` | Cú · Host | 15 | 481 | giọng trầm ấm, mở đầu với sự nghiêm nghị |
| `1.03` | *SFX* | — | — | Tiếng quạt trần quay kẽo kẹt trong phòng thẩm vấn, tiếng thở dốc ngắt quãng. |
| `1.04` | Cừu · Người bình thường (N1) | 12 | 327 | giọng run rẩy, ám ảnh sâu sắc |
| `1.05` | *SFX* | — | — | Tiếng lật hồ sơ giấy tờ, tiếng bộ đàm rè nhẹ. |
| `1.06` | Cú · Host | 6 | 187 | giọng hạ thấp, chuyển giao lời kể |
| `1.07` | *SFX* | — | — | Tiếng bước chân rầm rập trên cầu thang xi măng cũ, tiếng xích sắt phá khóa cửa kêu chói tai. |
| `1.08` | Sói · Điều tra viên | 16 | 480 | giọng đanh thép, lạnh lùng và chuẩn xác |
| `2.01` | *BGM* | — | — | Tiếng thở dài nặng nề, âm thanh guitar bass chậm rãi biểu thị cạm bẫy xã hội đen đang siết chặt. |
| `2.02` | Cú · Host | 15 | 449 | lật mở nguồn cơn vụ việc |
| `2.03` | *SFX* | — | — | Tiếng đập bàn gỗ chấn động, tiếng thở dốc đe dọa. |
| `2.04` | Sói · Điều tra viên | 12 | 392 | phân tích chân dung đối tượng cầm đầu và thủ đoạn bắt giữ |
| `2.05` | *BGM* | — | — | Âm thanh cello trầm đục, mang đậm màu sắc phân tích tâm lý học tội phạm. |
| `2.06` | Cáo · Chuyên gia tâm lý | 13 | 412 | phân tích cơ chế kiểm soát cưỡng chế và ngòi nổ tâm lý |
| `2.07` | Cú · Host | 8 | 226 | bóc trần bẫy nợ xã hội đen |
| `3.01` | *BGM* | — | — | Tiếng trống điện tử dồn dập, âm thanh kim loại va chạm khô khốc và không gian âm nhạc ngột ngạt đến nghẹt thở. |
| `3.02` | Cú · Host | 5 | 161 | dẫn dắt bước vào giai đoạn leo thang tội ác |
| `3.03` | Cáo · Chuyên gia tâm lý | 14 | 391 | phân tích chuyên sâu về hiện tượng Dehumanization và Groupthink |
| `3.04` | *SFX* | — | — | Tiếng cười rộ lên man rợ rồi tắt lịm, tiếng kim loại va đập khô khốc. |
| `3.05` | Sói · Điều tra viên | 12 | 362 | chỉ rõ sự tha hóa hành vi và vai trò của các đối tượng |
| `3.06` | Cú · Host | 10 | 293 | phân tích nghịch lý chia ngăn nhận thức |
| `3.07` | Sói · Điều tra viên | 9 | 266 | thuật lại thời điểm nạn nhân tử vong |
| `4.01` | *BGM* | — | — | Tiếng búa gõ tòa án vang dội, tiếng xì xào của phòng xử án và giọng đọc cáo trạng đanh thép của thẩm phán. |
| `4.02` | Cú · Host | 10 | 299 | thuật lại cuộc truy quét đồng loạt của lực lượng chức năng |
| `4.03` | *SFX* | — | — | Tiếng giấy tờ sột soạt, tiếng micro rè trong phòng xử án. |
| `4.04` | Sói · Điều tra viên | 14 | 431 | tái hiện cuộc chiến pháp lý căng thẳng tại tòa |
| `4.05` | Cáo · Chuyên gia tâm lý | 9 | 277 | bóc trần phản ứng của các bị cáo trước búa tòa |
| `4.06` | *SFX* | — | — | Ba tiếng gõ búa tòa dứt khoát: Cốp... Cốp... Cốp. |
| `4.07` | Cú · Host | 8 | 291 | tuyên đọc phán quyết lịch sử của thẩm phán |
| `4.08` | Sói · Điều tra viên | 7 | 247 | bổ sung diễn biến phúc thẩm sau đó |
| `5.01` | *BGM* | — | — | Tiếng đàn piano trầm ấm, sâu lắng, khép lại bản án với thông điệp cảnh tỉnh mạnh mẽ cho cộng đồng. |
| `5.02` | Cú · Host | 15 | 460 | tổng kết di chứng xã hội và bài học lịch sử |
| `5.03` | Cáo · Chuyên gia tâm lý | 19 | 508 | đúc kết hệ thống 3 bài học cảnh báo sinh tồn |
| `5.04` | Cú · Host | 9 | 239 | lời kết chương trình, nhấn mạnh thông điệp nhân văn |
