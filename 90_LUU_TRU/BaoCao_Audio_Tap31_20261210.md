# BÁO CÁO SẢN XUẤT AUDIO TẬP 31 — TIẾNG VIỆT / TIẾNG ANH / TIẾNG NHẬT

**Ngày:** 09–10/12/2026 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`, MLX) trên Mac
**Giọng:** clone từ bộ mẫu do VoxCPM2 tạo (`assets/voice_ref_voxcpm2*`, `dataset_voxcpm2_{en,ja}`)
**Bộ điều phối:** `.work/run_audio_qc.py` (commit `8e3f3dce`) · quy tắc `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md`

---

## 1. Kết luận

**3 ngôn ngữ đã xong, đủ thành phẩm master, 12/12 lượt cổng QC sau trộn ĐẠT.**

| | VI | EN | JA |
|---|---:|---:|---:|
| Số câu | 242 | 249 | 279 |
| Vai | 5 (H·D·C·N1·N2) | 5 (H·D·C·N1·N2) | 4 (H·D·N1·N2) |
| Master mp3 / wav | ✅ | ✅ | ✅ |
| Phụ đề srt | ✅ | ✅ | ✅ |
| Bảng nghe tay | ✅ | ✅ | ✅ |
| A17 intro · A14 voice gap · H24 wave · A13 pause | ✅ ✅ ✅ ✅ | ✅ ✅ ✅ ✅ | ✅ ✅ ✅ ✅ |
| G9 (cặp vai liền kề ≥ 4,0 nc) | ✅ ĐẠT | ⚠ 1 cặp trượt (đã chốt) | ✅ ĐẠT |
| CER median | 9,19 % | 0,00 % | 7,25 % |
| UTMOS TB (min) | 2,61 (1,64) | 3,42 (2,36) | 2,93 (1,78) |
| Loudness · TP · LRA | −16,2 LUFS · −1,7 dBFS · 3,2 | −16,2 LUFS · −1,7 dBFS · 3,9 | −16,2 LUFS · −1,7 dBFS · 4,7 |
| Thời lượng master | 2248,89 s | 2262,72 s | 2658,01 s |

---

## 2. Thành phẩm

| Ngôn ngữ | Đường dẫn |
|---|---|
| VI | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/` → `Tap31_master.mp3` (54 MB) · `Tap31_master.wav` (432 MB) · `Tap31.srt` · `CanNghe_Tap31_VI_higgs.md` (208 dòng nghe) |
| EN | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/` → `Tap31_EN_master.mp3` (54 MB) · `Tap31_EN_master.wav` (434 MB) · `Tap31_EN.srt` · `CanNghe_Tap31_EN_higgs.md` (59 dòng nghe) |
| JA | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_JA/xuat_ban/` → `Tap31_JA_master.mp3` (64 MB) · `Tap31_JA_master.wav` (510 MB) · `Tap31_JA.srt` (558 cue) · `CanNghe_Tap31_JA_higgs.md` (180 dòng nghe) |

Số đo đo lại trực tiếp từ master cuối: `ffmpeg ebur128` (I/TP/LRA) + `timeline_s*_t31.json`.

---

## 3. 4 cổng QC bắt buộc sau trộn — kết quả đo thật

Chạy lại toàn bộ 12 lượt cổng lúc 07:52 ngày 10/12 (log: `.work/logs/t31_vi_en_gates_verify.log`, `.work/logs/t31_ja_gates_final.log`).

### A17 · Cổng intro kênh (`qc_intro_gate.py`) — ĐẠT cả 3

| | VI | EN | JA |
|---|---:|---:|---:|
| ① Hệ số LSQ music_box (≥ 0,05) | **0,8339** | **0,8243** | **0,8122** |
| ② Năng lượng intro (≥ 25 %) | 99,7 % | 99,7 % | 99,7 % |
| ③ Tương quan nửa sau (≥ 0,50) | 0,999 | 0,999 | 0,999 |
| ④ Mức trong master ∈ [−35; −12] dBFS | −16,1 | −16,2 | −16,3 |
| ⑤ Hình dạng khớp track gốc (≤ 1 s) | 0,0–12,9 s | 0,0–12,9 s | 0,0–12,9 s |

Nhạc intro `bgm_music_box.mp3` (22,41 s) nằm đúng t=0 trong cả 3 master.

### A14 · Cổng mất giọng (`qc_voice_gap.py`) — ĐẠT cả 3

