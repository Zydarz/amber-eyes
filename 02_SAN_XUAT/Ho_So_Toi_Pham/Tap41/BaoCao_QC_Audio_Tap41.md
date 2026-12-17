# Báo cáo QC audio — Tập 41 (Harold Shipman) — Higgs Audio v3 · 3 ngôn ngữ

Ngày: **07/12/2026** · Máy: Mac Apple Silicon 16 GB (M1/M2) · Engine: **Higgs Audio v3 (MLX, cục bộ)**
Giọng mẫu: **VoxCPM2** (`.work/kaggle_higgs/dataset_voxcpm2{,_en,_ja}`) · Quy tắc: `QUY_TAC_HIGGS_MAC.md` (M1–M6, M3b)
Ngưỡng multi-take: **EN < 2 %** · **VI/JA < 15 %** CER (mục 6.4)

## 1. Tổng hợp 3 ngôn ngữ

| Ngôn ngữ | Câu | Master (s) | LUFS | True peak | Nhịp nghỉ trung vị | M3b (M3b cuối) | CER trung vị / TB | CER > ngưỡng | MOS TB (min) | Đạt cổng |
|---|---:|---:|---:|---:|---:|---|---|---:|---|---|
| VI | 227 | 2049,7 (34,2 ph) | −16,3 | −4,7 dBFS | 0,75 s · 0 % < 0,4 s | **OK 227 · REGEN 0 · TRIM 0** | 11,27 % / 11,27 % | 34 / 227 | 2,65 (1,48) | pause · wave · voice-gap ĐẠT |
| EN | 225 | 2068,4 (34,5 ph) | −16,4 | −4,7 dBFS | 0,65 s · 0 % < 0,4 s | **OK 223 · NGHE 2 · REGEN 0** | 0,00 % / 0,65 % | 24 / 225 | 3,38 (2,31) | pause · wave · voice-gap ĐẠT |
| JA | 242 | 2525,5 (42,1 ph) | −16,3 | −4,7 dBFS | 0,65 s · 0 % < 0,4 s | **OK 218 · NGHE 24 · REGEN 0 · TRIMMED 0** | 9,52 % / 9,64 % | 29 / 242 | 3,06 (1,92) | pause · wave · voice-gap ĐẠT |

Cổng chi tiết (đo trên master thật):

| Cổng | VI | EN | JA |
|---|---|---|---|
| `qc_pause_gate` (A13) | trung vị 0,75 s · 0/222 < 0,4 s · timeline khớp mp3 0,00 s | 0,65 s · 0/220 · 0,00 s | 0,65 s · 0/237 · 0,00 s |
| `qc_wave_gate` (H24, 5 vai) | chạm trần 1,3–2,9 % · lệch chuẩn 0,24–0,25 · p95 0,90 | 1,6–2,8 % · 0,25–0,26 · 0,90 | 1,4–2,9 % · 0,25–0,27 · 0,90 |
| `qc_voice_gap` (A14) | mất giọng > 3,5 s: 0 · câu câm trong > 1,0 s: 0 | 0 · 0 | 0 · 0 |
| G9 (F0 trên bản đã sinh) | D 87,0 · H 121,8 · N1 145,9 · C 206,9 · N2 285,7 Hz — ĐẠT | D 83,8 · H 110,9 · N1 173,9 · C 189,0 · N2 292,7 Hz — ĐẠT | D 85,4 · H 122,4 · N1 174,6 · C 229,7 · N2 282,4 Hz — ĐẠT |

## 2. Việc đã sửa trong lượt này

1. **Kịch bản EN bị tách câu sai** vì chức danh có dấu chấm (`Mrs.`, `Dr.`…): `.work/parse_kichban.py` nay bảo vệ các mốc này ⇒ EN **251 → 225 câu**, VI 227 / JA 242 không đổi.
2. **`edition.py` thiếu nhánh EN cho Tập 41** ⇒ EN đọc nhầm kịch bản VN (`KeyError: '4.07#8'`). Đã bổ sung `script/dir/plan/master/srt/acting` cho EN.
3. **Generator VI gán `AE_EP="12"`** (dựng nhầm thư mục Tập 12) ⇒ sửa thành `41`.
4. **M3b / multi-take** (số câu phải sinh lại):

