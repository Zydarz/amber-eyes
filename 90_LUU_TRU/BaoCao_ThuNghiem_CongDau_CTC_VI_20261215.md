# Thử nghiệm cổng ĐẦU câu tiếng Việt bằng căn chỉnh CTC — 15/12/2026

## Vấn đề
Audio 3 ngôn ngữ từng xong trong ≤ 8 giờ, nay mất khoảng 10,4 giờ (T38: VI 4 giờ 41 · EN 2 giờ 36 · JA 3 giờ 09).
Nguyên nhân: cổng `qc_head_gate.py` (thêm 08/12/2026) dùng Whisper `base` chép 2,5 s đầu câu. Với VI,
cổng đánh CUT 157–183 câu/tập (~75 %) ⇒ 3 vòng sinh lại, mỗi vòng ~1 giờ, mỗi vòng chỉ nhận 8–33 take,
cuối cùng vẫn còn 110–131 "lỗi cứng" (T30, T31, T38, T40). Whisper `base` chép sai chữ đầu: "Vào cuối thập niên"
→ "Dào dưới Thập Nên". EN/JA chỉ bị 12–25 %.

## Giấy phép model (tra API Hugging Face, 15/12/2026)
- PhoWhisper tiny/base/small/medium/large: BSD-3-Clause, 151 MB / 290 MB / 967 MB / 3,06 GB / 6,17 GB, **phải xin quyền truy cập**.
- nguyenvulebinh wav2vec2 (base-250h, large-vlsp2020), khanhld 160h, facebook/mms: **CC-BY-NC-4.0, cấm thương mại**.
- **dragonSwing/wav2vec2-base-vietnamese: Apache-2.0, 378 MB** (dữ liệu huấn luyện VLSP + Common Voice). Người dùng
  đồng ý dùng **nội bộ để QC** (15/12/2026).

## Script thử: `.work/qc_head_align_vi.py` (CHƯA ghép vào pipeline)
Căn chỉnh Viterbi CTC chính câu kịch bản (`tts_manifest`, đã đổi số sang chữ) vào audio ⇒ điểm w0 = trung bình
log-xác suất các ký tự của chữ đầu. Tốc độ: 238 câu trong 1,2–1,3 phút, CPU 2 luồng.

## Số đo trên T40 VI (238 câu, bộ hiện tại)
| Ngưỡng w0 | Audio gốc bị gắn cờ | Cố ý cắt 0,15 s | Cố ý cắt 0,30 s |
|---|---|---|---|
| < −1 | 104 | 228 | 238 |
| < −2 | **79** | **222** | **238** |
| < −4 | 47 | 202 | 235 |

Cổng cũ (Whisper base): 179 CUT.
- Đối chứng dương: ở ngưỡng −2 bắt 93 % ca cắt 0,15 s và 100 % ca cắt 0,30 s.
- 79 câu điểm thấp: 99 % có tiếng ngay mẫu đầu, 10 ms đầu to −18 dB (nhóm điểm tốt: −27 dB) ⇒ có thể bị cắt đầu thật
  (Higgs sinh không có khoảng lặng đầu, kèm `fade_in_ms=30`).
- 145 câu đủ 3 take: 96 câu có ≥ 1 take đạt (đúng kiểu lỗi ngẫu nhiên theo take); 49 câu cả 3 take đều thấp, chữ đầu
  "hắn" chiếm 15 câu ⇒ có thể là điểm yếu với /h/ của model, hoặc fade-in nuốt /h/ thật. **Chưa phân định: chờ người dùng nghe.**

## Bộ nghe kiểm
`02_SAN_XUAT/Ho_So_Toi_Pham/Tap40/nghe_kiem_dau_cau/` (15 file + `DANH_SACH.md`).

## Việc tiếp theo
Chọn ngưỡng theo kết quả nghe ⇒ sau khi chuỗi T40 EN/JA chạy xong mới ghép vào `qc_head_gate.py` (chỉ nhánh VI) + kiểm hồi quy L9.

## Kết quả nghe và quyết định (15/12/2026, người dùng chốt)
- Người dùng nghe 15 file: **cả 15 đều đủ chữ đầu**, kể cả nhóm B có điểm CTC thấp nhất tập (−12 … −15).
- Điểm CTC của các câu nghe ổn (−12 … −15) trùng với lỗi cắt giả lập 0,15 s (trung vị −12,8) ⇒ **CTC không tách được**
  câu nghe ổn với câu bị cắt ⇒ **bỏ dragonSwing** (đã xoá model khỏi cache, xoá `.work/qc_head_align_vi.py`).
- Cổng cũ (Whisper base) báo CUT nhầm: nhóm D (cổng cũ CUT) nghe đủ chữ.
- **Quyết định:** `qc_head_gate.py` với `--lang vi` KHÔNG đo CUT đầu câu nữa (`SKIP_HEAD_LANGS = {"vi"}`, verdict `OK`,
  `head="SKIP"`). VI vẫn giữ: M3b (có tiếng/câm), CER bằng Whisper, đuôi EXTRA. EN/JA giữ nguyên.
- Kiểm: selftest ĐẠT · VI T40 238/238 OK (0 CUT, 0 EXTRA, 3,3 phút) · hồi quy EN T40: bản mới 18 câu trượt = 18 lỗi cứng của lượt chạy thật.
- Sao lưu bản cũ: `.work/_cu/qc_head_gate_20261215/qc_head_gate.py`. Cài sau khi chuỗi T40 JA kết thúc.
- Rủi ro chấp nhận: nếu Higgs cắt đầu câu VI thật thì máy không tự bắt; dựa vào bước nghe theo vai (G10).
