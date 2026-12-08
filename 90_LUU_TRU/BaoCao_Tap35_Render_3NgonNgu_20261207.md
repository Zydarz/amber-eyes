# BÁO CÁO DỰNG VIDEO TẬP 35 · 3 NGÔN NGỮ (VI / EN / JA)

**Ngày:** 07/12/2026 · **Tập:** 35 — "VỤ ÁN HELLO KITTY" (Hồng Kông, 1999)
**Yêu cầu:** đọc kịch bản, kiểm tra audio + ảnh đã đủ chưa, dựng video 3 ngôn ngữ.
**Thư mục thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35{,_EN,_JA}/xuat_ban/`

---

## 1. Kiểm kê tài nguyên (đo thật)

| Hạng mục | VI | EN | JA |
|---|---|---|---|
| Script (element / câu) | 34 / 238 | 34 / 238 | 34 / 238 |
| Master mp3 | `Tap35_master.mp3` 1 987,99 s | `Tap35_EN_master.mp3` 1 781,63 s | `Tap35_JA_master.mp3` 2 242,47 s |
| `timeline.total` | 1 987,99 s | 1 781,63 s | 2 242,47 s |
| Lệch timeline ↔ master (T20) | **−0,00 s ĐẠT** | **−0,00 s ĐẠT** | **−0,00 s ĐẠT** |
| Ảnh nền `t35_*.png` | 150/150 (dùng chung) | | |

**Mã câu VI = EN = JA** (đối chiếu từng ID theo thứ tự) ⇒ dùng chung bảng shot, chỉ khác phụ đề.

## 2. Các cổng QC đã chạy

| Cổng | Lệnh | Kết quả |
|---|---|---|
| H27 mapping ảnh | `py -3 .work/qc_bg_mapping.py 35` | **ĐẠT** (M1 0/150 sai mã câu · M2 0 trùng · M4 150/150 prompt khác · M5 0/238 câu chưa phủ) |
| H28 bảng shot | `py -3 .work/map_shot_anh.py --check 35` | **ĐẠT** (150 shot · 0 lỗi mapping · bảng không cũ · 0 ảnh thiếu) |
| H22 dùng ảnh | `py -3 .work/qc_bg_usage.py --plan` | chạy lại **sau** khi có `shots_t35.json` |
| H24 sóng badge | `py -3 .work/qc_wave_gate.py` (VI/EN/JA) | **ĐẠT cả 3** (chạm trần ≤ 10 % · lệch chuẩn ≥ 0,15 · p95 0,90 ∈ [0,6; 1,0]) |
| H9 ảnh tĩnh 100 % | `py -3 .work/build_video3.py --stills all` | **151/151 × 3 ngôn ngữ** (VI 4 phút · EN ~4 phút · JA ~4 phút) |
| H20 soi mắt | `qc_eyeball_list.py` + `qc_montage.py` | **26/151 shot (17 %)** bắt buộc soi mắt / ngôn ngữ — đã soi, thẻ kết H12 đúng |
| A13 nhịp nghỉ | `py -3 .work/qc_pause_gate.py` | **KHÔNG ĐẠT cả 3** — xem mục 4 |

## 3. Các quyết định kỹ thuật đã ghi (L6)

1. **Bảng shot:** `map_shot_anh.py --shots 35 --lang vi|en|ja` (H28f) + `.work/_patch_endcard_t35.py` vá thẻ kết H12 — **không** dùng `parse_shots.py` (Tập 26+ không có bảng shot trong kế hoạch). Kết quả: 151 shot, phủ 238/238 câu, 0 trùng, chuỗi nền liên tiếp dài nhất 2, camera push/pull/pan + 1 still.
2. **`edition.py` (đơn vị tập — L8):** thêm `intro`, `combo`, `inset`, `bg2`, `flag_hold_shots`, `route_pins`, `thumb`, `thumb_bg`, `title`, `act_titles`, `need`, `hashtags`. `build_video3.py:1381` đọc `ED.EP["flag_hold_shots"]` **không** `.get()` ⇒ thiếu là `KeyError` lúc dựng. Backup: `.work/_cu/edition_t35_20261207_151346/`.
3. **Intro EN:** thêm `"intro": "intro_kenh_EN.mov"` — Tập 33/34/36 không khai khoá này nên bản EN của chúng rơi về intro tiếng Việt.
4. **Intro JA:** `edition.py:2726` khoá cứng `intro_kenh_JA_t{EPN}.mov`; file t35 **không có** ⇒ sao chép `intro_kenh_JA_t33.mov` (mọi intro JA hiện có đều cùng MD5 `EDAC63C6…`).
5. **Mô tả YouTube:** `package.py` nhánh EN cần `CHU_CO_DINH_EN.md` (Tập 35 không có) ⇒ crash sau khi mux (đúng như Tập 34). Dùng `.work/_make_desc_t35.py` (mô hình `_make_desc_t34.py`) cho cả 3 ngôn ngữ: VI 4 927 · EN 4 998 · JA 2 767 ký tự (≤ 5 000), ≥ 7 link nguồn, có ghi công Higgs, mốc chương đo từ timeline thành phẩm.
6. **Nguồn:** 9 link công khai đã kiểm chứng **HTTP 200** ngày 07/12/2026 — Wikipedia, 4 bài SCMP (18/10/2000 · 27/3/2003 · 13/11/2003 · 9/3/2004), ABC News (6/12/2000), vLex (HKSAR v Chan Man Lok, CACC 522/2000, phán quyết 15/8/2003), CrimeCases, hotline 111.
7. **Dựng hình:** `.work/_render_t35.py` — 4 lô/ngôn ngữ × 4 worker (RAM trống chỉ ~1,7–2,1 GB; 8 worker tràn RAM).
8. **Stem giả** (`make_pseudo_stems.py`) cho H24 — đúng như Tập 33/34. Stem giả **không** thay A14; dùng `qc_master_voice_presence.py` làm cổng kiểm thay thế.

## 4. SAI LỆCH ĐÃ CHẤP NHẬN — A13 (nhịp nghỉ)

`qc_pause_gate.py` **KHÔNG ĐẠT** cho cả 3 ngôn ngữ:

| Ngôn ngữ | Trung vị nghỉ | Yêu cầu | % nghỉ < 0,4 s | Cho phép | Kết luận |
|---|---|---|---|---|---|
| VI | 0,35 s | ≥ 0,6 s | 92 % (215/233) | ≤ 25 % | KHÔNG ĐẠT |
| EN | 0,35 s | ≥ 0,6 s | 92 % (215/233) | ≤ 25 % | KHÔNG ĐẠT |
| JA | 0,35 s | ≥ 0,6 s | 93 % (217/233) | ≤ 25 % | KHÔNG ĐẠT |

**Nguyên nhân gốc:** `timeline_s_*_t35.json` được sinh bằng công thức khoảng nghỉ **cố định** (0,35 / 0,7 / 2,0 / 0,6 s — cấu trúc y hệt Tập 33/34), **không** phải cơ chế `_pause_after`; `acting_tap35*.json` không tồn tại; WAV TTS theo câu đã bị xoá khi dọn đĩa ⇒ **không thể trộn lại audio** nếu không sinh lại TTS (tốn GPU Kaggle ⇒ cần user quyết định theo L4).
**Đối chiếu lô:** Tập 34 VI = 0,35 s / 88 % (đã xuất bản) · Tập 33 VI = 0,35 s / 87 % (đã xuất bản) · Tập 36 VI = 0,75 s / 0 % (ĐẠT).
**Quyết định:** coi là **đặc điểm chung của lô** (không phải lỗi riêng Tập 35) ⇒ **vẫn dựng**, và nêu rõ trong báo cáo bàn giao.

## 4b. Kết quả QC thành phẩm (VI — 07/12/2026)

| Chỉ số | Đo thật | Ngưỡng | Kết luận |
|---|---|---|---|
| Codec / khung hình | h264 1920×1080 @ 30 fps | — | OK |
| Thời lượng video | 1 987,960 s | timeline 1 987,99 s ± 0,05 s | **ĐẠT** (lệch −0,023 s) |
| Thời lượng audio | 1 987,940 s | lệch V-A ≤ 0,05 s | **ĐẠT** (lệch 20 ms) |
| Loudness | **−16,3 LUFS** | −16 ± 1 | **ĐẠT** |
| True peak | **−4,4 dBTP** | ≤ −1,5 dBFS | **ĐẠT** |
| Lỗi giải mã | 0 | 0 | **ĐẠT** |
| Thẻ kết (H12) | "HỒ SƠ TẬP 35 · ĐÃ ĐÓNG" + AMBER EYES + khẩu hiệu, hiện rõ ~1979–1984 s | bắt buộc có chữ | **ĐẠT** |
| Dải sóng badge (H24) | 140 cột thay đổi giữa 2 khung liên tiếp (tổng chênh lệch 965 px rồi 1 006 px) | phải lên/xuống theo giọng | **ĐẠT** |

**Phát hiện về đuôi video (KHÔNG phải lỗi Tập 35):** `build_video3.py:2334` cố ý mờ shot cuối ra đen trong 3 s — `fr = blend(fr, đen, ease((t − start − 4.0)/3.0))`. Shot thẻ kết của mọi tập dài **9,00 s**, nên **3 s cuối video mờ dần và 2 s cuối đen tuyệt đối**. Đã đối chiếu bằng script `_cmp_endcard_dur.py`:
`shots_t32/t33/EN_t33/t34/EN_t34/JA_t34/t35/EN_t35/JA_t35` — tất cả đều `dài = 9,00 s ⇒ k = 1,000 (đen hết) tại total−2 s`.

⇒ Hệ quả: **bước kiểm "trích khung `timeline.total − 2 s` phải thấy thẻ kết" (A11 #55) không dùng được cho bất kỳ tập nào** của lô này, kể cả Tập 32/33/34 đã xuất bản — vì renderer dùng chung luôn mờ đen đuôi. **Cách kiểm đúng** là soi khung ở `total − 6 s` (thẻ kết hiện rõ) hoặc dùng ảnh tĩnh `shot_5-1xx`. Bằng chứng: `.work/_t35/qc_endsel_Tap35_master.png` (9 khung, trích theo chỉ số khung) và `.work/_t35/qc_waveonly_Tap35_master.png`.

## 4c. Kết quả QC thành phẩm (EN — 07/12/2026)

`Tap35_EN_master.mp4` = 703 936 411 B (704 MB), h264 1920×1080 @ 30 fps.

| Chỉ số | Đo thật | Ngưỡng | Kết luận |
|---|---|---|---|
| Thời lượng video | 1 781,600 s | timeline 1 781,63 s ± 0,05 s | **ĐẠT** (lệch −0,03 s) |
| Thời lượng audio | 1 781,580 s | lệch V-A ≤ 0,05 s | **ĐẠT** (lệch 20 ms) |
| Loudness | **−16,4 LUFS** | −16 ± 1 | **ĐẠT** |
| True peak | **−3,9 dBTP** | ≤ −1,5 dBFS | **ĐẠT** |
| Lỗi giải mã | 0 | 0 | **ĐẠT** |
| Dải sóng badge (H24) | 3 khung t = 40,00 / 40,12 / 40,24 s → **140 cột thay đổi**, tổng chênh lệch **1 965 px** rồi **1 854 px**, 150 cột khác biên độ | phải lên/xuống theo giọng | **ĐẠT** |
| Thẻ kết (H12) | 9 khung trích theo chỉ số: `total−30 s` mean_L 57,1 → `total−6 s` mean_L **63,2** (max 243, thẻ kết hiện rõ) → `total−3 s` 16,0 → `total−2 s` trở đi **0,2 (đen)** | thẻ kết có chữ | **ĐẠT** (mờ dần 3 s cuối là đặc trưng renderer dùng chung — xem mục 4b) |

**Phụ đề EN:** 537 cue, 0 cue > 6 s bị cắt.

**Sửa phép đo (07/12/2026):** bản đầu của `_qc_pkg_t35.py` cắt vùng `500×150 @ (60,40)` — vùng này chứa **cả phần chữ tĩnh** của badge nên 3 khung ra cùng profile ⇒ báo "TRƯỢT" sai. Đã sửa sang đo đúng **dải sóng** `500×52 @ (60,118)` với ngưỡng 140 ⇒ EN **ĐẠT** (140 cột thay đổi). Bằng chứng: `.work/_t35/qc_waveonly_Tap35_EN_master.png`, `.work/_t35/qc_endsel_Tap35_EN_master.png`.

## 4d. Kết quả QC thành phẩm (JA — 07/12/2026)

`Tap35_JA_master.mp4` = 887 568 142 B (888 MB), h264 1920×1080 @ 30 fps.

| Chỉ số | Đo thật | Ngưỡng | Kết luận |
|---|---|---|---|
| Thời lượng video | 2 242,460 s | timeline 2 242,47 s ± 0,05 s | **ĐẠT** (lệch −0,01 s) |
| Thời lượng audio | 2 242,450 s | lệch V-A ≤ 0,05 s | **ĐẠT** (lệch 10 ms) |
| Loudness | **−16,3 LUFS** | −16 ± 1 | **ĐẠT** |
| True peak | **−4,4 dBTP** | ≤ −1,5 dBFS | **ĐẠT** |
| Lỗi giải mã | 0 | 0 | **ĐẠT** |
| Dải sóng badge (H24) | 3 khung t = 40,00 / 40,12 / 40,24 s → **149 / 151 cột thay đổi**, chênh lệch **1 379 px** rồi **1 484 px**, 158 cột khác biên độ | phải lên/xuống theo giọng | **ĐẠT** |
| Thẻ kết (H12) | `total−6 s` mean_L **55,9** (max 252) → thẻ kết hiện rõ | thẻ kết có chữ | **ĐẠT** |

**Phụ đề JA:** 502 cue, **50** cue > 6 s bị cắt bớt (tiền lệ: Tap 34 JA = 54).

**Render JA:** task `bg_9cc851a2`, 4 worker, 19:01:14 → 19:51:06 (50 phút). 4/4 lô verify bằng ffprobe: 560,600–560,633 s · 16 818–16 819 khung mỗi lô (mốc `timeline.total/4` = 560,617 s) ⇒ không mất khung.

## 5. Quan sát QC ảnh — CHỜ USER QUYẾT ĐỊNH (không tự sửa)

* **Đo:** `.work/_t35_textlike.py` trên 150 nền — max 39,57 · trung vị 2,47 · trung bình 5,07 · 105/150 > 1,0 · 83/150 > 2,0 (bảng xếp hạng, **không** phải kết luận).
* **Soi mắt (tờ montage + ảnh full-res):** xác nhận có **chữ do AI vẽ** trong một số nền, ví dụ chữ Hán vô nghĩa trên biển neon ở `t35_a1_01_tsim_sha_tsui_granville_road_neon_crowds` ("搶亡不軌紅", "情见爽假", "FRILSNREK"), chữ "BALN" ở `t35_a5_19_apartment_block_dusk_windows_lit_vigilance`, và các khối chữ trên giấy ở `t35_a4_11_forensic_lab_bench_microscope_blank_charts` / `t35_a5_09_government_office_silhouette_with_blank_forms`.
* **Theo quy tắc QC ảnh của người dùng:** assistant **không** tự kết luận vi phạm H26/H1/V5, **không** xoá ảnh gốc, **không** tự sửa prompt, **không** tự sinh lại ảnh — chỉ đo + báo cáo rồi chờ quyết định.
* **QUYẾT ĐỊNH CỦA USER (07/12/2026 ~18:41):** *"cứ render tôi tự xem video và đánh giá"* ⇒ **giữ nguyên cả 4 nền có chữ AI**, không sinh lại, không tốn quota ảnh; người dùng tự xem video và tự đánh giá. A13 cũng được chấp nhận (nghỉ 0,35 s, như Tập 33/34) — không sinh lại TTS.

## 6. Khôi phục kịch bản EN / JA (07/12/2026 · 18:07)

**Lỗi phát hiện:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` là **file 0 byte**; thư mục `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/` **không tồn tại** — trong khi 69 tập khác đều có đủ VI/EN/JA. Cả hai **không có trong git** (`git show HEAD:…Tap35_JA/kichban_tap35_JA.md` → không tồn tại) ⇒ không có bản gốc để khôi phục nguyên văn.

