# BÁO CÁO CẬP NHẬT SPEC AUDIO CLIP — TIKTOK TẬP 06 · KỊCH BẢN V2

*Ngày: 30/11/2026 · Phạm vi: `SPEC_AUDIO_CLIP_TAP06.json` ở `Tap06/` · `Tap06_EN/` · `Tap06_JA/`
*Người thực hiện: MCode (theo quyết định của Wisht — "Cập nhật spec sang v2")*
*Báo cáo ảnh nền liên quan: `BAO_CAO_ANH_NEN_DOC_TAP06_V2_20261130.md`*

---

## 1. Tóm tắt

| Hạng mục | Trước (v1) | Sau (v2) |
|---|---|---|
| Số clip | 5 | 5 |
| Tổng câu thoại | **45** (8/9/9/9/10) | **50** (10 câu/clip) |
| Số nền dọc dùng | 26 | **23** (đúng bộ nền v2 đã QC) |
| Thời lượng ước tính/clip | 72–78 s | **52–64 s** (đúng mục tiêu 45–65 s) |
| Key `overlays` | có (5 thẻ chữ/clip) | **không** — H26: khung hình không chữ burn-in |
| Schema dòng | `clip_line_id`, `speed_offset`, `pause_after_s`, `src_script` | giữ nguyên **+ thêm** `id`, `speed`, `pause_after`, `source` (khớp quy ước Tap05) |
| QC tổng | — | **0 lỗi** (6 nhóm kiểm × 3 ngôn ngữ) |

---

## 2. Cấu trúc spec v2

**Cấp file:** `_readme` · `_episode` · `_language` · `_version` (`"v2"`) · `_title` ·
`_source_plan` · `_measured_rates` · `_clips_summary` · `clips`

**Cấp clip:** `title` · `theme` · `signs` · `est_duration_s` · `total_est_duration_s` ·
`bgm` · `bgm_desc` · `sfx` · `lines` — **không có `overlays`**

**Cấp dòng (mỗi câu):**

```json
{
  "id": "TK1.01#1",          "role": "H",           "emotion": "neutral",
  "speed": -0.02,            "pause_after": 0.4,   "bg": "tk06_clown_mirror_chiaroscuro",
  "motion": "push",          "text": "…",           "source": "hook",
  "clip_line_id": "TK1.01#1","speed_offset": -0.02, "pause_after_s": 0.4,
  "src_script": "hook",      "est_duration_s": 6.21
}
```

> **Vì sao giữ cả 2 bộ tên field?** Script cũ đọc `clip_line_id` / `speed_offset` / `pause_after_s` /
> `src_script`; script mới (Tap05) đọc `id` / `speed` / `pause_after` / `source`. Giữ cả hai ⇒
> **không phải sửa consumer nào**, không rủi ro hồi quy. Kiểm tra tương thích: mục 5.

**Công thức thời lượng** (giữ đúng công thức của builder v1 `_build_tk_tap06.py`):

```
est_duration_s = units × rate[vai] + pause_after_s
VI/EN: units = số từ (VI có đổi số → chữ trước khi đếm)
JA:    units = số ký tự bỏ khoảng trắng
rate: đo từ timeline_s_t06.json / _EN_ / _JA_ (master Tập 06) — H 0.3012 · D 0.2647 · C 0.2363 (VI)
```

⚠️ `est_duration_s` của bản v2 là **ƯỚC LƯỢNG** — audio bản 2 chưa được đọc giọng. Sau bước TTS
phải đo lại từ timeline thật.

---

## 3. Chênh lệch so với bản v1