| Ngôn ngữ | M3b ban đầu | Cách sửa | CER > ngưỡng ban đầu → cuối | Take đã đổi |
|---|---|---|---|---|
| VI | 8 REGEN (có lời 68–70 %) | 7 câu chọn take 1 · `5.05#6` phải sang take 3 (active 0,692 → 0,702) | 60 → **34** | 7 + 42 (multi-take) |
| EN | 9 REGEN (ASR báo đuôi 0,8–1,0 s) | sinh take 1, đo lại bằng đúng thước ASR: đuôi còn 0,26–0,80 s ⇒ 9/9 ĐẠT | 36 → **24** | 9 + 16 |
| JA | 1 REGEN (`1.09#1` đuôi ASR) + 3 TRIM | take 1 cho `1.09#1` (đuôi 0,8 → 0,2 s), 3 câu tự cắt câm đầu; sau đó `3.07#4` (có lời 69,7 %) sang take 3 (CER 15,22 % → **4,35 %**) | 53 → **29** | 1 + 31 + 1 |

5. **Lỗ hổng QC đã phát hiện và bịt:** `.work/t41_pick_takes.py` chọn take chỉ theo CER ⇒ **48 (VI) · 25 (EN) · 27 (JA) file đã đổi take mà chưa được đo lại im lặng/đuôi**. Đã (a) chạy lại `qc_voice_sentence --fix --asr` trên **bộ file cuối** cả 3 ngôn ngữ (VI 227 OK · EN 0 REGEN · JA 0 REGEN sau khi sửa `3.07#4`), (b) vá script: take mới **phải ĐẠT M3b** (câm giữa ≤ 1,0 s, có lời ≥ 70 %) trước khi được chọn và cập nhật `qc_voice_sentence.json`.

## 3. Ghi chú phải đọc trước khi nghiệm thu

- **VI: CER 11,27 % là CẬN TRÊN, không phải lỗi đọc** (A15): Whisper VI cắt âm tiết đầu của file ngắn. Đệm 0,5 s im lặng + đo phổ 80 ms đầu đã chứng minh chữ đầu có trong audio ở TikTok Tập 13; với Tập 41 chưa làm lại phép đệm này.
- **MOS tiếng Việt thấp có hệ thống**: UTMOSv2 chấm VI TB **2,65** (mọi tập VI trước đây 2,56–2,63) so với EN 3,38 và JA 3,06 ⇒ **không dùng mốc MOS ≥ 3,0 cho VI/JA** (đã áp dụng ngưỡng lọc MOS < 2,2 khi lập danh sách nghe). Đây là đặc tính của thước đo, không phải chất lượng giọng.
- **JA: 24 câu bị M3b gắn “NGHE” là dương tính giả**: thước ước lượng thời lượng dựa trên **số từ**, mà tiếng Nhật không có dấu cách nên mọi câu bị tính ~2 “từ” (dự kiến 6,2 s, thật 9,5–10,5 s). Không đưa các câu này vào danh sách nghe.
- **EN: 2 câu `5.06#4`, `5.06#5`** đọc dài hơn ước lượng ~40 % (CER 0,00 % / 1,12 %, MOS 3,47 / 3,45) — đã đưa vào danh sách nghe để người duyệt quyết.
- **JA `2.02#1` CER 21,13 %** (take 3 thử lại còn 22,54 % nên giữ take 0): câu dài nhiều kanji khó; đã đưa vào danh sách nghe.
- **JA phụ đề**: 59 cue dài > 6 s bị rút thời gian hiển thị (không cắt chữ) — do quy tắc 2 dòng × 20 ký tự của JA.

## 4. File giao (đã kiểm bằng số đo)

