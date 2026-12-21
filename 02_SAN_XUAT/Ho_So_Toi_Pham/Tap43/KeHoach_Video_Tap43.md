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
| **Thời lượng thực tế** (đo trên master 17–18/12/2026) | VI **34:18** (2058,010 s) · EN **33:12** (1991,930 s) · JA **37:42** (2262,230 s) — dự kiến trong kế hoạch gốc: 24:00–27:00 |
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
- [x] Kịch bản Tiếng Hàn (01_KICH_BAN/Ho_So_Toi_Pham/Tap43_KO/) — *chưa dựng video KO (ngoài phạm vi 3 ngôn ngữ VI/EN/JA)*
- [x] Tách câu (`parse_kichban.py`)
- [x] Diễn xuất & sinh audio TTS (`tts_sentences.py`)
- [x] QC âm thanh, nhịp nghỉ, LUFS (`qc_pause_gate.py`, `build_audio3.py`)
- [x] Bảng shot hình ảnh (`parse_shots.py` → `map_shot_anh.py --shots 43`)
- [x] Render video hoàn thiện (`build_video3.py`)
- [x] Đóng gói xuất bản (`package.py --mux` → `.work/_t43_package_one.py`)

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

---

## B5. Dựng video Tập 43 — quyết định & kết quả cổng (18/12/2026)

**Nguồn sự thật:** audio master trộn lại 17/12/2026 — `Tap43_master.wav` · 2058,010 s · −16,0 LUFS · TP −1,5 dBTP · sample peak −1,4997 dBFS · LRA 3,3 LU · 48 kHz stereo.

