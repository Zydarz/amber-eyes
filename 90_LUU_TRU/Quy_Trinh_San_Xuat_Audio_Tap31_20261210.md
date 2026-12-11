# QUY TRÌNH SẢN XUẤT AUDIO TẬP 31 (VI / EN / JA) — Higgs Audio v3 trên Mac (MLX)

Tài liệu này ghi lại **đúng quy trình đã chạy thật** cho Tập 31 trong lượt sản xuất
09–10/12/2026, kèm thời gian thực tế đo được và **chỉ ra chính xác bước nào gây
lỗi / làm chậm**. Viết theo L6 (ghi lại mọi quyết định và bài học trong lượt làm).

Nguồn: commit `8e3f3dce` (bộ điều phối `run_audio_qc.py`) · `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` §7.

---

## 1. Trước khi chạy — 5 bước chuẩn bị (làm 1 lần cho cả 3 ngôn ngữ)

| # | Việc | Lệnh / công cụ | Kiểm tra |
|---|---|---|---|
| 1 | Bảng gán vai riêng của tập | `.work/g9_role_map_t31.json` + `_EN_t31` + `_JA_t31` | clip tồn tại trong `assets/voice_ref_voxcpm2*` / `dataset_voxcpm2_{en,ja}` |
| 2 | File diễn xuất & nhịp nghỉ | `python3 .work/make_acting_tap31.py` | `qc_pause_gate.py --pre` → ĐẠT (100 % câu có nghứ, 0 mã lạ) |
| 3 | Bảng âm thanh | `python3 .work/make_sfx_tap31.py` | mọi file SFX tồn tại |
| 4 | Payload lời đọc | `AE_EP=31 AE_LANG=xx python3 .work/export_higgs_payload.py` | `--check` ⇒ 0 sai lệch role/text/display |
| 5 | Script sinh có `--phase` | `.work/generate_higgs_prod_t31.py` | `run_audio_qc.py` **DỪNG** nếu thiếu `--phase` |

> **Bẫy đã gặp (sửa lượt này):** script sinh cũ trỏ `higgs_paths.ROLE_MAP` (bảng gán vai
> **chung** của Tập 26–29) ⇒ gán sai N1/N2. Phải trỏ bảng riêng `_t31`.

---

## 2. Quy trình sản xuất — 1 lệnh, 8 bước

```
python3 .work/run_audio_qc.py --ep 31 --lang vi|en|ja --notify
```

Bộ điều phối tự chạy 8 bước, **mỗi bước là 1 tiến trình riêng** (M2: không nạp
Higgs + Whisper + UTMOS cùng lúc trên máy 16 GB).

| # | Bước | Lệnh thực thi | Nhiệm vụ | Exit |
|---|---|---|---|---|
| 1 | `gen v0` | `generate_higgs_prod_t31.py --phase gen` | Nạp Higgs, **pre-encode giọng mẫu 1 lần/vai** (M1), sinh N câu. Seed = `sha256(mã câu \| vai \| file mẫu \| 0.8 \| variant)` | 0 |
| 2 | `M3b bộ gốc` | `qc_voice_sentence.py --fix --asr` | Cắt câm đầu/đuôi (M3), đo "có lời %", câm giữa → verdict **OK / NGHE / TRIM / REGEN** | 1 = trượt |
| 3 | `ASR bộ gốc` | `generate_higgs_prod_t31.py --phase asr` | Whisper base, **CER từng câu** → `higgs_cer_rows_<TAG>.json` | 0 |
| 4 | `ĐẦU bộ gốc` | `qc_head_gate.py --tail --cer-rows` | Cắt 2,5 s đầu + đệm 0,7 s, Whisper chép, căn chỉnh `difflib` → **OK / UNKNOWN / CUT / EXTRA** | 1 = trượt |
| 5 | **Vòng 1→3** | `gen --regen … --variant N --out-dir …_varN` → M3b → ASR → ĐẦU → **chọn take** | Sinh lại câu lỗi, chọn take sạch, sao lưu bản gốc (L5) | 0 |
| 6 | `A16` | `qc_voice_sentence.py --fix --asr` trên **bộ file cuối** | Đo lại M3b sau khi đổi take | 1 = trượt |
| 7 | `UTMOS` | `generate_higgs_prod_t31.py --phase utmos` | Đo MOS (UTMOSv2) | 0 |
| 8 | `finalize` | `build_audio3.py` → `subtitles.py` | Dựng timeline, trộn master, loudnorm −16 LUFS, stems, phụ đề, EBUR128, bảng nghe | 0 |

