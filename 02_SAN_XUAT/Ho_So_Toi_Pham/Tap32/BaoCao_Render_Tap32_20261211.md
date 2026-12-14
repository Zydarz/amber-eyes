# BÁO CÁO DỰNG VIDEO · TẬP 32 "TRƯƠNG TỬ CƯỜNG" (VI / EN / JA) · 11/12/2026

> Lần dựng lại: audio master **12/12/2026** khác timeline cũ 30/11 ⇒ phải dựng lại hình
> (H14). Báo cáo này ghi lại toàn bộ số đo thật.

## 1. Nguyên nhân phải dựng lại (đo được, không phải suy đoán)

Audio master mới trong `xuat_ban/` **không khớp** timeline trên đĩa (30/11):

| Ngôn ngữ | mp3 master (s) | timeline cũ (s) | chênh | lệch đầu-câu ở câu cuối |
|---|---:|---:|---:|---:|
| VI | 2 121,680 | 2 093,140 | **+28,54 s** | +28,44 s |
| EN | 1 962,020 | 1 953,040 | **+8,98 s** | +8,74 s |
| JA | 2 360,090 | 2 424,570 | **−64,48 s** | −64,61 s |

- Nguyên nhân: **cùng bộ TTS, nhưng KHOẢNG NGHỈ giữa câu đã đổi** ⇒ mọi câu dồn lệch dần
  (không phải lỗi kịch bản). Thời lượng từng câu giữ nguyên (Δ trung vị −0,19 s).
- Cách đo: **ASR cửa sổ ngắn** (20,5 s · overlap 4 s · neo đuôi file) theo **H30** —
  ASR trên cả file dài > 55 s có thể im lặng bỏ mất đuôi.
  Tool: `.work/_t32_asr_win.py` (model `base`, beam 1) → `.work/_t32_asr_win_<lang>.json`.
- Cách canh: `.work/_t32_align.py` — bỏ phiếu theo **đường chéo 4-gram** (lỗi 1 từ trong
  ASR chỉ phá 1 n-gram), làm mượt đường trượt (trung vị cửa sổ ±5), **neo 2 đầu bằng
  audio thật** (từ đầu tiên / từ cuối cùng ASR nghe được) ⇒ tổng timeline = đúng thời
  lượng file mp3.
  Bản cũ được sao lưu: `.work/_cu/t32_timeline_20261211/timeline_s{,_EN,_JA}_t32.json`.

### Kiểm chứng chéo (không dựa vào cùng một phép đo)

| Chỉ số | VI | EN | JA |
|---|---:|---:|---:|
| Lời đầu (timeline mới) | 22,780 s | 22,640 s | 22,640 s |
| Lời đầu (ASR đuôi độc lập, model `small`) | 22,78 s | 22,64 s | — |
| Lời cuối (timeline mới) | 2 112,58 s | 1 952,78 s | 2 350,96 s |
| Lời cuối (ASR đuôi độc lập) | 2 112,6 s | 1 952,8 s | 2 351,0 s |
| KHOẢNG nghỉ giữa câu (trung vị) | +0,36 s | +0,35 s | +0,30 s |
| KHOẢNG nghỉ ngoài [0,05; 3,2] s | **0/239** | **0/239** | **0/239** |

`qc_pause_gate.py` xác nhận: `mp3` và `timeline.total` **lệch −0,00 s** ở cả 3 ngôn ngữ.

## 2. Các cổng QC đã chạy (đo thật)

| Cổng | Quy tắc | VI | EN | JA |
|---|---|---|---|---|
| `map_shot_anh.py --check 32` | H28 | ĐẠT | ĐẠT | ĐẠT |
| `qc_bg_mapping.py 32` | H27 | ĐẠT | ĐẠT | ĐẠT |
| `qc_bg_usage.py` | H22 | ĐẠT | ĐẠT | ĐẠT |
| `qc_wave_gate.py` | H24 | ĐẠT | ĐẠT | ĐẠT |
| `qc_pause_gate.py` | A13 | **TRƯỢT** | **TRƯỢT** | **TRƯỢT** |
| `subtitles.py` | bước 10 | 617 cue | 577 cue | 518 cue |

- **H22**: 143 nền / 144 shot (143 nền + 1 thẻ kết) · 1,0 shot/nền · 0 ảnh sinh không dùng ·
  0 shot mượn nền · 0 nền thiếu file · 0 nền vượt 3 shot/30 s.