| Quyết định | Nội dung |
|---|---|
| Timeline | `timeline_s_t43.json` cũ (08/12) lệch master **9,20 s** ⇒ **dựng lại từ SRT** bằng `.work/_t43_rebuild_timeline_from_srt.py` (đúng phép tách cue của `subtitles.py`, suy `end` cho câu bị cap 6 s, ánh xạ lại `markers`/`acts` theo biên câu). `total = 2058,010 s` ⇒ khớp master **0,000 s** (T20). Bản cũ lưu `.work/_cu/t43_timeline_cu_20261218/`. |
| Hình ảnh | Bám đúng `Bang_Shot_Anh_Tap43.md` (H28): 159 shot + 1 thẻ kết. `map_shot_anh.py --check 43` → **ĐẠT** (0 lỗi mapping, 0 ảnh thiếu file) · `qc_bg_mapping.py 43` → **ĐẠT** (M1 0/159 sai · M4 159/159 prompt riêng · M5 0/240 câu chưa phủ) · `qc_bg_usage.py` → **ĐẠT** (①0 ②0 ③0 ④0). |
| Renderer | `.work/_build_video3_split.py` — **bản sao**, KHÔNG sửa `build_video3.py` dùng chung (không phát sinh nghĩa vụ hồi quy Tập 01 — L9); env `AE_PIPE_BUF=1048576`, `AE_ENC_THREADS=2` (A11 #100). |
| Thẻ kết | Template **T2** (H12/T5): "HỒ SƠ TẬP 43 · ĐÃ ĐÓNG" trên nền `t43_a5_29_closed_dossier_amber_eyes_closing_card`; đã render lại ảnh tĩnh `5-160` và soi mắt cả 3 ngôn ngữ. |
| Intro | VI `intro_kenh.mov` · EN `intro_kenh_EN.mov` · JA `intro_kenh_JA_t43.mov` (copy theo A11 #152, SHA-256 trùng bản JA chuẩn). Đối chiếu khung 2/6/10/14 s trên file thành phẩm: thẻ cảnh báo đúng ngôn ngữ từng bản (ở 21,0 s intro đã mờ sang nền hình đầu tiên). Asset intro JA **sinh lại 18/12/2026 bằng font CJK** (nhãn Nhật trước đây ra ô vuông) → video JA Tập 43 dựng lại đoạn đầu, VI/EN không đổi; các tập JA đã đăng (t16→t41) giữ nguyên video cũ (chỉ sửa asset + Tập 43). |
| Limiter (A7/A11 #114/#147) | VI `alimiter=limit=0.7943:attack=5:release=50:level=disabled:latency=1` · EN/JA `limit=0.63` (trần −4 dBFS ⇒ luôn kích hoạt vì đỉnh mẫu −1,5 dBFS). |
| Cổng sóng H24 | `make_pseudo_stems.py` tạo stem giả từ master (có ghi `_PSEUDO.txt`) → `qc_wave_gate.py` **ĐẠT** cả 3 NN (chạm trần 1,2–2,9 % · lệch chuẩn 0,24–0,28 · p95 0,90). *Kiểm thay thế — máy không có stem thật của Tập 43, không thay A14.* |
| Cổng intro A17 | `qc_intro_gate.py` **ĐẠT** cả 3 NN (LSQ music_box 0,826 / 0,824 / 0,832 · share 99,7 % · corr 0,999 · mức −16,2 dBFS). |
| Mô tả | **Viết lại 19/12/2026 theo mẫu Tập 37** (VI/EN/JA): tiêu đề < 100 ký tự, tổng nội dung < 5000 ký tự, mốc chapter đo thật, khối nguồn **đã kiểm chứng** (4 nguồn công khai mở và đối chiếu thật + đường dây 111) — không còn placeholder, **không bịa nguồn** (L2 · T13 · T15). Chi tiết ở mục B7. |

### Mốc chapter đo được (tính từ câu thoại đầu tiên của từng hồi — `package.act_start_times`)

| Hồi | VI | EN | JA |
|---|---|---|---|
| Hồi 1 | 00:23 | 00:23 | 00:23 |
| Hồi 2 | 07:12 | 06:37 | 07:19 |
| Hồi 3 | 14:43 | 14:26 | 16:13 |
| Hồi 4 | 21:09 | 21:01 | 23:31 |
| Hồi 5 | 28:29 | 28:00 | 31:28 |
| **Tổng** | **34:18** | **33:12** | **37:42** |

## B6. Số đo file thành phẩm (18/12/2026)

| Ngôn ngữ | Thời lượng MP4 | `timeline.total` | Lệch | LUFS | True peak | Sample peak | Dung lượng |
|---|---|---|---|---|---|---|---|
| Tiếng Việt | 2058.000 s (34:18) | 2058.010 s | -0.010 s | -16.0 LUFS | -1.8 dBTP | -1.828451 dBFS | 777.3 MB |
| Tiếng Anh | 1991.900 s (33:12) | 1991.930 s | -0.030 s | -16.1 LUFS | -3.6 dBTP | -3.624011 dBFS | 752.6 MB |
| Tiếng Nhật | 2262.200 s (37:42) | 2262.230 s | -0.030 s | -16.0 LUFS | -3.5 dBTP | -3.54425 dBFS | 856.0 MB |

Cấu hình: 1920×1080 @ 30 fps · H.264 (`libopenh264`, 3000 k) · AAC 192 k stereo · `+faststart` · limiter `alimiter … :latency=1` khi ghép.
Mốc chapter trong mô tả lấy từ câu thoại đầu tiên của từng hồi (`package.act_start_times`).

## B7. Viết lại mô tả YouTube theo mẫu Tập 37 (19/12/2026)

**Quyết định:** mô tả Tập 43 (VI/EN/JA) viết lại theo khuôn mẫu Tập 37 — 2 đoạn dẫn chuyện
+ danh sách 10 chỉ dấu tâm lý & hành vi + mốc chương đo thật + khối ⚠️ (LƯU Ý / DISCLAIMER /
ご注意) + khối 📚 nguồn đã kiểm chứng + dòng credit Higgs + dòng hashtag.
**Ràng buộc mới do người dùng đặt (19/12/2026):** tiêu đề **< 100 ký tự**, tổng nội dung mô tả
**< 5000 ký tự** (giới hạn YouTube — T13/T15).

| Ngôn ngữ | File phát hành | Tiêu đề | Ký tự tiêu đề | Tổng ký tự | Mốc chapter |
|---|---|---|---|---|---|
| Tiếng Việt | `Tap43/mo_ta.txt` | Tập 43: Hồ Sơ Suzane von Richthofen — Màn Kịch Đẫm Nước Mắt & Chiếc Mặt Nạ Hối Hận \| Amber eyes | 95 | 4.978 | 00:00 / 00:23 / 07:12 / 14:43 / 21:09 / 28:29 |
| Tiếng Anh | `Tap43_EN/description_EN.txt` | Ep. 43: The Patricide of São Paulo — Suzane von Richthofen & the Mask of Remorse \| Amber eyes | 93 | 4.931 | 00:00 / 00:23 / 06:37 / 14:26 / 21:01 / 28:00 |
| Tiếng Nhật | `Tap43_JA/description_JA.txt` | 第43話：スザンヌ・フォン・リヒトホーフェン — サンパウロ豪邸の尊属殺人と後悔の仮面 \| Amber eyes | 56 | 2.981 | 00:00 / 00:23 / 07:19 / 16:13 / 23:31 / 31:28 |

**Cách sinh (T10 — mô tả là file SINH RA, không sửa tay):**
mô tả được sinh bằng `.work/package.py` (`description()` / `description_en()` / `description_ja()`)
từ cấu hình `EPISODES['43']` trong `.work/edition.py` + các file nguồn của tập. Muốn đổi mô tả
lần sau ⇒ sửa `edition.py` (title / summary_vn / summary_ja / roles_line / voice_credit /
hashtags / hashtags_ja) và các file nguồn, rồi chạy lại generator (KHÔNG `--mux`).

**Nguồn tham khảo (L2 — không bịa nguồn):** 4 nguồn công khai đã **mở và đối chiếu thật**
ngày 19/12/2026 + đường dây 111 của kênh:
Wikipedia (Richthofen case) · BBC News 23/7/2006 · Taipei Times/AP 24/7/2006 ·
The Age/Telegraph 25/7/2006 · Tổng đài 111. Bảng đối chiếu dữ kiện ↔ nguồn đầy đủ nằm ở
`nguon_tham_khao.md` / `nguon_tham_khao_EN.md` / `nguon_tham_khao_JA.md`; khối nguồn rút gọn
(1 dòng tên nguồn + URL) nằm ở `nguon_mo_ta.txt` / `nguon_mo_ta_JA.txt` / `CHU_CO_DINH_EN.md`.

**Cổng kiểm (đã chạy 19/12/2026):** tổng ký tự < 5000 · tiêu đề < 100 · không còn placeholder
(`[CHƯA CÓ]` / `[PENDING]` / `[未確認]`) · số nguồn trong mô tả = số dòng ✅ trong bảng đối chiếu ·
mốc chapter khớp timeline đo thật · EOL CRLF giữ nguyên.

**Bản vá script dùng chung (L9 — đã kiểm hồi quy Tập 01):**
1. `package.py::description_en()` — nếu `CHU_CO_DINH_EN.md` đã soạn khối 📚 SOURCES có nguồn thật
   thì **giữ nguyên** (trước đây luôn ghi đè bằng danh sách link trần từ `verified_links()`).
2. `package.py::description_ja()` — thêm hook `voice_credit` (dòng credit Higgs đặt ngay trước
   hashtag); chỉ chạy khi tập khai khoá `voice_credit` ⇒ Tập 01 không đổi.
**Hồi quy Tập 01: ĐẠT** — mô tả sinh ra trước và sau khi vá **trùng byte** cả 3 ngôn ngữ
(VI `6CF53257…` · EN `014D0817…` · JA `6368C739…`).

**Sao lưu bản gốc (L5):** `.work/_cu/t43_desc_20261219_0210/` (mô tả + bảng nguồn + `edition.py`
+ `package.py` + `provenance.json` trước khi sửa).
