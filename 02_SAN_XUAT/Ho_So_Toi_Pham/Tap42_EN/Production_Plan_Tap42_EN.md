# PRODUCTION PLAN EPISODE 53 (EN)

Case: Tsutomu Miyazaki
Standard: Amber Eyes 4-Language Pipeline
Status: Script Ready -> Pending Audio Synthesis & Video Assembly.

---

---

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 (Tiếng Anh) — 2026-12-07

| Mục | Số đo | Tiêu chuẩn | Kết quả |
|---|---|---|---|
| Số câu thoại | 211 | — | — |
| Thời lượng master | 1691.5 s (~28.2 phút) | — | — |
| Integrated loudness | **-16.2 LUFS** | −16 ± 1 LUFS | ĐẠT |
| True peak | **-1.6 dBFS** | ≤ −1,5 dBFS | ĐẠT |
| LRA | 3.3 LU | — | — |
| Nhịp nghỉ (A13) | trung vị **0.65 s** · < 0,40 s: **0%** | ≥ 0,60 s · ≤ 25% | ĐẠT |
| Tách bạch vai (G9) | 24/24 cặp vai liền kề (8 cặp cùng giới) | ≥ 4,0 nửa cung | ĐẠT |
| Mất giọng trong câu (M3b) | 211 câu · {'OK': 210, 'NGHE': 1, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 0} · tốc độ nói (từ/s): C 2.56, D 2.36, H 2.84, N1 3.26, N2 2.74 | 0 REGEN, 0 TRIM | ĐẠT |
| CER (Whisper Base) | median **0.00%** · mean 0.70% · max 5.8% | EN > 2% · VI/JA > 15% kích hoạt take | — |
| UTMOSv2 MOS | TB **3.42 / 5,0** (min 2.14 · max 4.18) | ≥ 3,0 | ĐẠT |
| F0 trung vị theo vai | {'H': 111.6, 'D': 83.1, 'N2': 235.3, 'C': 184.6, 'N1': 163.3} | đo trên bản đọc | — |

**Thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42_EN/xuat_ban/Tap42_EN_master.mp3` + `.wav` + `Tap42_EN.srt`
**Báo cáo nghe:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap42_EN/xuat_ban/CanNghe_Tap42_EN_higgs.md`

## B5. Số đo AUDIO chốt 16/12/2026 — sinh lại từ kịch bản mới nhất (211 câu × 3 ngôn ngữ)

Kịch bản: VI `kichban_tap42_19112026.md` · EN `kichban_tap42_EN.md` · JA `kichban_tap42_JA.md` (khớp 1:1 ngày 14/12).
Script cũ (07/12) lưu ở `.work/_cu/t42_audio_20261215/`. Cổng `qc_script_vs_kichban.py 42` ĐẠT · nhịp nghỉ `--pre` ĐẠT 3/3.

| Mục | VI | EN | JA |
|---|---|---|---|
| Thời lượng master | 2058,6 s | 1686,7 s | 2149,8 s |
| Loudness / True peak | −16,2 LUFS / −1,7 dBFS | −16,2 / −1,7 | −16,2 / −1,8 |
| Nhịp nghỉ A13 (trung vị · <0,4 s) | 0,75 s · 0% | 0,65 s · 0% | 0,65 s · 0% |
| CER trung vị (Whisper Base) | 10,88% (16 câu >15%) | 0,00% (14 câu >2%) | 10,23% (27 câu >15%) |
| UTMOS MOS | 2,63 (cảnh báo) | 3,41 | 3,00 |
| Cổng sau trộn A13/A14/A17/H24 | ĐẠT 4/4 | ĐẠT 4/4 | ĐẠT 4/4 (sau khi sinh lại 2 câu) |

Ghi chú quyết định:
- VI `3.03#3` (vai D, F0 85 Hz): M3b báo "có lời 68%" nhưng khoảng câm thật lớn nhất chỉ 0,60 s ⇒ hiện tượng đo của giọng trầm (M3c), giữ nguyên, đưa vào danh sách nghe.
- JA `4.06#10` + `5.04#5`: cổng mất giọng A14 bắt câm giữa 16,6 s / 1,1 s → sinh lại variant 8/7 (đều M3b OK), trộn lại, A14 ĐẠT. Take JA `4.06#10` còn bị cổng đầu câu cờ CUT off=5 nhưng ASR chép đủ từ đầu câu ("あがいしゃが…", CER 5,4%) ⇒ lỗi nhận diện kanji của Whisper JA, không phải cắt đầu câu; vẫn liệt vào danh sách nghe.
- EN còn 16 câu cờ đầu câu CUT (offset 2–5) + JA 36 câu — Whisper Base trên crop ngắn, cần người nghe xác nhận trong `CanNghe_*_higgs.md`, không tự kết luận sạch.
- Clip giọng mẫu N1/N2 EN/JA trong dataset đã bị dọn trước đó; đã khôi phục **nguyên bản** từ `assets/voice_ref_voxcpm2_en2/ja2/ja3` theo mapping trong `provenance.json` (không đổi giọng).
- JA finalize lần đầu chết vì `higgs_manifest.json` còn 10 mã câu cũ của kịch bản 221 câu; đã cắt 10 mã thừa (bản cũ lưu `.work/_cu/t42_audio_20261215/higgs_manifest_JA_221cu.json`).

**Thành phẩm:** `Tap42/xuat_ban/Tap42_master.mp3` (+wav) · `Tap42_EN/xuat_ban/Tap42_EN_master.mp3` · `Tap42_JA/xuat_ban/Tap42_JA_master.mp3` · phụ đề `.srt` cả 3 · báo cáo nghe `CanNghe_Tap42*_higgs.md`.