**Điều kiện nhận take** (bước 5, trong `run_audio_qc.py::decide`):
`M3b ≠ REGEN` **VÀ** `đầu câu = OK` **VÀ** (nếu câu gốc chỉ lỗi CER thì) `CER take < CER gốc`.

**Sau bước 8 — 4 cổng QC bắt buộc** (chạy tay, ngoài runner):

| Cổng | Lệnh | Kiểm tra | Exit |
|---|---|---|---|
| A17 | `qc_intro_gate.py` | Nhạc intro music box 0–22,41 s còn trong master | 1 = TRƯỢT ⇒ DỪNG |
| A14 | `qc_voice_gap.py` | 0 khoảng mất giọng > 3,5 s · 0 khoảng câm trong câu > 1,0 s | 1 = TRƯỢT ⇒ DỪNG |
| H24 | `qc_wave_gate.py` | Sóng giọng trên badge: chạm trần ≤ 10 % · lệch chuẩn ≥ 0,15 · p95 ∈ [0,6; 1,0] | 1 = TRƯỢT |
| A13 | `qc_pause_gate.py` | Trung vị nghỉ ≥ 0,60 s · < 0,40 s ≤ 25 % · timeline ≡ master ± 0,05 s | 1 = TRƯỢT |

---

## 3. Thời gian thực tế đo được (phút)

| Bước | VI (242 câu) | EN (249 câu) | JA (279 câu) |
|---|---:|---:|---:|
| 1 · gen v0 | **99,6** | **108,1** | **118,5** |
| 2 · M3b bộ gốc | 3,3 | 2,7 | 4,9 |
| 3 · ASR bộ gốc | 2,6 | 2,2 | 3,1 |
| 4 · ĐẦU bộ gốc | 1,7 | 1,6 | 1,8 |
| 5 · vòng 1 (gen) | **79,8** | **30,2** | **34,9** |
| 5 · vòng 1 (M3b+ASR+ĐẦU) | 6,9 | 2,3 | 4,3 |
| 5 · vòng 2 (gen) | **69,2** | **21,6** | **28,9** |
| 5 · vòng 2 (M3b+ASR+ĐẦU) | 5,3 | 1,5 | 2,6 |
| 5 · vòng 3 (gen) | **55,3** | **19,2** | **23,5** |
| 5 · vòng 3 (M3b+ASR+ĐẦU) | 4,2 | 1,8 | 2,2 |
| 6 · A16 | 3,5 | 2,8 | 4,1 |
| 7 · UTMOS | 7,5 | 6,3 | 8,3 |
| 8 · finalize | 4,5 | 4,4 | 4,5 |
| **Tổng** | **5 h 52** | **3 h 25** | **4 h 01** |

**Chi phí bị dồn vào bước 5 (multi-take):**

| | VI | EN | JA |
|---|---:|---:|---:|
| Số câu sinh lại (3 vòng) | 186 + 162 + 140 = **488** | 71 + 56 + 51 = **178** | 85 + 65 + 61 = **211** |
| Phút sinh lại | **204,3** (69 % tổng) | **71,0** (35 %) | **87,3** (36 %) |
| Tỉ lệ cờ "đầu câu bị cắt" ở bộ gốc | **75,6 %** (183/242) | 28,5 % (71/249) | 20,9 % (59/283) |