| | VI | EN | JA |
|---|---:|---:|---:|
| ① Khoảng mất giọng > 3,5 s | **0** | **0** | **0** |
| ② Câu có câm bên trong > 1,0 s | **0** | **0** | **0** |
| ③ Cùng lượt trộn (lệch mtime) | 45 s ✅ | 47 s ✅ | 44 s ✅ |

### H24 · Cổng sóng giọng (`qc_wave_gate.py`) — ĐẠT 14/14 vai

Chạm trần ≤ 10 % · lệch chuẩn ≥ 0,15 · p95 ∈ [0,6; 1,0]:

| Vai | VI | EN | JA |
|---|---|---|---|
| H | 2,8 % · 0,25 · 0,90 | 1,8 % · 0,27 · 0,90 | 1,5 % · 0,27 · 0,90 |
| D | 1,4 % · 0,24 · 0,90 | 2,1 % · 0,26 · 0,90 | 2,3 % · 0,25 · 0,90 |
| C | 2,3 % · 0,24 · 0,90 | 2,8 % · 0,26 · 0,90 | — (JA không có vai C) |
| N1 | 2,0 % · 0,25 · 0,90 | 2,0 % · 0,26 · 0,90 | 1,4 % · 0,27 · 0,90 |
| N2 | 2,1 % · 0,25 · 0,90 | 1,5 % · 0,22 · 0,90 | 3,1 % · 0,23 · 0,90 |

### A13 · Cổng nhịp nghỉ (`qc_pause_gate.py`) — ĐẠT cả 3

| | VI | EN | JA |
|---|---:|---:|---:|
| Trung vị nghỉ (≥ 0,60 s) | **0,85 s** | **0,85 s** | **0,85 s** |
| Nghỉ < 0,40 s (≤ 25 %) | 0/237 = **0 %** | 0/244 = **0 %** | 0/274 = **0 %** |
| Lệch timeline ↔ master | −0,00 s | −0,00 s | −0,00 s |

---

## 4. G9 — khoảng cách F0 giữa các vai liền kề (ngưỡng ≥ 4,0 nửa cung, đo trên bản đã đọc)

**VI — ĐẠT toàn bộ 10 cặp**

| Cặp | nc | | Cặp | nc |
|---|---:|---|---|---:|
| H–D | 5,80 | | C–H | 8,93 |
| D–H | 5,80 | | D–C | 14,73 |
| H–N1 | 14,67 | | C–D | 14,73 |
| N1–C | 5,74 | | H–C | 8,93 |
| H–N2 | 4,92 | | N2–C | 4,01 |

F0 trung vị: H 122,4 Hz · D 87,6 Hz · N1 285,7 Hz · C 205,1 Hz · N2 162,7 Hz

**JA — ĐẠT toàn bộ 6 cặp**

| Cặp | nc | | Cặp | nc |
|---|---:|---|---|---:|
| H–D | 6,22 | | H–N2 | 14,62 |
| D–H | 6,22 | | N2–D | 20,84 |
| H–N1 | 6,67 | | N1–H | 6,67 |

F0 trung vị: H 122,8 Hz · D 85,7 Hz · N1 180,5 Hz · N2 285,7 Hz

**EN — TRƯỢT 1 cặp (đã chốt giữ nguyên giọng)**

| Cặp | nc | Kết luận |
|---|---:|---|
| H–D | 5,12 | ✅ |
| H–N1 | 8,53 | ✅ |
| **N1–C** | **0,53** | ❌ trượt |
| C–H | 9,06 | ✅ |
| D–C | 14,17 | ✅ |
| H–N2 | 16,98 | ✅ |
| N2–C | 7,92 | ✅ |

F0 trung vị: H 111,1 Hz · D 82,7 Hz · **N1 181,8 Hz** · **C 187,5 Hz** · N2 296,3 Hz
⇒ N1 và C trùng vùng tần số. Người dùng chốt 09/12/2026: **giữ nguyên giọng, ghi hạn chế**
(thay đổi đã thử: N2→C nâng từ 3,08 lên 7,92 nc nhưng N1→C vẫn 0,53 nc).
Hạn chế đã ghi vào `.work/g9_role_map_EN_t31.json` (khoá `_t31_2026-12-09`).

---

## 5. Multi-take — số lượt sinh lại và số câu thực sự được thay