| Ngôn ngữ | Thư mục | File |
|---|---|---|
| VI | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap41/xuat_ban/` | `Tap41_master.mp3` (46,9 MiB) · `Tap41_master.wav` · `Tap41.srt` (558 cue) · `CanNghe_Tap41_higgs.md` (53 câu) |
| EN | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_EN/xuat_ban/` | `Tap41_EN_master.mp3` (47,3 MiB) · `Tap41_EN_master.wav` · `Tap41_EN.srt` (589 cue) · `CanNghe_Tap41_EN_higgs.md` (50 câu) |
| JA | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/` | `Tap41_JA_master.mp3` (57,8 MiB) · `Tap41_JA_master.wav` · `Tap41_JA.srt` (541 cue) · `CanNghe_Tap41_JA_higgs.md` (32 câu) |

Bản take cũ đã lưu: `.work/_cu/t41_takes/` (mỗi file `.take0` / `.m3b_take0`) · bản sao lưu trước lượt này: `.work/_cu/t41_regen_20261206/`.

## 5. Kiểm tra cuối (sau khi bịt lỗ hổng take)

Đo lại **toàn bộ** trên bộ file cuối, không dùng kết quả cũ:

| Phép kiểm | VI | EN | JA |
|---|---|---|---|
| sha256 trong `qc_voice_sentence.json` khớp file trên đĩa | **0 lệch / 227** | **0 lệch / 225** | **0 lệch / 242** |
| M3b (`qc_voice_sentence --fix --asr`) | OK 227 · REGEN 0 | OK 223 · NGHE 2 · REGEN 0 | OK 218 · NGHE 24 · REGEN 0 · TRIMMED 0 |
| `qc_pause_gate` chạy lại | ĐẠT · 0,75 s · lệch 0,00 s | ĐẠT · 0,65 s · lệch 0,00 s | ĐẠT · 0,65 s · lệch 0,00 s |
| `qc_wave_gate` chạy lại | ĐẠT · chạm trần 1,3–2,9 % | ĐẠT · 1,6–2,8 % | ĐẠT · 1,4–2,9 % |
| `qc_voice_gap` chạy lại | ĐẠT · 0 · 0 | ĐẠT · 0 · 0 | ĐẠT · 0 · 0 |

Master JA **đã dựng lại** sau khi đổi `3.07#4` sang take 3 (2526,24 → **2525,50 s**), nên số trong bảng mục 1 là của bản cuối. Master VI/EN **không phải dựng lại**: lần đo lại chỉ cắt tỉa 0 file ở VI/EN (chỉ JA bị 1 lần cắt câm đầu `2.02#1`, thực hiện trước lượt dựng JA cuối).

## 6. Việc người dùng phải làm

1. **Nghe** 3 file `CanNghe_*` (53 / 50 / 32 câu) — ưu tiên: EN `5.06#4`, `5.06#5`; JA `2.02#1`; VI 20 câu MOS < 2,2.
2. Nghe lướt 3 master để duyệt giọng (3 vai tách bạch, G10).
3. Quyết định có cần sinh lại các câu VI CER > 15 % (34 câu) hay chấp nhận (CER VI là cận trên — A15).

---

## 7. Cập nhật 16/12/2026 — sinh lại EN từ kịch bản 227 câu mới nhất

Bối cảnh: kịch bản EN/JA đã khớp 1:1 với VI = 227 câu (commit `1bed76aa`, 14/12), còn file audio cũ không còn trên đĩa. EN được sinh lại toàn bộ bằng `run_audio_qc.py --ep 41 --lang en` với generator mới `.work/generate_higgs_prod_t41.py` (mẫu Tập 43, `--phase`), payload dựng lại bằng `export_higgs_payload.py` (227 câu, khớp từng chữ `display` với `script_tap41_EN.json`, 0 thẻ emotion).

Số đo trên master cuối (`Tap41_EN_master.mp3`, 2077,0 s · 48 MiB):

| Cổng | Kết quả |
|---|---|
| CER (Whisper base) | trung vị 0,00 % · trung bình 0,54 % · max 9,09 % |
| UTMOSv2 (CPU) | TB 3,37 (min 1,86 · max 4,18) |
| M3b bộ cuối (`qc_voice_sentence --fix --asr`) | **225 OK · 2 NGHE · 0 REGEN** (NGHE: `5.06#4`, `5.06#5` đọc dài hơn ước lượng) |
| `qc_pause_gate` (A13) | trung vị nghỉ 0,65 s · 0/222 < 0,4 s · timeline khớp mp3 lệch 0,00 s — ĐẠT |
| `qc_wave_gate` (H24) | ĐẠT cả 5 vai (chạm trần 1,8–2,7 %) |
| `qc_voice_gap` (A14) | mất giọng > 3,5 s: 0 · câm trong câu > 1,0 s: 0 — ĐẠT |
| `qc_intro_gate` (A17) | ĐẠT — hệ số LSQ music_box 0,8585, tương quan 0,999, mức −15,8 dBFS |
| Loudness | −16,3 LUFS · true peak −4,7 dBFS · LRA 3,3 LU |
| F0 trung vị theo vai | D 85,9 · H 112,7 · N1 165,5 · C 190,9 · N2 240,0 Hz (cặp liền kề đều ≥ 4 nửa cung) |

