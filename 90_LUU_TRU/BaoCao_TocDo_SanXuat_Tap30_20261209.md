# BÁO CÁO PHÂN TÍCH TỐC ĐỘ SẢN XUẤT — TẬP 30 (VI / EN / JA)

**Ngày:** 2026-12-09 · **Bộ phận:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · **Phạm vi:** toàn bộ thời gian chạy máy từ 00:14:55 đến 11:01:10 ngày 09/12/2026

---

## 1. Kết luận trong 1 phút

| Câu hỏi | Trả lời ngắn |
|---|---|
| Tổng thời gian chạy máy | **10 h 46 phút** (00:14:55 → 11:01:10), gồm 3 ngôn ngữ |
| Thời gian nằm ở đâu? | **86,9% trong suy luận Higgs** (9,26 h) · QC (Whisper/UTMOS/cổng) chỉ **13,0%** (1,40 h) · trộn master 1,7 phút |
| Chậm ở chỗ nào? | **Mỗi câu mất 21,0 s suy luận** — đây là tốc độ của Higgs v3 4B trên MLX, không phải lỗi dựng |
| Tại sao tốn nhiều hơn dự kiến? | **Cổng đầu câu cờ sai 74% ở tiếng Việt** ⇒ 867 lượt sinh lại (5,07 h) chỉ đổi được 143 câu |
| Mất thời gian do hệ thống | **21,9 phút** bị cắt bởi mốc 4 giờ của lệnh nền (VI vòng 3 sinh lại từ đầu) |
| Đã kiểm chứng cách sửa? | **Có** — đo lại cổng đầu câu trên cùng 240 file âm thanh với Whisper `small`: số câu bị cờ giảm **177 → 123**, chỉ tốn thêm 3,5 phút (mục 6.1.1) |

> **Kết luận cốt lõi:** thời gian không bị đốt ở khâu QC mà bị đốt ở **khâu sinh lại do cổng đầu câu kích hoạt quá nhiều với tiếng Việt**. Nếu sửa đúng chỗ này (mục 7), thời gian một tập 3 ngôn ngữ giảm từ **10,8 h → ~8 h** mà **không phải hy sinh câu nào đã đạt**.

---

## 2. Nguồn số liệu (tự tra từ log, không ước lượng)

| File log | Khoảng chạy | Nội dung |
|---|---|---|
| `.work/logs/run_audio_qc_t30_20261209_001455.log` | 00:14:55 → 04:14 | VI lượt 1 — **bị hệ thống cắt ở mốc 4 giờ** |
| `.work/logs/run_audio_qc_t30_20261209_041515.log` | 04:15:15 → 05:22 | VI lượt 2 — chạy tiếp từ state |
| `.work/logs/run_audio_qc_EN_t30_20261209_052256.log` | 05:22:56 → 08:20 | EN (chuỗi tự động) |
| `.work/logs/run_audio_qc_JA_t30_20261209_082044.log` | 08:20:44 → 08:57 | JA lượt 1 — dừng theo quyết định người dùng |
| `.work/logs/run_audio_qc_JA_t30_20261209_085722.log` | 08:57:22 → 11:01 | JA lượt 2 — chạy tiếp |

Cách đo:
- **Thời lượng pha:** dòng `■ <tên>: mã thoát N · X phút` trong log điều phối.
- **Thời gian suy luận từng câu:** trường `gen <X>s` do chính generator ghi ra từng câu ⇒ cộng lại không phụ thuộc log nào bị cắt.
- **Số lượt sinh lại:** đếm dòng `-> sX_YY_ZZ.wav` trong log.

---

## 3. Phân bổ thời gian theo pha

| Pha | VI | EN | JA | Tổng | % |
|---|---:|---:|---:|---:|---:|
| **Higgs gen (suy luận)** | 268,0 | 153,2 | 134,5 | **555,7 phút (9,26 h)** | **86,9%** |
| M3b (kiểm câu + ASR nhúng) | 10,2 | 5,1 | 4,9 | 20,2 phút | 3,2% |
| ASR Whisper (CER) | 7,9 | 3,6 | 3,9 | 15,4 phút | 2,4% |
| Cổng đầu câu | 5,9 | 2,5 | 2,6 | 11,0 phút | 1,7% |
| UTMOS (MOS) | 5,7 | 5,7 | 5,5 | 16,9 phút | 2,6% |
| A16 kiểm bộ cuối | 3,5 | 2,6 | 3,5 | 9,6 phút | 1,5% |
| Trộn + loudnorm + master | 3,3 | 3,4 | 4,0 | 10,7 phút | 1,7% |
| **Tổng đo được** | 307,0 | 177,2 | 158,9 | **643,1 phút (10,72 h)** | 99,5% |
| Chênh lệch so với wall-clock | | | | ~3 phút | 0,5% |