⇒ **Bước 5 ở tiếng Việt tốn 204 phút — gần 3,5 giờ — chỉ để đổi 55 câu.**

---

## 4. Bước nào gây lỗi / làm chậm — phân tích

### 4.1. Lỗi THẬT do dữ liệu đầu vào (không phải quy trình) — đã sửa

Markdown JA có 4 dòng `**[Pause 1.5s – …]**` nằm **giữa** các khối thoại — là **chỉ dẫn
sân khấu**, không phải lời đọc. Bản VI/EN biểu diễn đúng 4 mốc đó bằng element `[NGHI]`
(1.03 · 2.04 · 3.04 · 5.03 — 1,5/1,2/1,5/1,5 s). Khi tách JSON, 4 dòng bị **nuốt vào mảng
`sentences`** ⇒ Higgs đọc thành:

| Câu | Thời lượng | Khung có tiếng | Hậu quả |
|---|---:|---:|---|
| 1.02#14 | 3,20 s | 81 % | tiếng rác trong master |
| 2.03#8 | 18,36 s | 4 % | **hố câm 18 s** → A14 trượt |
| 3.02#16 | 5,16 s | 75 % | tiếng rác |
| 5.02#7 | 5,72 s | 63 % | tiếng rác |

**Cách sửa đã áp dụng:** bỏ 4 câu chỉ dẫn khỏi JSON (0 câu thoại nào bị đổi lời/vai).
Khoảng lặng tự nhiên giữa 2 element = 0,80 s + 0,70 s = **1,50 s** ⇒ khớp thời lượng
1,2–1,5 s mà chỉ dẫn yêu cầu. Bản gốc: `.work/_cu/t31_20261210/`.

> **Bài học:** quy trình KHÔNG kiểm tra được "câu này có phải lời đọc không".
> Cần một bước **tiền kiểm** cho kịch bản: loại các câu dạng `[…]` / `（…）` khỏi tập
> lời đọc (tương tự G7 đã làm cho dấu ngoặc ngoại ngữ).

### 4.2. Lỗi THẬT trong âm thanh — đã sửa

Câu JA `1.02#7` (bản gốc): 15,92 s với **hố câm 4,5 s giữa câu** → A14 trượt.
Take dự phòng ở `var1` sạch (11,56 s · câm dài nhất 0,4 s · M3b = OK) ⇒ đã thay,
bản gốc sao lưu `_truoc_doi_take/vong4/`.

### 4.3. Lỗi "GIẢ" của cổng đầu câu — nguyên nhân làm chậm lớn nhất

`qc_head_gate.py` cắt **2,5 s đầu** file, đệm 0,7 s im lặng, Whisper base chép lại,
rồi căn chỉnh chuỗi. Lệch ≥ 2 ký tự (sau chuẩn hoá) ⇒ **CUT**.

Vấn đề: **1 lỗi phiên âm ở ký tự thứ 2–5 đẩy vị trí khớp ra khỏi đầu** ⇒ cờ CUT dù
âm thanh rất tốt. Ví dụ thật ở JA `1.02#7`:

| Kịch bản | Whisper chép | Offset | Kết luận |
|---|---|---:|---|
| 事案発生から十ヶ月もの間… | ヤン発生から10ヶ月もの間… | 2 | CUT (giả) |

Cùng cơ chế đã được ghi nhận ở Tập 30 (177/240) và Tập 43 (117/240) — **không phải lỗi
mới**, nhưng quy trình hiện tại **phản ứng bằng cách sinh lại hàng loạt**.

Hệ quả: ở VI, 75,6 % câu bị cờ ⇒ 3 vòng sinh lại (488 lượt, 204 phút) chỉ để đổi được
**55 câu** (11 %).

### 4.4. Lỗi của tôi (đã sửa)