| Vòng | VI sinh lại / nhận | EN sinh lại / nhận | JA sinh lại / nhận |
|---:|---:|---:|---:|
| 1 | 186 / **25** | 71 / **22** | 85 / **28** |
| 2 | 162 / **22** | 56 / **14** | 65 / **11** |
| 3 | 140 / **8** | 51 / **9** | 61 / **12** |
| 4 (thủ công, JA) | — | — | 1 / **1** (`1.02#7`) |
| **Tổng lượt sinh** | **488** | **178** | **211 + 1** |
| **Câu được thay** | **55 / 242 (22,7 %)** | **45 / 249 (18,1 %)** | **51 / 279 (18,3 %)** |

Bản gốc bị thay take đã sao lưu trước khi ghi đè (L5):
`.work/audio_s_higgs_t31/_truoc_doi_take/vong{1,2,3}/` · `_EN_t31/…` · `_JA_t31/_truoc_doi_take/vong{1,2,3,4}/`

---

## 6. Lỗi còn lại — cần người quyết định

### VI — 131 lỗi cứng (đã hết 3 vòng multi-take)

Trong đó **130 câu mang cờ "đầu câu bị cắt"** (offset 2–10) — đây là cờ giả của cổng đầu câu (xem §8),
không phải lỗi âm thanh thật; 123 câu chỉ có cờ này, 7 câu có cờ này kèm lỗi M3b. Ngoài ra:

- M3b "có lời" dưới 70 %: `1.10#5` (70 %), `2.09#5` (61 %), `2.09#6` (68 %), `3.07#4` (68 %), `4.03#6` (67 %), `4.09#4` (67 %), `4.09#5` (67 %), `5.04#3` (65 %)
- CER > 15 % (A15: CER là **cận trên**, không kết luận "thiếu chữ"): `1.04#6` 23,9 % · `4.03#5` 19,2 %
- Đầu câu UNKNOWN (nghe tay 2,5 s đầu): `4.05#7`, `5.08#3`

### EN — 23 lỗi cứng

- 21 câu mang cờ đầu câu bị cắt (offset 2–15) — cờ giả (20 câu chỉ có cờ này)
- M3b: `2.05#1` (đuôi 0,9 s · khe 0,5 s) · `3.03#8` (có lời 63 %) · `5.02#2` (có lời 61 %)
- Đầu câu UNKNOWN: `2.03#5`, `2.09#4`, `3.03#8`, `5.02#2`
- CER > 2 %: 21 câu, cao nhất `2.09#4` 15,8 % · `2.03#5` 13,4 % · `4.05#2` 12,7 %

### JA — 35 lỗi cứng (đo lại sau lần tái dựng lần 2)

- **30 cờ đầu câu bị cắt** (offset 2–5) — cờ giả, tỉ lệ giảm từ 59/283 (20,9 %) xuống 30/279 (10,8 %) sau khi sửa lỗi kịch bản
- **3 REGEN M3b** ("có lời" < 70 %): `1.02#13` 60 % · `2.03#21` 68 % · `5.06#10` 65 %
- **2 UNKNOWN**: `1.03#2`, `4.05#7`
- 24 câu CER > 15 % (cao nhất `3.02#22` 51,2 % · `2.03#9` 35,5 %) — CER là cận trên (A15)

### Quyết định của người dùng (10/12/2026)

| # | Nội dung | Chốt |
|---|---|---|
| 1 | **JA còn 3 câu REGEN M3b** (`1.02#13`, `2.03#21`, `5.06#10`) — có sinh lại vòng 4 không? | **Chấp nhận, giữ master hiện tại.** Không sinh lại vòng 4. Lý do: A14 đã đo **0** khoảng câm trong câu > 1,0 s ⇒ các khoảng trống trong 3 câu này đều < 1,0 s, không phá vỡ nhịp đọc; sinh lại vòng 4 tốn ~30 phút (3 câu × ~10 phút, không song song hoá được do M7) rồi phải dựng lại master + chạy lại 4 cổng. 3 câu nằm trong bảng nghe tay `CanNghe_Tap31_JA_higgs.md` để người duyệt nghe tay. |
| 2 | **EN hạn chế G9 N1→C = 0,53 nc** | Giữ nguyên giọng (đã chốt 09/12/2026). Hạn chế đã ghi trong `.work/g9_role_map_EN_t31.json`. |
| 3 | **VI 123 câu chỉ mang cờ đầu câu giả** | Để trong bảng nghe tay `CanNghe_Tap31_VI_higgs.md` (208 dòng) để nghe tay, không sinh lại thêm. |

