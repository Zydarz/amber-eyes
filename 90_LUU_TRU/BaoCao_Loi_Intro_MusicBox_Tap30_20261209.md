# BÁO CÁO LỖI — MẤT NHẠC HỘP INTRO KÊNH (`bgm_music_box.mp3`) TRONG MASTER

**Ngày tra cứu:** 2026-12-09 · **Phạm vi:** Tập 30 (VI/EN/JA) · **Trạng thái:** ✅ **ĐÃ SỬA VÀ ĐÃ DỰNG LẠI TẬP 30** (người dùng duyệt 09/12/2026). **Còn tồn:** master cũ của T36/T41/T42/T43 vẫn thiếu intro — chờ dựng lại.

---

## 1. Kết luận

**Bạn nói đúng — Tôi đã vi phạm quy tắc A4.4.** Nhạc hộp intro kênh **không có** trong master Tập 30 (cả 3 ngôn ngữ), và cũng không có trong master của **mọi tập khác** do pipeline này tạo ra.

Nguyên nhân **không phải** do tôi quên chèn: `build_audio3.py` **có** chèn `bgm_music_box.mp3` ở dòng 185, nhưng **dòng 258 xoá mất nó** ngay sau đó vì một lỗi so khớp `None`. Lỗi này nằm trong script dùng chung từ commit khởi tạo ⇒ **mọi master của 12 tập không khai báo `silence_cue` đều mất intro**.

> **Đã xử lý xong (09/12/2026, sau khi người dùng duyệt):** vá lỗi trong `build_audio3.py` + thêm **cổng bắt buộc `qc_intro_gate.py`** + **tự kiểm trong lúc trộn** + **luật A17** trong `AGENTS.md`; **đã dựng lại master T30 cả 3 ngôn ngữ** — cổng A4.4 **ĐẠT 5/5**, loudness giữ nguyên, thời lượng không đổi. Chi tiết ở mục 10.

---

## 2. Quy tắc bị vi phạm

| Nguồn | Nội dung |
|---|---|
| `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md:375` (A4.4) | **"Intro \| `bgm_music_box.mp3` trọn 22,41 s, đặt ở t = 0 trong master, thấp hơn lời 4 dB"** |
| `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md:375` | "Lời đầu tiên \| 23,0 s" (tức 22,41 s intro + 0,6 s dựng) |
| `90_LUU_TRU/ke_hoach_cu/KeHoach_LamLai_Video_Tap01_v9.md:24` (V8) | "**Mọi tập mở đầu bằng intro kênh 22,4 s** (nhạc `bgm_music_box`, nhận diện kênh, 2 thẻ miễn trừ)" |
| `AGENTS.md:225` | "intro 22,41 s — **mọi tập tiếng Việt đều bằng nhau**" (mốc đo đồng nhất giữa các tập) |

---

## 3. Bằng chứng đo được (không suy đoán)

### 3.1 Phân rã âm thanh intro bằng bình phương tối thiểu

Đo trên 22,41 s đầu master, phân rã thành 3 thành phần (music box · ambient_deep · sub_drone):

| Master | Hệ số `bgm_music_box` | Hệ số `ambient_deep` | RMS intro |
|---|---:|---:|---:|
| **T30 VI** | **−91,9 dB** (không có) | −32,4 dB (có) | −46,0 dBFS |
| **T30 EN** | **−92,4 dB** (không có) | −32,9 dB (có) | −46,5 dBFS |
| **T30 JA** | **−92,6 dB** (không có) | −33,0 dB (có) | −46,6 dBFS |
| T43 (mốc đối chiếu) | **−92,0 dB** (không có) | −32,4 dB (có) | −46,0 dBFS |

Hệ số −92 dB = **không có thành phần music box** trong tín hiệu. RMS intro −46 dBFS ⇒ **chỉ còn sàn nền trầm**, không có nhạc.

### 3.2 Quét toàn bộ master tìm dấu vết music box

Tương quan chéo toàn file (33 phút) giữa master và `bgm_music_box.mp3`:

