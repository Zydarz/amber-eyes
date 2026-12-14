# BÁO CÁO QC AUDIO HIGGS V3 — TẬP 38 (VI / EN / JA)

Vụ án: **Natascha Kampusch** (kịch bản VI/EN/JA 240 câu — xem lưu ý mục cuối).
Lượt sinh cũ 30/11/2026 đã bị dọn khỏi đĩa (01/12); audio làm lại từ đầu 13/12/2026
bằng đường `generate_higgs_prod_t38.py --phase …` (port từ bản Tập 43) + các cổng chuẩn.
Số CER 70,8% của EN trong báo cáo 30/11 là **lỗi cấu hình**, không phải lỗi giọng:
payload EN khi đó chứa chữ tiếng Việt (mục `'38'` trong `edition.py` thiếu nhánh EN —
đã sửa 13/12, hồi quy Tập 01 không đổi; tiêu chuẩn A11 #207).

## VI — master `Tap38/xuat_ban/Tap38_master.mp3` (2120,0 s)

| Chỉ số | Số đo | Chuẩn | Kết luận |
|---|---|---|---|
| M3b bộ cuối (`qc_voice_sentence.py`) | OK 238/240 · NGHE 1 (`1.10#2` dài 11,2 s) · REGEN 1 (`2.04#5` có lời 63%, `gap_mid` 0,42 s ≤ 1,0 → hiện tượng đo của giọng D trầm theo M3c, đưa danh sách nghe) | 0 REGEN | Đạt thực chất, 1 câu chờ nghe xác nhận |
| CER Whisper base | median 12,40% · mean 12,67% · max 37,0% (sàn ASR tiếng Việt, A15) | — | Không dùng để sinh lại hàng loạt |
| Cổng đầu câu **medium** (`qc_head_gate --asr-model medium`) | OK 138 · CUT 97 (offset 2–3: 41 câu → danh sách nghe; offset ≥4: 56 câu đã sinh lại vòng 2, nhận 20 take đầu sạch hơn) · UNKNOWN 5 · EXTRA 0 | 0 CUT sau nghe xác nhận | Còn 46 câu offset ≤3 + 5 UNKNOWN chờ người dùng nghe |
| UTMOSv2 (CPU) | TB 2,58 · min 1,45 · max 3,61 | ≥ 3,0 | CẢNH BÁO (sàn UTMOS tiếng Việt, khớp lượt 30/11: 2,588) |
| Nhịp nghỉ (`qc_pause_gate`) | trung vị 1,05 s · <0,4 s: 0/235 | ≥0,6 s · ≤25% | ĐẠT |
| Mất giọng (`qc_voice_gap`) | mất giọng >3,5 s: 0 · câm trong câu >1,0 s: 0 · cùng lượt trộn lệch 37 s | 0 | ĐẠT |
| Intro (`qc_intro_gate`) | tương quan 0,999 · mức −16,1 dBFS · năng lượng 99,7% | A17 | ĐẠT |
| Sóng giọng (`qc_wave_gate`) | H/D/C/N1/N2 đều ĐẠT (chạm trần 1,2–2,9%) | H24 | ĐẠT |
| Loudness | −16,2 LUFS · TP −1,8 dBFS · LRA 3,6 | −16 ± 1 · ≤ −1,5 | ĐẠT |

## EN — master `Tap38_EN/xuat_ban/Tap38_EN_master.mp3` (1987,1 s)

| Chỉ số | Số đo | Chuẩn | Kết luận |
|---|---|---|---|
| M3b bộ cuối | OK 240/240 · 0 REGEN · 0 NGHE | 0 REGEN | ĐẠT |
| CER Whisper base | median 0,68% · mean 1,31% · max 14,5% · >2%: 59/240 câu (chiếm đa số là tên riêng — ASR) | TB < 2% | ĐẠT |
| Cổng đầu câu base | gốc: OK 218 · CUT 22 · EXTRA 0; vòng 1 nhận thêm 8 take đầu sạch (tổng 34 take đổi) | 0 CUT sau nghe | Phần CUT còn lại chủ yếu garble tên riêng "Priklopil" — trong danh sách nghe của master |
| UTMOSv2 (CPU) | TB 3,47 · min 2,35 · max 4.06 | ≥ 3,0 | ĐẠT |
| Nhịp nghỉ | trung vị 1,05 s · <0,4 s: 0/235 | A13 | ĐẠT |
| Mất giọng | 0 / 0 · cùng lượt trộn lệch 33 s | A14 | ĐẠT |
| Intro | tương quan 0,999 · −16,2 dBFS | A17 | ĐẠT |
| Sóng giọng | H/D/C/N1/N2 ĐẠT | H24 | ĐẠT |
| Loudness | −16,2 LUFS · TP −1,7 dBFS · LRA 4,2 | A7 | ĐẠT |

Giọng mẫu EN của tập: H/D/C theo bảng gốc; N1 = `W_MALE_YOUNG_EN`, N2 = `W6_LOW_EN`
(bảng `g9_role_map_EN_t38.json`) vì clip `N1_EN/N2_EN` không còn trên đĩa.

## JA — master `Tap38_JA/xuat_ban/Tap38_JA_master.mp3` (2376,3 s) — làm tiếp 13/12/2026

| Chỉ số | Số đo | Chuẩn | Kết luận |
|---|---|---|---|
| M3b bộ cuối | OK 222/240 · NGHE 17 (đều "dài hơn dự kiến", tốc độ nói chậm) · REGEN 1 (`2.06#8` có lời 67% — take vòng 1 cũng REGEN, giữ bản gốc, chờ nghe xác nhận theo M3c) | 0 REGEN | Đạt thực chất, 1 câu chờ nghe |
| CER Whisper base | median 8,96% · mean 9,47% · max 31,2% · >15%: 36/240 (sàn kanji/kana của ASR base) | — | Không dùng để sinh lại hàng loạt |
| Cổng đầu câu base | gốc: OK 172 · CUT 68 (offset 2–3: 44 câu) · EXTRA 0; vòng 1 đổi 33 take theo CER + 12 take đầu sạch hơn | 0 CUT sau nghe | Phần lớn là nhiễu ASR tên riêng/kana — trong danh sách nghe |
| UTMOSv2 (CPU) | TB 2,99 · min 2,10 · max 3,90 | ≥ 3,0 | CẢNH BÁO sát ngưỡng |
| Nhịp nghỉ | trung vị 1,05 s · <0,4 s: 0/235 | A13 | ĐẠT |
| Mất giọng | 0 / 0 · cùng lượt trộn lệch 39 s | A14 | ĐẠT |
| Intro | tương quan 0,999 · −16,2 dBFS | A17 | ĐẠT |
| Sóng giọng | H/D/C/N1/N2 ĐẠT | H24 | ĐẠT |
| Loudness | −16,2 LUFS · TP −1,7 dBFS · LRA 4,5 | A7 | ĐẠT |

Giọng mẫu JA của tập: H/D/C theo bảng gốc; N1 = `W_MALE_YOUNG_JA`, N2 = `W6_LOW_JA`
(bảng `g9_role_map_JA_t38.json`) — cùng người với bản EN.

## Việc còn chờ người dùng

1. Nghe xác nhận các câu trong `xuat_ban/CanNghe_Tap38_higgs.md` và `CanNghe_Tap38_EN_higgs.md`
   (gồm: VI `2.04#5` + `1.10#2`, 41 câu đầu-câu offset 2–3 của VI, 5 UNKNOWN của VI).
2. File `KeHoach_Video_Tap38.md` ghi đề tài "Aileen Wuornos" là bản mẫu cũ chưa sửa —
   vụ án thật của kịch bản là Natascha Kampusch (đã sửa tiêu đề hồ sơ 13/12).

## Số liệu lượt 30/11/2026 (đã lỗi thời — chỉ để đối chiếu lịch sử)

VI CER TB 16,34% · EN 70,80% (payload sai ngôn ngữ) · JA 23,05% — đo trên bộ audio đã bị xoá 01/12.