### Điểm còn mở

1. **VI có 123 câu chỉ mang cờ đầu câu giả** (130 câu nếu tính cả 7 câu có cờ kèm M3b) — nghe thủ công hơn 120 câu là việc tốn công nhất còn lại.
2. **EN hạn chế G9 N1→C** — đã chốt giữ giọng, cần xác nhận lại nếu muốn xử lý.
3. **4 đề xuất tối ưu quy trình** (§8) — chưa được duyệt; tôi chưa tự ý sửa script dùng chung.

---

## 7. Sự cố đã gặp và cách xử lý trong lượt này

| # | Sự cố | Nguyên nhân | Cách xử lý | Bằng chứng / sao lưu |
|---|---|---|---|---|
| 1 | JA có 4 câu "tiếng rác", 1 câu hố câm 18,36 s → A14 trượt | 4 dòng chỉ dẫn sân khấu `**[Pause 1.5s …]**` trong markdown JA bị nuốt vào mảng `sentences` khi tách JSON | Bỏ 4 chỉ dẫn khỏi tập lời đọc (0 câu thoại nào bị đổi lời/vai/display). Khoảng lặng tự nhiên 0,80 + 0,70 = 1,50 s khớp thời lượng 1,2–1,5 s của chỉ dẫn | `.work/_fix_ja_stage_dirs_t31_20261210.md` · bản gốc `.work/_cu/t31_20261210/script_tap31_JA.json.bak_20261210` |
| 2 | JA `1.02#7` hố câm 4,5 s giữa câu → A14 trượt | Bản gốc đọc bị ngắt giữa câu | Thay bằng take sạch ở `var1` (11,56 s · câm dài nhất 0,4 s · M3b = OK) | Bản gốc sao lưu `.work/audio_s_higgs_JA_t31/_truoc_doi_take/vong4/s1_02_07.wav` |
| 3 | Vòng 1 VI vỡ sau 5,3 phút | Tôi gõ sai `wf.setsamprate(sr)` thay vì `setframerate(sr)` trong `generate_higgs_prod_t31.py` (chỉ lộ ở nhánh cắt đuôi câm M3) | Sửa + kiểm chứng bằng WAV tổng hợp có đuôi câm | `.work/generate_higgs_prod_t31.py` |
| 4 | Bảng gán vai sai ở Tập 30 | Script sinh mặc định trỏ `higgs_paths.ROLE_MAP` — bảng **chung** của Tập 26–29 | Tập 31 dùng 3 bảng riêng `_t31` (VI/EN/JA) | `.work/g9_role_map_{,_EN,_JA}_t31.json` |
| 5 | JA không có intro kênh | `silence_cue: null` trong `EPISODES["31"]` ⇒ thuộc nhóm 12 tập từng mất intro | Bản vá trong `.work/build_audio3.py` (working tree) khôi phục `bgm_music_box.mp3` 0–22,41 s | A17 LSQ JA = 0,8122 ✅ |
| 6 | UTMOS có thể tải mạng giữa lúc chạy | Cache `~/.cache/utmosv2` trống | Tải sẵn 818 MB `fold0_s42_best_model.pth` vào `~/.cache/utmosv2/models/fusion_stage3/` | Log: `Loaded checkpoint from …/fold0_s42_best_model.pth` |
| 7 | Lệnh nền bị **xếp hàng** 1 h 36 phút | `nohup` trong background task của runtime | Ghi nhận để lần sau chạy nốt tiến trình nền từ tiến trình đã chạy | Log `t31_ja_rerun2.log` tạo lúc 07:32 dù lệnh gửi lúc ~05:56 |

---

## 8. Nhận định về quy trình (xem tài liệu chi tiết)

Tài liệu đầy đủ: `90_LUU_TRU/Quy_Trinh_San_Xuat_Audio_Tap31_20261210.md`