`generate_higgs_prod_t31.py` — gõ sai `wf.setsamprate(sr)` thay vì `setframerate` ⇒
vòng 1 vỡ sau 5,3 phút (chỉ lộ ở nhánh cắt đuôi câm M3).

---

## 5. Đề xuất sửa quy trình (4 điểm, xếp theo lợi ích)

| # | Đề xuất | Lợi ích đo được | Rủi ro / ghi chú |
|---|---|---|---|
| **1** | **Cổng đầu câu dùng `faster-whisper-small`** (đã có sẵn cache ở `~/.cache/huggingface/hub/models--Systran--faster-whisper-small`) | Giảm mạnh tỉ lệ cờ CUT giả ở VI (75 % → dự kiến < 35 %) ⇒ rút bước 5 của VI từ **204 phút xuống ~40–60 phút** | `qc_head_gate.py` là script **dùng chung** ⇒ phải hồi quy Tập 01 trước (L9). Chỉ thêm tham số `--asr-model small` (đã có sẵn trong CLI), không sửa thuật toán |
| **2** | **Tiền kiểm kịch bản**: loại câu dạng chỉ dẫn `[…]` khỏi tập lời đọc | Chặn lỗi 4.1 trước khi sinh ⇒ không phải dựng lại master 2 lần (tiết kiệm ~50 phút cho JA) | Cần thêm bước vào quy trình dùng chung (L9) hoặc kiểm trong `export_higgs_payload.py` |
| **3** | **Hạ số vòng multi-take theo tỉ lệ lỗi**: `--rounds 1` khi tỉ lệ CUT < 40 %, `--rounds 3` khi ≥ 60 % | EN/JA (CUT 28 %/21 %) chỉ cần 1–2 vòng ⇒ tiết kiệm ~25 phút/ngôn ngữ | Giảm số câu được thay ⇒ danh sách nghe tay dài hơn |
| **4** | **Ghi rõ "đầu câu cờ" là CẢNH BÁO, không phải LỖI CỨNG**, và tách khỏi danh sách lỗi cứng trong `ketqua.md` | Người duyệt nhìn đúng mức độ nghiêm trọng (Tập 30 vẫn ghi 126 câu là "lỗi cứng" dù đó là cờ giả) | Chỉ đổi cách **báo cáo**, không đổi hành vi cổng |

> Cả 4 đề xuất đều **không nằm trong phạm vi yêu cầu hiện tại** (sinh audio Tập 31).
> Tôi chưa tự ý sửa script dùng chung. Nếu bạn đồng ý, tôi làm theo thứ tự 1 → 2 và hồi
> quy Tập 01 trước khi áp dụng (L9).

---

## 6. Trạng thái thành phẩm Tập 31 (sau lượt 09–10/12/2026)

| | VI | EN | JA |
|---|---|---|---|
| Câu | 242 | 249 | 279 (đã bỏ 4 chỉ dẫn) |
| Master | `Tap31_master.mp3` | `Tap31_EN_master.mp3` | `Tap31_JA_master.mp3` |
| Thời lượng | 2248,9 s | 2262,7 s | 2662,4 s |
| Loudness / TP | −16,2 LUFS · −1,7 dBFS | −16,2 LUFS · −1,7 dBFS | −16,2 LUFS · −1,7 dBFS |
| CER median | 9,19 % | 0,00 % | 7,25 % |
| UTMOS TB | 2,61 | 3,42 | 2,93 |
| G9 | ✅ ĐẠT | ⚠ 1 cặp (N1→C 0,53 nc — đã chốt) | ✅ ĐẠT |
| A13 · A14 · A17 · H24 | ✅ ĐẠT | ✅ ĐẠT | xem báo cáo cuối |
| Bảng nghe tay | `CanNghe_Tap31_VI_higgs.md` | `CanNghe_Tap31_EN_higgs.md` | `CanNghe_Tap31_JA_higgs.md` |