| Master | Đỉnh tương quan toàn file | Vị trí |
|---|---:|---|
| T30 VI | 0,0037 (mức nhiễu) | không có đỉnh nổi bật |
| T43 | 0,0037 (mức nhiễu) | không có đỉnh nổi bật |

⇒ **Music box không xuất hiện ở bất kỳ đâu trong master** — không phải chỉ thiếu ở đầu.

### 3.3 Đo trên **cả 15 master** đang có trên đĩa

T30 · T36 · T41 · T42 · T43 (× VI/EN/JA) — **cả 15 đều cho hệ số −92 dB** ⇒ không tập nào trong lô này có intro.

### 3.4 Lỗi nằm ở khâu trộn, không phải ở loudnorm

Đo cả **raw mix trước loudnorm** (`.work/audio_mix_raw_t30.wav`): music box vẫn = −91,4 dB ⇒ đã mất trước bước loudnorm.

### 3.5 Chạy lại có điểm đo (bản thử, đã xoá sau)

```
DEBUG mb: len=988162 (22.41s) rms=0.180638 v_rms=0.139434 scaled_rms=0.088027
        | music_intro_rms=0.09  max_music_intro=0.41098      ← NGAY SAU khi chèn: ĐÃ CÓ (−20,9 dBFS)
DEBUG truoc mix: music_intro_rms=0.0032                      ← TRƯỚC khi trộn: ĐÃ MẤT
```

⇒ Nhạc hộp **được chèn đúng** rồi **bị xoá** ở đâu đó giữa dòng 185 và dòng 296.

---

## 4. Nguyên nhân gốc — `build_audio3.py:253-258`

```python
# "nhạc nền dừng đột ngột" (mốc của tập): mute melodic beds, ambient floor stays
silence_id = ED.EP.get("silence_cue")                                   # ← None cho tập KHÔNG khai báo
m109 = next((m for m in markers if m.get("id") == silence_id), None)     # ← None == None ⇒ KHỚP MARKER INTRO
if m109 and "start" in m109 and "end" in m109:
    i, j = int(m109["start"] * SR), int(m109["end"] * SR)
    music[i:j] = floor[i:j]                                             # ← GHI ĐÈ 0–22,41 s
```

Cơ chế:
1. Marker đầu tiên trong `markers` là `{"type": "INTRO", "start": 0.0, "end": 22.41}` — **không có trường `"id"`** (`build_audio3.py:126`).
2. Với tập **không** khai báo `silence_cue`, `silence_id = None`.
3. `m.get("id")` của marker INTRO trả `None` ⇒ `None == None` là **True** ⇒ `m109` = marker INTRO.
4. Dòng 258 ghi đè `music[0 : 22,41 s]` bằng sàn ambient ⇒ **xoá sạch `bgm_music_box.mp3`**.

Đây là lỗi kinh điển: **so khớp `None` với `None`** khi biến cấu hình không tồn tại.

---

## 5. Phạm vi ảnh hưởng

| Nhóm | Tập | Tình trạng |
|---|---|---|
| **Bị lỗi** (không có `silence_cue`) | 30, 31, 32, 35, 36, 39, 40, 41, 42, 43, 70, JH | Master mất intro. Trên đĩa hiện có master của **T30, T36, T41, T42, T43 (15 file)** — đã đo xác nhận mất intro. T31/32/35/39/40/70/JH chưa có master ⇒ khi dựng sẽ mất luôn nếu không sửa |
| **Không bị lỗi** (có `silence_cue`) | 01–29, 33, 34, 37, 38, 44 (35 tập) | Marker im lặng có `"id"` thật ⇒ `None == None` không xảy ra ⇒ intro còn nguyên |

---

## 6. Bản vá đề xuất (chưa áp dụng)

```python
    silence_id = ED.EP.get("silence_cue")
    m109 = (next((m for m in markers if m.get("id") and m.get("id") == silence_id), None)
            if silence_id else None)
```

**Kết quả kiểm hồi quy (L9) đã chạy trên dữ liệu thật:**