| Nội dung | Chi tiết |
|---|---|
| **5 câu mới** | `TK1.01#9`, `TK1.01#10`, `TK2.01#10`, `TK3.01#10`, `TK4.01#10` |
| **18 câu đổi nền** | theo bảng md v2 — spec nay khớp **100 %** bảng kế hoạch |
| **3 nền không còn dùng** | `tk06_deserted_parking_lot_snow`, `tk06_handcuff_trick_demonstration`, `tk06_redflag_charity_facade` — **vẫn còn trên đĩa, chưa xoá** |
| **TK5 viết lại hoàn toàn** | v1: "4 bài học cảnh báo đỏ sinh tồn" (10 câu) → v2: "Nạn nhân thứ ba mươi tư" (10 câu, BGM đổi `bgm_cellar_wind` → `bgm_piano_warm`) |
| **TK4 viết lại** | v1: "Hai mươi sáu bí mật dưới nền nhà…" → v2: "Ngủ say trên 26 thi thể…" |
| **Chỉ dấu tâm lý TK5** | v1 `[10]` → v2 `[4, 10]` (thêm #4 — thái độ trước bản án) |
| **Thẻ chữ trên hình** | v1 có 5 thẻ/clip → v2 **bỏ hết** (H26) |

---

## 4. QC — 0 lỗi

| Cổng | Kết quả |
|---|---|
| **A. Spec ↔ md** | 3 ngôn ngữ × 5 clip × 10 câu × 9 field (`id`, `role`, `emotion`, `speed`, `pause_after`, `bg`, `motion`, `text`, `source`) → **0 lệch** |
| **B. Cấu trúc** | 5 clip × 10 câu = 50 câu · id liên tục `TK{n}.01#{1..10}` · **0 lỗi** |
| **C. Nền + H22** | 23 nền · **100 % có file** `assets/bg/*.png` · H22 theo clip (≤ 3 shot, ≤ 30 s) → **0 vi phạm** |
| **D. Schema** | **0** key `overlays` · đủ field mới + cũ · alias tương thích consumer khớp 150/150 câu |
| **E. Thời lượng** | công thức `units × rate + pause` khớp **150/150 câu** · mọi clip trong 40–70 s |
| **F. Đồng bộ 3 ngôn ngữ** | VI ≡ EN ≡ JA về `id` / `bg` / `motion` / `role` / `pause_after` (50 dòng) |
| **QC ngôn ngữ** | G1 (không `...`) ✓ · G3 (cảm xúc an toàn) ✓ · G4 (speed −0.06…+0.02) ✓ · V9 ✓ · ngoặc kép VI cân ✓ · JA: **0** chữ Trung-only (blocklist thực tế 55 chữ) · **0** chữ Hàn |
| **QC nền (chạy lại)** | 23/23 nền 1080×1920 · 0 vi phạm ngưỡng chữ · 23 token / 0 ngoài danh sách / 0 thiếu file ở cả 6 file md + spec |
| **Tương thích consumer** | 4 consumer (TTS · master audio · timeline · video) đọc được spec v2 ở cả 3 ngôn ngữ → **0 lỗi** |

**Lệnh chạy lại được:**
```powershell
py -3 .work/_build_tk_tap06_v2.py            # sinh lại spec v2 (tự backup trước khi ghi)
py -3 .work/_tk_qc_spec_t06_v2.py           # cổng QC spec (A-F)
py -3 .work/_tk_qc_lang_t06_v2.py           # audit ngôn ngữ
py -3 .work/_tk_qc_consumer_t06_v2.py       # tương thích consumer
py -3 .work/_tk_qc_bg_t06_v2.py             # QC nền + token + H22
```

---

## 5. Chuỗi phụ thuộc — đã xác minh

```
SPEC_AUDIO_CLIP_TAP06.json  (v2 — mới)
        ↓  _tk_asr_timeline_t05.py   (đọc clips[cid].lines → bg, motion, text, pause)
timeline_tk{n}.json          (nguồn lấy `bg` khi dựng video)
        ↓  _build_tk_tap05_video_notext.py
assets/bg/<bg>.png  →  TK{n}_video.mp4 (1080×1920, logo H29, không chữ burn-in)
```

Với spec v1 ⇒ video sẽ chạy **nền v1** và thiếu 5 câu. Với spec v2 ⇒ đúng 23 nền v2, đủ 50 câu.

**Consumer đọc field nào (đã kiểm, không sửa gì):**

| Script | Field đọc | Có trong v2? |
|---|---|---|
| `generate_higgs_prod_tk05_all.py` | `clip_line_id\|id`, `role\|vai`, `text`, `pause_after_s\|pause_after`, `emotion`, `speed_offset\|speed` | ✓ cả hai |
| `build_tiktok_master_audio_tk05.py` | `clip_line_id\|id`, `pause_after_s\|pause_after` | ✓ cả hai |
| `_tk_asr_timeline_t05.py` | `clip_line_id` (setdefault từ `id`), `text`, `bg`, `motion`, `role`, `pause_after_s\|pause_after` | ✓ |
| `_build_tk_tap05_video_notext.py` | `bg` + `motion` (qua timeline) | ✓ |

---

## 6. Quyết định đã áp dụng (L6)

| # | Quyết định | Lý do |
|---|---|---|
| 1 | **Bỏ `overlays`** khỏi spec v2 | H26 — khung hình không có chữ burn-in; giống Tap05 mới nhất |
| 2 | **Bỏ `overlays` ⇒ sửa `_build_tk_tap06.py:625`** thành `s_info.get("overlays", [])` | nếu không, script v1 sẽ `KeyError` khi đọc spec v2 |
| 3 | **Chặn `_build_tk_tap06.py`** (exit 1 trừ khi `--force-v1`) | script v1 sinh lại md + spec từ `CLIPS_DEF` hard-code ⇒ chạy lại sẽ **ghi đè bản 2**. Đã kiểm: sau khi chặn, md + spec v2 giữ nguyên |
| 4 | **Giữ cả 2 bộ tên field** (cũ + mới) | không phải sửa consumer nào; an toàn hồi quy |
| 5 | **Sinh spec từ bảng md** bằng script mới `_build_tk_tap06_v2.py` | md là nguồn sự thật của kịch bản v2; tránh lệch md ↔ spec |
| 6 | **3 nền thừa giữ nguyên trên đĩa** | xoá file không khôi phục được; user chưa chốt |
| 7 | **Backup trước khi ghi đè** | L5 — `.work/_cu/spec_tk06_v2_20261130_1900/` (3 file spec v1) |

---

## 7. Ghi chú cần bạn (QC) xem

### 7.1. G6 — 34/50 câu v2 không còn nguyên văn master (đúng theo thiết kế, nhưng nên biết)

Luật G6 nói lời đọc phải khớp từng chữ với kịch bản gốc. Kịch bản v2 **viết lại súc tích** ⇒ 34/50 câu
không còn nguyên văn câu master (16/50 câu hook + CTA không có câu gốc để đối chiếu). Đây là hệ quả
cố ý của bản v2 (rút gọn còn ~60 % độ dài câu v1), **không phải lỗi**. Cột `source` trong spec giữ
mã câu master để tra ngược — nhưng vì text đã viết lại nên `source` giờ là **con trỏ truy vết**,
không còn là khóa đối chiếu từng chữ.

### 7.2. ⚠️ 4 mã nguồn của TK5 không tồn tại trong master (cần bạn chốt)

| Câu | `source` trong md v2 | Mã master thật của nội dung tương ứng |
|---|---|---|
| `TK5.01#2` | `4.14#1` | `4.11#1` (+ `4.11#2` — "Bác bỏ hoàn toàn yêu cầu tuyên vô tội vì lý do tâm thần") |
| `TK5.01#3` | `4.14#3-4` | `4.11#3` + `4.11#4` (tuyên có tội 33 vụ · án tử hình) |
| `TK5.01#4` | `5.01#1` | `5.02#1` (14 năm ở Menard, không xin lỗi) |
| `TK5.01#5` | `5.01#3` | `5.02#3` (hơn 2 nghìn tranh Pogo đấu giá) |

Master Tập 06 **không có** hồi `4.14` và `5.01` (hồi 4 có `4.02`…`4.11`, hồi 5 có `5.02`…`5.06`).
⇒ 4 mã này trong **bảng md v2** là mã không tồn tại (có vẻ lệch số khi viết tay). Nội dung câu thoại
vẫn **đúng sự thật** (đã đối chiếu master ở bảng trên) — chỉ có mã trỏ sai.

**Tôi KHÔNG tự sửa** vì: (a) bảng md là nguồn sự thật đã duyệt, (b) `source` dùng để tra ngược,
đổi mã cần bạn xác nhận. Nếu bạn chốt sửa, chỉ cần sửa 4 ô `Source` trong 3 file md
(`Tap06`/`Tap06_EN`/`Tap06_JA`) rồi chạy lại `py -3 .work/_build_tk_tap06_v2.py`.

### 7.3. Con số trong lời đọc VI (K7)

5 câu có chữ số Arabic: `29 bí mật` · `6 tháng 5 năm 1978` · `26 thi thể` ·
`12 tháng 3 năm 1980` · `10 tháng 5 năm 1994`. Luật K7 ưu tiên viết bằng chữ, **nhưng** script TTS
tự đổi số → chữ khi đọc (G11), và câu gốc master cũng viết số theo kiểu này
(ví dụ `4.11#1`: "Ngày 12 tháng 3 năm 1980…"). ⇒ **giữ nguyên, không vi phạm**. `est_duration_s`
đã tính sau khi đổi số → chữ nên thời lượng ước lượng vẫn đúng.

### 7.4. `Caption_TK*.txt` và `MoTa_*.txt` vẫn là bản v1

15 file mô tả/caption (5 clip × 3 loại × VI) **chưa** cập nhật theo kịch bản v2 — chúng vẫn mô tả
TK5 là "4 bài học cảnh báo đỏ sinh tồn". Việc này **ngoài phạm vi** yêu cầu "cập nhật spec", tôi
không tự sửa (L4). Cần bạn chốt có cập nhật luôn không.

---

## 8. File liên quan

| File | Vai trò |
|---|---|
| `.work/_build_tk_tap06_v2.py` | **builder spec v2** — parse md → spec (tự backup trước khi ghi) |
| `.work/_tk_qc_spec_t06_v2.py` | cổng QC spec (A: spec↔md · B: cấu trúc · C: nền+H22 · D: schema · E: thời lượng · F: đồng bộ 3 NN) |
| `.work/_tk_qc_lang_t06_v2.py` | audit ngôn ngữ (G1/G3/G4/G6/V9/ngoặc/kanji-Trung/Hàn) |
| `.work/_tk_qc_consumer_t06_v2.py` | kiểm 4 consumer đọc được spec v2 (không gọi TTS) |
| `.work/_tk06_check_sources.py` | đối chiếu 50 mã nguồn với master (tìm ra mục 7.2) |
| `.work/_tk06_trace_sources.py` | truy nguồn 4 mã treo → câu master thật |
| `.work/_build_tk_tap06.py` | builder **v1** — đã **chặn** (exit 1) trừ khi `--force-v1` |
| `.work/_cu/spec_tk06_v2_20261130_1900/` | **backup 3 file spec v1** (L5) |

> Media (`assets/bg/`) **không** commit theo L10 — chỉ commit tài liệu + code + config.

---

## 9. Việc còn lại

| Việc | Trạng thái |
|---|---|
| Spec v2 (VI/EN/JA) | ✅ xong — 0 lỗi QC |
| Xoá / giữ 3 nền thừa | ⏸ chờ bạn chốt |
| Sửa 4 mã nguồn TK5 trong md | ⏸ chờ bạn chốt (mục 7.2) |
| Cập nhật `Caption_TK*.txt` / `MoTa_*.txt` theo v2 | ⏸ chờ bạn chốt (mục 7.4) |
| Sinh lại nền `tk06_gas_station_neon_midnight` có xe | ⏸ bị chặn credit MiniMax (xem báo cáo ảnh nền, mục 8) |
| Đọc giọng 3 ngôn ngữ | ⏸ sau khi bạn duyệt spec (L4: dừng ở mốc duyệt) |
| Đo lại `est_duration_s` sau TTS | ⏸ bắt buộc — hiện là ước lượng |