> **99,5% thời gian đã được quy định danh** — không có thời gian "chết" vô ích nào (không kẹt tiến trình, không chờ GPU rảnh).

---

## 4. Tốc độ suy luận — con số cốt lõi

| Chỉ số | Giá trị |
|---|---:|
| Tổng số lượt suy luận Higgs | **1.587 lượt** |
| Trung bình / câu | **21,0 s** |
| Trung vị | 20,5 s |
| p90 | 25,4 s |
| Lâu nhất | 123,0 s (1 câu JA) |
| Câu > 40 s | 9 lượt (0,6%) |
| Âm thanh đầu ra trung bình (VI) | 8,3 s/câu |
| **Tốc độ thực tế** | **0,39× thời gian thực** (chậm hơn phát thanh 2,6 lần) |

**Kết luận:** 1 câu 8 giây âm thanh cần 21 giây máy. Muốn nhanh hơn thì phải đổi đơn vị tính: tăng batch, hoặc **sinh ít câu hơn**. Hiện tại API `generate()` của `mlx_audio` xử lý **một câu mỗi lần gọi** (không có tham số batch) ⇒ hướng batch cần vá thư viện, rủi ro cao, chưa khuyến nghị.

---

## 5. Ngân sách lượt suy luận: 720 câu gốc → 1.587 lượt thực tế

| | VI | EN | JA | Tổng |
|---|---:|---:|---:|---:|
| Câu gốc (bắt buộc) | 240 | 240 | 240 | **720** |
| Lượt sinh lại vòng 1 / 2 / 3 | 185 / 160 / 147 | 80 / 69 / 61 | 100 / — | **802** |
| Lượt bị làm lại do bị cắt 4 h | 65 | — | — | **65** |
| **Tổng lượt** | **797** | **450** | **340** | **1.587** |
| Câu được thay bằng bản sạch hơn | 59 | 44 | 40 | **143** |
| **Tỷ lệ "trúng"** | 12,0% | 21,0% | 40,0% | **17,8%** |
| Cờ "đầu câu bị cắt" còn lại | 126/240 | 32/240 | 46/240 | — |

**Chi phí của phần sinh lại: 867 lượt × 21,0 s = 5,07 h (47% tổng thời gian) để đổi 143 câu.**
Hiệu quả biên giảm rõ theo từng vòng: VI vòng 3 sinh 147 lượt mới nhận được 12 câu (8,2%).

---

## 6. Năm nguyên nhân gốc (xếp theo mức ảnh hưởng)

### 6.1 — Cổng đầu câu cờ sai 74% ở tiếng Việt ⇒ kích hoạt sinh lại diện rộng *(ảnh hưởng lớn nhất)*

Cổng `qc_head_gate.py` cắt 2,5 s đầu file, đệm 0,7 s im lặng, Whisper chép đoạn crop rồi căn chỉnh bằng `difflib`; **offset ≥ 2 ký tự (chuẩn hoá) ⇒ kết luận "đầu câu bị cắt"**. Với tiếng Việt, Whisper Base đọc sai âm tiết đầu ⇒ offset vượt ngưỡng giả.

Kết quả đo trên bộ 240 câu gốc:

| Ngôn ngữ | CUT | OK | UNKNOWN | offset trung vị | CUT có offset ≤ 3 |
|---|---:|---:|---:|---:|---:|
| **VI** | **177 (74%)** | 62 | 1 | 4 | **84 (47%)** |
| EN | 50 (21%) | 190 | 0 | 4 | 20 (40%) |
| JA | 60 (25%) | 178 | 1 | 3 | 39 (65%) |

47% số câu bị cờ chỉ lệch **1–2 ký tự** trong chuẩn hoá ⇒ đây là **hội chứng đọc sai của Whisper Base**, không phải âm thanh bị cắt. Đối chiếu cùng cơ chế ở Tập 43: VI cờ 117/240.

Hệ quả: vòng 1 của VI phải sinh lại **185/240 câu** ngay từ đầu, dù chất lượng âm thanh gốc là tốt.

#### 6.1.1 — Phép đo kiểm chứng: đổi Whisper `base` → `small` trên **cùng 240 file âm thanh**

