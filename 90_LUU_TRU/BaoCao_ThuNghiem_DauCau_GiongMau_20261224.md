# Thử nghiệm: Higgs nuốt chữ đầu câu do clip giọng mẫu vào tiếng ngay — 24/12/2026

**Kết luận:** thêm 150 ms lặng vào ĐẦU clip giọng mẫu giảm câu nghi mất đầu (Whisper base và small cùng báo, fade 30 ms) từ 10/40 xuống 3/40. Giảm fade-in 30 → 5 ms chỉ còn 8/40 ⇒ giữ 30 ms.

- Cách đo: câu Tập 51 (12 VI, 16 EN, 12 JA), cùng seed, sinh không fade rồi áp fade lên cùng bản sinh.
- ⚠ **Sai sót:** 5 câu Host VI trong thử nghiệm dùng nhầm `voice_ref_voxcpm2_ko/H.wav` (trùng tên file, glob lấy bộ KO trước). Bỏ 5 câu này thì chỉ còn 35 câu hợp lệ; Host VI phải kiểm bằng bản chạy thật Tập 52.
- C (VI): 300/500 ms không tốt hơn 150 ms; vẫn còn câu bị báo.
- Host JA lệch +2,9 nửa cung khi thêm lặng (3 câu) và vốn không lỗi ⇒ KHÔNG đổi.
- Giọng dùng bản `_PAD150` ở Tập 52: VI H, D, C, N1, N2 · EN C · JA D, C. Tiếng gốc giữ nguyên từng byte.

## Cổng `qc_head_gate.py`
base báo lỗi ⇒ hỏi lại small trên cùng crop, cả hai cùng báo mới giữ cờ. VI: cờ thành UNKNOWN (nghe tay), không tự sinh lại.
- Cắt giả 350 ms đầu câu: bắt EN 14/16 · JA 12/12 · VI 8/8.
- Câu CUT của Tập 51: EN 25 → 11 · JA 37 → 16 (chưa nghe xác nhận từng câu).

Dữ liệu: `.work/_thu_fade_20261224/`. Bản trước khi sửa: `.work/_cu/t52_truoc_ref150_20261224/`.

## Hệ quả ở Tập 52 VI và sửa M3b
- Host VI bản chạy thật (đúng clip VI): 17 câu, vào tiếng ngay 14 → 0, cao độ +0,27 nửa cung.
- Vòng 1: 57/217 câu cần sinh lại (18 lỗi cứng; Tập 51: 40/240, 3 lỗi cứng). Phần lớn lỗi cứng là "có lời < 70 %" ở giọng D/N1 vì lặng hai đầu file bị tính vào mẫu số.
- `qc_voice_sentence.py`: tỉ lệ có lời nay tính từ tiếng đầu tới tiếng cuối; ngưỡng 70 % giữ nguyên, câm hai đầu vẫn có ngưỡng riêng. Lỗi giả lập (câm giữa 2 s, 4 lỗ câm 0,8 s, mất 60 % cuối): bắt 12/12.
- Chưa giải quyết: đầu câu VI, 44/217 câu bị cả hai Whisper nghi, C nhiều nhất (22/38).

## Bổ sung 25/12/2026: thẻ ngắt nhịp và kết quả Tập 52

Thẻ `<|prosody:pause|> ` đặt trước câu khi gửi Higgs. Thử trên 6 câu Chuyên gia VI đang lỗi: 6/6 nghi khi không thẻ, 0/6 khi có thẻ. EN/JA dùng thẻ từ lượt đầu; VI chỉ dùng ở các vòng sinh lại.
VI nay cũng là lỗi cứng (`WARN_HEAD_LANGS` rỗng), thay cho mô tả "UNKNOWN, nghe tay" ở trên.

| | VI | EN | JA |
|---|---|---|---|
| Sinh lại / nhận, 3 vòng | 82/58 · 33/13 · 23/6 | 34/15 · 23/6 · 19/2 | 29/12 · 19/5 · 14/5 |
| Lỗi cứng còn lại | 10 | 0 | 6 |
| CER trung bình | 10,3% | 0,57% | 7,5% |
| UTMOS trung bình | 2,63 | 3,40 | 3,22 |
| Master | 2145,9 s | 1918,4 s | 2270,9 s |

Cả ba master: −16,2 LUFS, đỉnh −1,7 dBFS, 0 khoảng câm > 0,3 s; nhịp nghỉ, mất giọng, sóng giọng, intro đều ĐẠT.

Chưa chốt:
- 16 câu lỗi cứng VI/JA chờ người nghe. 4/6 câu JA mở đầu bằng 「加害者」 và ASR vẫn nghe ra một từ ở đúng chỗ đó, nên nghi báo oan.
- G9 bản JA TRƯỢT: Host–Điều tra viên cách 1,63 nửa cung (6 chỗ nối), Chuyên gia–N2 3,53 (1 chỗ). Đo lại bằng YIN 60–500 Hz (`.work/_t52_g9_nghe.py`). VI/EN đạt.
- UTMOS không tham gia chọn take. Bản VI 0/21 tập (30–52, JL) đạt 3,0; ngưỡng này chưa được hiệu chỉnh bằng tai cho tiếng Việt.