| Nhóm | Kết quả |
|---|---|
| 35 tập **có** `silence_cue` (mốc 1.09/1.11/1.05/1.06/1.04) | Marker được chọn **y hệt** trước và sau bản vá (vd T01: cũ → `1.09`, mới → `1.09`) ⇒ **hành vi không đổi** ⇒ tính năng "nhạc nền dừng đột ngột" vẫn chạy đúng |
| Tập **không** có `silence_cue` (T30) | Cũ: chọn marker INTRO ⇒ xoá intro. Mới: chọn `None` ⇒ **giữ được intro** |

> Lưu ý L8/L9: đây là **script dùng chung** ⇒ bản vá chỉ nên áp dụng kèm kiểm hồi quy trên tập có `silence_cue` (đã chạy ở trên) và sau đó dựng lại master cho các tập bị ảnh hưởng.

---

## 7. Hệ quả với báo cáo QC Tập 30 (đã ghi nhận sai)

Báo cáo `90_LUU_TRU/BaoCao_Audio_Tap30_20261209.md` mục **3.3** kết luận: *"nền ngân nga CÓ ĐẦY ở đầu file, khớp Tap43 từng dB"* — **kết luận này sai**, vì:

- Cổng đo `.work/_qc_bg_head_t30.py` chỉ đo **sàn nền trầm** trong dải −52…−38 dBFS, **không kiểm tra sự tồn tại của nhạc intro**.
- Mốc đối chiếu "Tap43" **cũng mất intro** ⇒ phép so sánh khớp với nhau là khớp với **cùng một lỗi**, không phải với chuẩn.
- Dải đo −52…−38 dBFS vốn được hiệu chuẩn trên master **thiếu intro**; sau khi sửa, intro sẽ ở khoảng **−21 dBFS** ⇒ cổng này **phải hiệu chuẩn lại**: dải sàn nền chỉ áp dụng từ 22,41 s trở đi, còn 0–22,41 s phải kiểm tra nhạc intro ở mức ≈ −4 dB so với giọng.

---

## 8. Chi phí nếu sửa (để bạn cân nhắc)

| Việc | Thời gian | Dung lượng |
|---|---|---:|
| Dựng lại master **T30** (3 ngôn ngữ) — trộn + loudnorm 2 lượt + A13/A14/H24 + SRT | ~20–25 phút | ~1,2 GB (đã có sẵn thành phẩm cũ để so sánh) |
| Dựng lại master của **T36/T41/T42/T43** (12 file) | ~1,5–2 giờ | ~6 GB |
| Hiệu chuẩn lại cổng đo nền đầu file (`.work/_qc_bg_head_t30.py`) + cổng kiểm intro | ~30 phút | — |
| Cập nhật báo cáo + provenance + tiêu chuẩn (L6) | ~20 phút | — |

Master cũ (thiếu intro) đã được sao lưu tại `.work/_cu/t30_20261208_script/master_cu_thieu_intro/` (3 file mp3) để đối chiếu.

---

## 9. Bài học (L6 — đề xuất bổ sung vào tiêu chuẩn)

1. **Quy tắc "cứng" (intro kênh) không được suy ra từ phép đo QC khác.** Cổng đo nền nằm trong dải nền không bao giờ thấy được nhạc intro ở mức −21 dBFS ⇒ phải có **một cổng riêng** kiểm tra intro (đúng file, đúng độ dài 22,41 s, đúng mốc 0 s).
2. **Đối chiếu "khớp với mốc chuẩn" chỉ có giá trị khi mốc chuẩn đã được kiểm chứng đúng quy tắc.** Mốc T43 ở đây mang cùng lỗi ⇒ đối chiếu cho kết quả sai.
3. **Lỗi `None == None` là lỗi nguy hiểm trong cấu hình tùy chọn:** luôn kiểm tra `if <biến cấu hình>` trước khi so khớp, và luôn yêu cầu marker có `id` thật.
4. **Một dòng ghi đè (`arr[a:b] = ...`) có thể xoá sạch một lớp âm thanh đã dựng tốt** mà không báo lỗi. Nên có phép đo xác nhận các lớp nhạc bắt buộc sau khi trộn.
5. **Trước khi bàn giao tập mới, phải chạy một phép đo "bắt buộc có" cho từng lớp âm thanh theo bảng A4.4** — không được dựa vào cảm giác hoặc vào phép đo của tập khác.