Đã chạy lại cổng đầu câu trên đúng bộ 240 câu gốc của VI với `--asr-model small` (kết quả: `.work/qc_head_gate_SMALL_t30_vi.json`, log `.work/logs/_headgate_small_vi.log`):

| Mô hình ASR của cổng đầu câu | OK | CUT | UNKNOWN | Thời gian đo | Số câu vòng 1 phải sinh lại |
|---|---:|---:|---:|---:|---:|
| `base` (hiện tại) | 62 (26%) | **177 (74%)** | 1 | 1,8 phút | **185 câu** |
| `small` (đo thử) | 116 (48%) | **123 (51%)** | 1 | 5,3 phút | **131 câu** |
| `small` + chỉ tính offset ≥ 4 | — | 74 | — | 5,3 phút | **~82 câu** |

**Bằng chứng rõ ràng:** *cùng âm thanh, chỉ đổi công cụ đo* ⇒ số câu bị cờ giảm **54 câu** (177 → 123), đồng thời chỉ tốn thêm **3,5 phút** cho cả tập. Cổng đầu câu dùng `base` là **nguyên nhân trực tiếp** của phần lớn thời gian lãng phí ở tiếng Việt, chứ không phải âm thanh có vấn đề.

Bản gốc `qc_head_gate.json` + `regen_head_ids.txt` của VI đã được **khôi phục nguyên trạng** sau phép đo (backup: `.work/_cu/t30_20261208_script/qc_head_gate_t30_vi_BASE.json.bak_20261209`).

### 6.2 — Lỗi "đầu câu bị cắt" bị xếp thẳng là **lỗi cứng** ⇒ bắt buộc sinh lại

Trong `run_audio_qc.py`, `problems()` gắn tiền tố `CỨNG đầu câu bị cắt` cho mọi verdict CUT, và `is_hard()` coi bất kỳ lý do nào có tiền tố `CỨNG` là lỗi cứng ⇒ **không tồn tại bậc trung gian "nghi vấn"**. Một phép đo sai của Whisper vì thế bị xử lý y như lỗi cắt thật, tốn nguyên một lượt sinh (21 s) cho mỗi câu.

### 6.3 — Tốc độ nền 21 s/câu *(giới hạn cứng của môi trường)*

Xem mục 4. Đây là tốc độ của Higgs v3 4B trên MLX; không sửa được bằng kỹ thuật phía kịch bản. Hệ quả: **mọi lần sinh thừa đều tốn 21 s**, nên giảm số lượt sinh thừa là đòn bẩy hiệu quả nhất.

### 6.4 — M7 cấm 2 tiến trình Higgs song song ⇒ 3 ngôn ngữ phải xếp hàng

Chuỗi thực thi bắt buộc: VI (00:14) → EN (05:22) → JA (08:20). GPU bị chiếm ~87% thời gian nên **chạy song song cũng không cải thiện** — vấn đề không phải hình học mà là **số lượt suy luận**. Việc chờ (nếu có) không đáng kể: không có bước nào bị chờ quá 1 phút.

### 6.5 — Mốc 4 giờ của lệnh nền cắt tiến trình

Lệnh nền của hệ thống bị cắt ở 14400 s ⇒ VI vòng 3 sinh được 65/147 câu rồi chết ⇒ lượt chạy lại bắt đầu lại từ đầu ⇒ **mất 21,9 phút suy luận**. Đã khắc phục bằng `nohup … & disown` + cơ chế state (chạy lại = chạy tiếp, không sinh lại câu đã có). Lượt JA lượt 1 dừng theo quyết định người dùng ⇒ **không mất lượt nào** (tự nối tiếp từ câu 93).

---

## 7. Đề xuất — 5 việc, theo thứ tự hiệu quả