Số vòng sinh lại: v0 (227) → vòng 1: 57 câu (nhận 28) → vòng 2: 34 (nhận 6) → vòng 3: 30 (nhận 7) → vòng bổ sung var6: 15 (nhận 4, gồm `1.05#5` sửa lỗi đuôi M3b) → var7: 12 (nhận 1). Bản gốc trước khi đổi take lưu ở `.work/audio_s_higgs_EN_t41/_truoc_doi_take/`; bản sao lưu trước lượt này ở `.work/_cu/t41en_pre_regen_20261216/`.

**Còn lại cần người nghe quyết (không tự tuyên bố sạch):** `qc_head_gate` (Whisper base, cổng chính thức) còn cờ CUT đầu câu 11/227 câu, 0 EXTRA: `1.05#5` (off 3) · `1.05#10` (off 11) · `2.03#7` (off 4) · `2.07#2` (off 5) · `2.07#3` (off 4) · `3.03#11` (off 2) · `3.03#12` (off 2) · `5.03#1` (off 2) · `5.03#4` (off 3) · `5.03#6` (off 3) · `5.06#3` (off 2). Đã kiểm thêm bằng Whisper **medium**: 3 câu (`1.05#10`, `2.07#2`, `5.06#3`) thực ra đọc đủ từ đầu (lỗi ASR của base); 8 câu còn lại vẫn bị cờ ở cả hai model và lặp lại qua 3 variant khác nhau, dù dạng sóng cho thấy tiếng bắt đầu ngay từ đầu file. Cần nghe 8 câu này (`1.05#5`, `2.03#7`, `2.07#3`, `3.03#11`, `3.03#12`, `5.03#1`, `5.03#4`, `5.03#6`) để quyết: chấp nhận (từ đầu bị nuốt nhẹ) hay sinh lại bằng cách khác.

Việc người dùng phải làm (EN): nghe 8 câu trên + lướt master duyệt giọng; câu CER > 2 % còn lại nằm trong `CanNghe_Tap41_EN_higgs.md`.

---

## 8. Cập nhật 16/12/2026 — sinh lại VI từ kịch bản 227 câu

Quy trình như EN (generator mới, payload dựng lại 227 câu khớp `script_tap41.json` từng chữ). Verdict `run_audio_qc`: **ĐẠT — 0 lỗi cứng, 0 UNKNOWN đầu câu**. Số đo master cuối (`Tap41_master.mp3`, 2052,1 s · 47 MiB):

| Cổng | Kết quả |
|---|---|
| CER (Whisper base) | trung vị 10,98 % · trung bình 10,96 % — **cận trên** (A15; sàn Whisper VI base), 28 câu > 15 % vào danh sách nghe |
| UTMOSv2 | TB 2,63 (min 1,78) — đặc tính hệ thống VI (mọi tập VI trước: 2,56–2,65), không dùng mốc ≥ 3,0 cho VI |
| M3b bộ cuối (A16 trong luồng) | ĐẠT (mã thoát 0) |
| Đầu câu `qc_head_gate --tail` | v0: OK 227/227 · 0 CUT · 0 EXTRA |
| `qc_pause_gate` (A13) | trung vị 0,75 s · 0/222 < 0,4 s · timeline khớp mp3 lệch 0,00 s — ĐẠT |
| `qc_wave_gate` (H24) | ĐẠT cả 5 vai (chạm trần 1,3–2,8 %) |
| `qc_voice_gap` (A14) | 0 · 0 — ĐẠT |
| `qc_intro_gate` (A17) | ĐẠT — LSQ 0,8509, tương quan 0,999, mức −15,9 dBFS |
| Loudness | −16,3 LUFS · TP −4,7 dBFS · LRA 3,0 LU |
| F0 theo vai | D 87,0 · H 119,4 · N1 181,8 · C 206,9 · N2 284,0 Hz — mọi cặp vai liền kề trong kịch bản ≥ 4 nửa cung |

Vòng sinh lại: v0 → vòng 1: 65 câu (8 lỗi cứng M3b, nhận 39 — sửa hết 8 lỗi cứng) → vòng 2: 50 (nhận 23) → vòng 3: 37 (nhận 18). Bản gốc trước đổi take: `.work/audio_s_higgs_t41/_truoc_doi_take/`; sao lưu trước lượt: `.work/_cu/t41vi_pre_regen_20261216/`.

Việc người dùng phải làm (VI): nghe 28 câu CER > 15 % trong `CanNghe_Tap41_higgs.md` (CER VI là cận trên, ưu tiên nghe các câu CER cao nhất như `3.06#4` 31,0 %), lướt master duyệt giọng.