- **H24**: ĐẠT 5/5 vai ở cả 3 ngôn ngữ (chạm trần ≤ 2,7 % · lệch chuẩn 0,26–0,28 · p95 0,90).
  Stems là **stems GIẢ LẬP** (`make_pseudo_stems.py`) vì audio master chỉ có mp3 —
  dùng cho sóng badge + cổng H24, **không** dùng cho A14.
- **A13 TRƯỢT** (nhịp nghỉ): VI trung vị 0,36 s / 54 % chỗ nghỉ < 0,4 s · EN 0,35 s / 58 % ·
  JA 0,30 s / 86 % (ngưỡng: ≥ 0,6 s và ≤ 25 %). **Đây là đặc tính của audio master đã giao**,
  không sửa được nếu không trộn lại audio — người dùng đã chốt dựng với audio hiện có
  (giống lần 03/12).
- **Thẻ kết (H12)**: `map_shot_anh.py --shots` sinh thẻ kết KHÔNG có chữ (`template: null`)
  — lỗi đã biết từ 03/12, **script dùng chung chưa sửa**. Đã vá riêng bằng
  `.work/_t32_fix_endcard.py` (template T2 + chữ theo ngôn ngữ), giống bản 03/12.

## 3. Soi mắt ảnh tĩnh (H20)

- Montage 144 shot (VI): `.work/qc_montage/ep32_stills_vi.jpg` — đồng bộ phong cách noir,
  **không lộ mặt** (V5), badge vai + sóng ở mọi shot, **logo kênh ở góc dưới-phải** (H29),
  thẻ kết có chữ đủ (H12).
- **2 nền có chữ AI vẽ** (H2/H26) — đã có từ bản giao 03/12, giữ nguyên:
  `t32_a1_03_yau_ma_tei_back_street_night` (biển hiệu chữ Hán) ·
  `t32_a1_22_...` (biển đỏ chữ Hán + số "100").
  → Cần sinh lại 2 nền này nếu muốn đạt H26 100 %.

## 4. Thành phẩm (đo trên CHÍNH file mp4)

| | VI | EN | JA |
|---|---|---|---|
| File | `Tap32/xuat_ban/Tap32_master.mp4` | `Tap32_EN/xuat_ban/Tap32_EN_master.mp4` | `Tap32_JA/xuat_ban/Tap32_JA_master.mp4` |
| Thời lượng mp4 | **2 121,667 s** | **1 962,000 s** | **2 360,067 s** |
| Thời lượng mp3 / timeline.total | 2 121,680 s | 1 962,020 s | 2 360,093 s |
| Lệch mp4 ↔ timeline | 0,013 s | 0,020 s | 0,026 s |
| Video | h264 1920×1080 @30 | h264 1920×1080 @30 | h264 1920×1080 @30 |
| Số khung | **63 650** (= total×30) | **58 860** | **70 802** |
| Audio | AAC 48 kHz 2ch | AAC 48 kHz 2ch | AAC 48 kHz 2ch |
| Giải mã | **0 lỗi** | **0 lỗi** | **0 lỗi** |
| LUFS / LRA | −16,3 / 4,0 | −16,3 / 3,7 | −16,3 / 5,4 |
| Đỉnh true peak | −4,4 dBFS | −4,5 dBFS | −4,4 dBFS |
| Dung lượng | 801 MB | 740 MB | 890 MB |
| Phụ đề | 617 cue | 577 cue | 518 cue |
| Cue đầu / cuối | 22,78 s / 2 112,58 s | 22,64 s / 1 952,78 s | 22,64 s / 2 350,96 s |
| Cue > 6 s bị cắt | 0 | 0 | 0 (JA nén cue: 68 cue dài nhưng ≤ 6 s) |

### Bằng chứng trích từ CHÍNH file mp4

- **H24 (sóng badge)**: `.work/_t32_frames_{vi,en,ja}/wave_evidence_*.png` — 3 khung LIÊN TIẾP
  (cách 0,2 s) trong file master; vùng badge khác nhau:
  VI 4 335 / 4 459 pixel (>10) · EN 2 874 / 3 140 · JA 4 492 / 4 762 — sóng **đổi hình**
  giữa các khung (không phải dải ngang, không chạm trần).
- **H12 (thẻ kết có chữ)**: `.work/_t32_frames_vi/endcard_2117.png` — "HỒ SƠ TẬP 32 · ĐÃ ĐÓNG"
  + tên kênh + khẩu hiệu + logo góc dưới-phải (H29).