| # | Việc | Căn cứ | Tiết kiệm ước tính | Rủi ro |
|---|---|---|---:|---|
| 1 | **Cổng đầu câu: dùng Whisper `small` thay `base`** (đã có sẵn `--asr-model`) | Đo kiểm chứng mục 6.1.1: CUT 177→123 trên **cùng âm thanh**, tốn thêm 3,5 phút/tập | Vòng 1 VI: 185→131 câu ⇒ **~54 lượt ≈ 19 phút**; tính cả vòng 2–3: **~50 phút** cho VI, cộng EN/JA | Thấp — chỉ đổi tham số |
| 2 | **Cổng đầu câu: chỉ tính offset ≥ 4 là lỗi cứng** (offset ≤ 3 ⇒ "nghi vấn", đưa vào bảng nghe tay) | 40–47% số câu bị cờ chỉ lệch 1–2 ký tự ⇒ Whisper đọc sai, không phải âm thanh bị cắt | Kết hợp #1: vòng 1 VI chỉ còn **~82 câu** thay vì 185 ⇒ **~103 lượt ≈ 36 phút** ở vòng 1; toàn VI: **~1,5 h** | Thấp — chỉ đổi cách phân loại |
| 3 | **Giới hạn 2 vòng multi-take** cho VI/EN (thay vì 3) | Vòng 3: VI nhận 12/147 (8,2%), EN nhận 9/61 (14,8%) | **~1 h** | Trung bình — thêm 15–20 câu cờ cho nghe tay |
| 4 | **Giữ cách chạy `nohup` tách rời** | Mốc 4 h đã làm mất 21,9 phút | 21,9 phút/lần | Không có |
| 5 | **Batch nhiều câu/lần** | `mlx_audio` không có tham số batch | 3–5× *nếu vá được* | **Cao** — cần vá thư viện, chưa khuyến nghị |

**Kịch bản sau khi áp dụng #1 + #2 + #3:** 10 h 46 phút → **~7,5–8,0 h** cho một tập 3 ngôn ngữ, trong đó số câu đạt chất lượng **không giảm** (chỉ chuyển câu "nghi vấn" từ tự động-sinh-lại sang danh sách nghe tay). Nếu chỉ áp dụng #1 + #2: **~9,0 h**.

> **Lưu ý (L4):** mục 1 và 2 sửa **script dùng chung** (`qc_head_gate.py`, `run_audio_qc.py`) ⇒ theo L9 phải **kiểm hồi quy Tập 01** trước khi áp dụng, và cần **người dùng duyệt** vì đổi tiêu chuẩn "đầu câu bị cắt" ảnh hưởng mọi tập từ nay.

---

## 8. Những thứ KHÔNG phải nguyên nhân (để không đi sai hướng)

| Nghi vấn | Số liệu | Kết luận |
|---|---|---|
| QC (Whisper/UTMOS) chậm | 1,40 h / 10,72 h = 13% | Không phải nút thắt |
| Trộn + loudnorm chậm | 10,7 phút cho 3 tập | Không đáng kể |
| Bị kẹt 2 tiến trình Higgs / chờ GPU | Không có bước nào chờ > 1 phút | Không xảy ra |
| Rò rỉ RAM / nạp lại model | Nạp model 12 s × 13 lần = 2,6 phút | Không đáng kể |
| M1 (pre-encode giọng mẫu) chưa áp dụng | Đã áp dụng (1 lần/vai) | Không phải nguyên nhân |
| Payload sai ⇒ sinh lại | Payload 3 ngôn ngữ 0 diff sau khi vá | Không phải nguyên nhân |

---

## 9. Bài học (L6)

1. **Trong sản xuất audio, phép đo QC sai tiêu chuẩn tốn kém hơn nhiều lần so với thiếu phép đo.** Cổng đầu câu cờ sai 74% ở tiếng Việt đã đốt 5,07 h suy luận vô ích — lớn hơn toàn bộ thời gian QC (1,40 h) gấp 3,6 lần.
2. **Tốc độ sinh là hằng số kỹ thuật, không phải biến số.** 21 s/câu là chi phí cố định ⇒ mọi quyết định tối ưu phải bắt đầu từ "sinh bao nhiêu câu", không phải "đo cho khéo".
3. **Một lỗi phân loại (lỗi cứng) đẩy chi phí lên gấp bội.** Cần bậc trung gian "nghi vấn" cho các phép đo xác định sai.
4. **Phải tách "cổng đo" khỏi "cổng quyết định".** `qc_head_gate.py` (đo) đang gắn thẳng `CỨNG` (quyết định) — mọi cải tiến về độ nhạy của phép đo sẽ tự động biến thành tăng tốc độ sản xuất.
5. **Mọi phép đo trên tiếng Việt bằng Whisper Base phải được hiểu là "có sai số lớn"** khi dùng để quyết định tự động (sàn CER ~11% ở Tập 30, ~10% ở Tập 43).
6. **Cơ chế state + `nohup` tách rời cứu được toàn bộ lượt làm lãng phí**: 2 lần khởi động lại (VI, JA) đều nối tiếp đúng chỗ, không sinh lại câu đã hoàn tất.