---

## 10. ĐÃ XỬ LÝ (09/12/2026 — người dùng duyệt)

### 10.1 Bản vá + tự kiểm trong lúc trộn

`.work/build_audio3.py` (backup: `.work/_cu/t30_20261208_script/build_audio3.py.bak_20261209_intro`):
1. Sửa phép chọn marker: chỉ chọn khi `silence_id` **có giá trị** **và** marker có `"id"` khớp.
2. Thêm **tự kiểm A4.4** ngay trước khi trộn: tương quan `music[0:22,41 s]` với `intro_mb` < 0,5 ⇒ `SystemExit` (**DỪNG, không xuất bản**).
   Kết quả chạy thật: `tuong quan 0.999 · 22.41s · OK`.

### 10.2 Cổng bắt buộc có — `.work/qc_intro_gate.py` (luật A17)

Đo trực tiếp trên master (không suy ra từ cổng khác): ① hệ số LSQ music_box ≥ 0,05 · ② năng lượng intro ≥ 25 % · ③ tương quan nửa sau ≥ 0,5 · ④ mức ∈ [−35, −12] dBFS · ⑤ hình dạng khớp track gốc (lệch ≤ 1 s). Exit 1 = TRƯỢT ⇒ DỪNG, không bàn giao.
Đã nối vào `build_master_t30.py` (bước 6b) và vào bảng quy trình `AGENTS.md` §2 (bước 6).

**Kiểm chứng cổng bắt được đúng lỗi:**
| Master | Kết quả cổng |
|---|---|
| Master **cũ** (thiếu intro) | **TRƯỢT 5/5** — hệ số 0,0000 · năng lượng 0,0 % · mức −115,2 dBFS |
| Master **mới** VI | **ĐẠT 5/5** — hệ số 0,827 · năng lượng 99,7 % · tương quan 0,999 · mức −16,2 dBFS |
| Master **mới** EN | **ĐẠT 5/5** — hệ số 0,823 · năng lượng 99,7 % · mức −16,2 dBFS |
| Master **mới** JA | **ĐẠT 5/5** — hệ số 0,829 · năng lượng 99,7 % · mức −16,1 dBFS |

### 10.3 Đã dựng lại Tập 30 (cả 3 ngôn ngữ)

| | VI | EN | JA |
|---|---:|---:|---:|
| Cổng A4.4 (nhạc intro) | ĐẠT 5/5 | ĐẠT 5/5 | ĐẠT 5/5 |
| A13 / A14 / H24 | ĐẠT | ĐẠT | ĐẠT |
| Loudness | −16,2 LUFS · TP −1,8 | −16,2 LUFS · TP −1,7 | −16,2 LUFS · TP −1,8 |
| LRA | 3,3 | 3,9 | 4,4 |
| Thời lượng (không đổi) | 1981,6 s | 2034,1 s | 2409,5 s |
| Nhạc intro / lời đầu | −16,7 vs −13,2 dBFS | như | như |

⇒ Master T30 nay **đạt A4.4**; timeline và SRT giữ nguyên hiệu lực (thời lượng không đổi). Bản cũ (thiếu intro) lưu ở `.work/_cu/t30_20261208_script/master_cu_thieu_intro/`.

### 10.4 Việc còn tồn

**Master của T36 / T41 / T42 / T43 (12 file) vẫn thiếu intro** — cùng lỗi, chưa dựng lại. Ước tính ~1,5–2 giờ + ~6 GB. Các tập 31/32/35/39/40/70/JH chưa có master ⇒ sẽ tự đúng khi dựng với bản vá. Hồ sơ đầy đủ của T43/T42/T36 cũng cần cập nhật lại mục "nền đầu file".