- Quy trình thực tế: **5 bước chuẩn bị + 8 bước sản xuất** (`run_audio_qc.py --ep 31 --lang vi|en|ja --notify`) + 4 cổng QC sau trộn.
- Tổng thời gian đo được: **VI 5 h 52 · EN 3 h 25 · JA 4 h 01** (chưa tính lượt tái dựng JA lần 2).
- **Nguyên nhân làm chậm lớn nhất:** cổng đầu câu (`qc_head_gate.py`) cờ CUT *giả* khi 1 lỗi phiên âm ở ký tự thứ 2–5 đẩy vị trí khớp ra khỏi đầu. Ở VI, **75,6 % câu bị cờ** ⇒ 3 vòng sinh lại (488 lượt, **204 phút**) chỉ để đổi được 55 câu (11 %). Cơ chế này đã có ở Tập 30 (177/240) và Tập 43 (117/240) ⇒ **không phải lỗi mới của Tập 31**.
- Tập 1 không có cổng đầu câu/multi-take (cổng thêm ở commit `fdfadfb0` ngày 08/12/2026, sau khi Tập 1 xong) và chỉ có 615 câu so với 774 câu của Tập 31 (+26 %) ⇒ **Tập 31 lâu hơn là do quy trình đã thêm bước, không phải do T31 khó hơn Tập 1**.
- 4 đề xuất tối ưu đã viết ở §5 của tài liệu quy trình (đổi cổng đầu câu sang `faster-whisper-small`; tiền kiểm kịch bản loại chỉ dẫn `[…]`; giảm số vòng multi-take theo tỉ lệ lỗi; tách "đầu câu cờ" khỏi nhóm lỗi cứng trong báo cáo).
  **Tôi chưa tự ý sửa script dùng chung** — các thay đổi này áp dụng cho các tập sau và theo L9 phải **hồi quy Tập 01** trước.

---

## 9. Việc chưa làm / giới hạn

1. **Chưa commit gì** (L10: cấm commit media audio + artifact QC; chỉ commit tài liệu + code + config).
2. **Chưa hồi quy Tập 01** — chỉ cần khi nào 4 đề xuất tối ưu được duyệt.
3. **JA 3 câu REGEN M3b** (`1.02#13`, `2.03#21`, `5.06#10`) — **đã chốt chấp nhận** ngày 10/12/2026, không sinh lại vòng 4; master giữ nguyên bản 07:50.
4. **EN hạn chế G9 N1→C = 0,53 nc** — đã chốt giữ giọng theo quyết định 09/12/2026.
5. **Bảng nghe tay JA chưa được sinh lại theo bộ cờ cuối** — `CanNghe_Tap31_JA_higgs.md` đã được `finalize` xuất lại lúc 07:51 với bộ số đo mới (279 câu, 2658,0 s).
6. **Timeline JA riêng** `.work/timeline_s_JA_t31.json` — JA có 29 lượt nói / 4 vai (không có vai C) so với VI/EN 40 lượt / 5 vai; cần dùng timeline này khi dựng video 3 ngôn ngữ.

---

## 10. Tài liệu liên quan

| File | Nội dung |
|---|---|
| `90_LUU_TRU/Quy_Trinh_San_Xuat_Audio_Tap31_20261210.md` | Quy trình 8 bước, thời gian thực tế, phân tích lỗi, 4 đề xuất tối ưu |
| `90_LUU_TRU/Quyet_Dinh_Tap31_20261209.md` | Quyết định của người dùng: giữ giọng EN (hạn chế G9) + JA theo kịch bản hiện có |
| `.work/_fix_ja_stage_dirs_t31_20261210.md` | Ghi chú sửa lỗi tách JSON JA |
| `.work/logs/run_audio_qc_{t31,EN_t31,JA_t31}_ketqua.md` | Danh sách lỗi cứng chi tiết theo từng ngôn ngữ |
| `.work/_qc_summary_t31_{vi,en,ja}.json` | Số đo QC tổng hợp |
| `.work/g9_f0_t31_{vi,en,ja}.json` | F0 trung vị từng vai + kết luận G9 |
| `.work/logs/t31_vi_en_gates_verify.log` · `t31_ja_gates_final.log` | Log 12 lượt cổng QC sau trộn |

**Sao lưu (L5):** `.work/_cu/t31_20261209/` (payload 3 ngôn ngữ + role map EN) · `.work/_cu/t31_20261210/` (script JA gốc) · `.work/audio_s_higgs_*/\_truoc_doi_take/vong*/` (audio bị thay take)

**Provenance (L7):** 28 dòng mới cho Tập 31 trong `provenance.json` (10 534 → 10 562 dòng, thêm bằng `.work/_provenance_t31.py`; bản gốc sao lưu `.work/_cu/t31_20261210/provenance.json.bak_20261210`).