- **Mốc chương (A11 #71)**: `.work/_qc_chapter_t32/montage_{vi,en,ja}.png` — tại đúng mỗi mốc,
  cảnh đổi sang shot hồi mới và badge vai đổi sang người nói đầu hồi mới.
  Kiểm bằng SỐ trên 3 montage (`.work/_t32_qc_chapters_num.py`): **15/15 mốc hồi ĐẠT** —
  Δ khung (t → t+1) = 1,5–72,5 (hồi 2–5: 49–72) · Δ vùng badge = 34,7–99,9.
  Mốc đã ghi trong mô tả (đo lại theo timeline mới):
  VI 00:23 · 09:02 · 16:29 · 23:35 · 29:28 ·
  EN 00:23 · 08:24 · 15:31 · 22:02 · 27:30 ·
  JA 00:23 · 09:58 · 18:32 · 26:31 · 32:56.

### File kèm theo

- `Tap32/xuat_ban/Tap32.srt` · `Tap32_EN/xuat_ban/Tap32_EN.srt` · `Tap32_JA/xuat_ban/Tap32_JA.srt`
- `Tap32/mo_ta.txt` · `Tap32_EN/{mo_ta,description}.txt` · `Tap32_JA/{mo_ta,description}.txt`
  (VI 4 857 ký tự · EN 4 909 · JA 2 592 — đều ≤ 5 000)
- `provenance.json`: +6 dòng (3 audio master + 3 video master)
- Sao lưu: `.work/_cu/t32_timeline_20261211/` (timeline cũ) · `.work/_cu/t32_desc_20261211/` (mô tả) ·
  `.work/_cu/_make_desc_t32_v2_20261211.py` (generator cũ)

### Bài học (ghi để lượt sau)

1. **Audio master mới ≠ timeline cũ là chuyện thường** — mỗi lần nhận mp3 mới phải kiểm
   `mp3 duration` vs `timeline.total` TRƯỚC khi dựng hình (H14). Lệch ⇒ dựng lại timeline.
2. **Dựng timeline từ audio: dùng ASR CỬA SỔ NGẮN** (H30) — ASR cả file 35 phút âm thầm bỏ đuôi
   và cho kết quả sai. Script mới: `.work/_t32_asr_win.py` + `.work/_t32_align.py`.
3. **Bỏ phiếu theo ĐƯỜNG CHÉO 4-gram**, không so ký tự tại cùng độ lệch — lỗi 1 từ trong ASR
   phá đúng 1 n-gram, đường chéo vẫn dồn phiếu vào 1 lệch.
4. **Số trong kịch bản VN viết bằng chữ, ASR viết bằng số** ⇒ phải quy cả hai về cùng dạng
   (`num2words`, sao logic `tts_sentences.vi_numbers`) nếu không 4-gram không khớp.
5. **`package.py --mux` ghi đè `mo_ta.txt` / `nguon_tham_khao.md` bằng khung rỗng** (T13/T15) —
   sau khi mux phải chạy lại generator mô tả.
6. `map_shot_anh.py --shots` sinh thẻ kết KHÔNG có chữ (vi phạm H12) — lỗi đã biết từ 03/12,
   **script dùng chung vẫn chưa sửa**, mọi tập 26+ dựng bằng đường này đều dính.

## 5. CHƯA làm / hạn chế

- **A13 TRƯỢT** ở cả 3 ngôn ngữ (xem mục 2) — đặc tính của audio master đã giao; cần trộn lại
  audio + chọn lại `acting_tap32*.json` thì mới sửa được.
- 2 nền có chữ AI (H26) chưa sinh lại (mục 3).
- Shot > 15 s: VI 74 · EN 65 · JA 91 (H10) — do bảng mapping 143 nền/240 câu; muốn đạt H10
  phải sinh thêm nền (H25) ⇒ tốn credit.
- Chưa chạy `qc_voice_gap.py` (A14 tầng 2) — không có stems thật/từng câu thật.
- Chưa nghe duyệt giọng (G10) cho bản dựng này (audio không đổi so với bản đã giao 12/12).
- Chưa có `nguon_tham_khao.md` cho Tập 32 (bảng đối chiếu từng câu) — nguồn đã nằm trong mô tả.
- Bản KO chưa làm (kịch bản + audio + hình).