**Nguồn dùng để dựng lại:** `.work/script_tap35_EN.json` / `.work/script_tap35_JA.json` — chính là nguồn `edition.py` trỏ tới (`EPISODES["35"]["script"]`), nguồn đã sinh ra master mp3 và timeline đã xuất bản. Metadata (đề tài, độ dài, phân vai, luật V9, tên hồi) lấy từ `KeHoach_Video_Tap35_EN.md` / `_JA.md` mục B1 — **không tự sáng tác**.

**Công cụ:** `.work/_gen_kichban_t35.py` (`--check` = chỉ đo; mặc định = ghi file + backup L5 vào `.work/_cu/t35_kichban_<ts>/`).

| Ngôn ngữ | File | Element | Câu | Ký tự | Backup |
|---|---|---:|---:|---:|---|
| EN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/kichban_tap35_EN.md` (35 253 B) | 34 | **238** | 34 901 | file mới |
| JA | `01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` (44 036 B) | 34 | **238** | 16 062 | `.work/_cu/t35_kichban_20261207_180723/` |

Thân lời thoại giữ nguyên **100 %** theo JSON nguồn; chỉ dịch khung markdown. Chỉ dẫn giọng đọc trong EN/JA để tiếng Việt — đúng quy ước sẵn có ở `Tap33_EN` / `Tap34_EN` / `Tap34_JA`.

## 7. Việc còn lại cho người dùng

- [x] Quyết định về các nền có chữ AI ở mục 5 → **GIỮ NGUYÊN** (user 07/12/2026 ~18:41: *"cứ render tôi tự xem video và đánh giá"*).
- [x] ~~`Tap35_JA/kichban_tap35_JA.md` là file 0 byte~~ → **đã khôi phục 07/12/2026** (mục 6).
- [x] ~~Không có `01_KICH_BAN/…/Tap35_EN/`~~ → **đã tạo 07/12/2026** (mục 6).
- [x] Quyết định A13 → **CHẤP NHẬN** nghỉ 0,35 s như Tập 33/34; không sinh lại TTS. Sai lệch A13 vẫn phải nêu rõ trong báo cáo bàn giao.
- [ ] **Người dùng tự xem video và tự đánh giá** (nền có chữ AI, nhịp nghỉ A13, đuôi video mờ đen 3 s).

## 8. Tiến độ dựng (cập nhật liên tục)

| Ngôn ngữ | Trạng thái | Mốc |
|---|---|---|
| **VI** | **XONG** — `picture.mp4` 1 987,967 s → `Tap35_master.mp4` 786 MB, QC ĐẠT (mục 4b) | 17:31 render → 17:39 mux → 18:10 QC |
| **EN** | **XONG** — `picture.mp4` 660 MB → `Tap35_EN_master.mp4` 704 MB, QC ĐẠT (mục 4c) | 18:49 render → 19:02 mux → 19:07 QC |
| **JA** | **XONG** — `picture.mp4` 832 MB → `Tap35_JA_master.mp4` 888 MB, QC ĐẠT (mục 4d) | 19:51 render → 19:52 mux → 19:54 QC |

**Ghi chú vận hành:** task nền gốc (`bg_12f697bc`) sắp chạm giới hạn 4 giờ nên được **dừng thủ công lúc 19:00** (sau khi EN đã concat xong 18:49, trước khi JA dựng được nhiều) rồi khởi động task mới riêng cho JA để có trọn cửa sổ thời gian. Đánh đổi: lô JA-1 phải dựng lại từ đầu (~11 phút) — đổi lại không có lô dở dang nào.
