# BÁO CÁO AUDIO TẬP 36 (DỰNG LẠI) · QUÁI VẬT FLORENCE (VI / EN / JA) — 12/12/2026

**Engine:** Higgs Audio v3 trên Mac (MLX) · **Kịch bản:** Florence 237 câu × 3 ngôn ngữ (đối chiếu lại trước khi làm — xem mục 1) · **Phạm vi:** chỉ audio (master mp3/wav + timeline + srt), chưa dựng hình.

## 1. Đối chiếu kịch bản mới — không nhầm Kinkel (yêu cầu người dùng)

- `01_KICH_BAN/Ho_So_Toi_Pham/Tap36/kichban_tap36_19112026.md` = "HỒ SƠ QUÁI VẬT FLORENCE"; EN/JA cùng nội dung Florence. **0 file chứa "Kinkel"** trong script/manifest/kịch bản t36.
- Parse lại cả 3 kịch bản bằng `parse_kichban.py` → **giống hệt 100%** `script_tap36{,_EN,_JA}.json` hiện có (31 element · 237 câu mỗi ngôn ngữ).
- Payload Higgs xuất lại từ kịch bản hiện tại → text khớp **237/237** với `higgs_manifest.json` của bộ audio đã sinh 08/12 (0 khác ở cả 3 ngôn ngữ).
- `edition.py`: EP36 = "Quái Vật Florence", EP44 = KipKinkel — tách riêng.
- **Cảnh báo còn tồn tại:** symlink `.work/audio_s_t44`, `audio_s_EN_t44`, `audio_s_JA_t44` (29/11) vẫn trỏ vào `audio_s_higgs*_t36` — di sản đợt xáo số. Không dùng cho Tập 36; nên gỡ trước khi làm Tập 44 để khỏi trộn Florence vào Kinkel.

## 2. Thành phẩm (đo trên file thật)

| Ngôn ngữ | File | Thời lượng | LUFS | True peak | LRA |
|---|---|---:|---:|---:|---:|
| VI | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36/xuat_ban/Tap36_master.mp3` | 2234,58 s (37:15) | −16,2 | −1,8 dBFS | 3,3 |
| EN | `…/Tap36_EN/xuat_ban/Tap36_EN_master.mp3` | 2158,30 s (35:58) | −16,2 | −1,7 dBFS | 3,7 |
| JA | `…/Tap36_JA/xuat_ban/Tap36_JA_master.mp3` | 2569,61 s (42:50) | −16,2 | −1,8 dBFS | 4,5 |

Kèm `TapXX_master.wav`, `TapXX.srt`, `CanNghe_TapXX_higgs.md` (bảng câu cần nghe theo CER/MOS), `timeline_s{,_EN,_JA}_t36.json`, stems (dùng lại cho dựng hình).

**Vì sao dựng lại master:** master 08/12 thiếu nhạc intro kênh (lỗi A17 đã sửa 09/12) và thư mục `xuat_ban/` không còn trên đĩa; bộ câu 237×3 vẫn đủ và khớp kịch bản nên **không sinh lại toàn tập** — chỉ sinh take sửa đầu câu (mục 4) rồi trộn lại bằng `build_audio3.py` hiện hành.

## 3. Cổng trước trộn (đo lại 12/12 trên bộ cuối)

| Cổng | VI | EN | JA |
|---|---|---|---|
| M3b `qc_voice_sentence --fix --asr` | **ĐẠT** 0 REGEN (235 OK · 2 NGHE) | **ĐẠT** 0 REGEN (236 OK · 1 NGHE `4.04#3`) | 1 REGEN = `4.04#2` "でも…" (câu 3 ký tự, active 44%) — **ngoại lệ đã có bằng chứng từ 08/12** (5 take đều ~0,3 s có lời, câm giữa 0,00 s; xem BaoCao 08/12 mục 7.2), giữ nguyên |
| A13 `--pre` (nhịp nghỉ) | ĐẠT 237/237 mục · 0 mã lạ | ĐẠT | ĐẠT |
| A16 sha256 | 0 lệch (khớp file `qc_voice_sentence.json` đã đo sau vòng take 08/12, trước khi nhận take mới hôm nay) | — | — |
| Đầu câu `qc_head_gate --tail` (base) | CUT 188/237 · EXTRA 0 — **mẫu dương tính giả Whisper Base tiếng Việt** (đã đo lại bằng medium ở mục 4) | CUT 32 · EXTRA 0 · UNKNOWN 0 | CUT 43 · EXTRA 0 · UNKNOWN 1 (`3.02#1`, đã sửa ở mục 4) |

## 4. Vòng sửa đầu câu (M3e/M3h) — EN/JA 2 vòng, VI kiểm chứng bằng medium

Giọng mẫu gốc của bộ dataset Kaggle (`H_EN/D_EN/C_EN`, `H_JA/D_JA/C_JA`) đã bị dọn khỏi đĩa; truy vết qua `provenance.json` + đo F0 khớp tuyệt đối và dựng lại dataset bằng symlink tới đúng clip nguồn: EN `en2/H_vnctrl_t01` (116,5 Hz) · `D_vnctrl_t01` (93,4) · `C_enctrl_t01` (196,7); JA `ja/H.wav` (122,4) · `ja3/D_smokerbass_ja3_t02` (87,9) · `ja3/C_deepalto_ja3_t03` (230,8) — trùng số đo `_f0_refs_scan_t36.json` ngày 08/12. **Không đổi giọng.**

Chỉ nhận take đạt **cả hai**: `qc_head_gate` OK **và** M3b ≠ REGEN (bản gốc của các câu còn lại được giữ nguyên). Bản gốc trước khi thay lưu ở `.work/_cu/t36_20261212_pre_headpick/`.

| Ngôn ngữ | CUT ban đầu | Vòng 1 (variant 11) nhận | Vòng 2 (variant 12) nhận | Còn lại |
|---|---:|---:|---:|---:|
| EN | 32 | 7/32 | 4/25 | **21** |
| JA | 43 (+1 UNKNOWN) | 13/44 (gồm `3.02#1`) | 6/31 | **25** |
| VI | 188 (base) | — | — | **105 theo medium** (xem dưới) |

- **VI 28,6 phút đo bằng Whisper `medium`** trên 188 câu bị cờ: OK 81 · CUT 105 · UNKNOWN 2 · EXTRA 0 (63 câu offset ≥4, 14 câu ≥8). Đây là đúng hiện tượng đã ghi ở Tập 30/37 (Whisper crop 2,5 s đọc sai âm đầu tiếng Việt; vòng sinh lại hàng loạt chỉ trúng ~18%). Không sinh lại VI theo cổng này; 105 câu nằm trong danh sách nghe tay (file `.work/_residual_head_t36.json` + `regen_head_ids.txt` của thư mục VI).
- EN còn 21: `1.08#1, 1.08#2, 1.08#3, 1.08#7, 1.08#11, 2.06#2, 2.06#4, 2.06#7, 3.05#5, 3.05#11, 3.05#14, 3.05#17, 4.05#1, 4.05#3, 4.05#7, 4.05#10, 4.05#11, 4.05#13, 4.05#14, 5.03#3, 5.03#10`
- JA còn 25: `1.06#1, 1.06#2, 1.06#11, 1.06#13, 2.04#2, 2.04#4, 2.04#9, 3.04#11, 3.04#12, 3.04#15, 3.05#2, 3.05#5, 3.05#11, 3.05#15, 4.02#14, 4.05#1, 4.05#6, 4.06#1, 4.06#2, 4.06#7, 5.02#6, 5.02#8, 5.02#9, 5.04#3`

## 5. Cổng sau trộn (đo trên master/stems thật, cả 3 ngôn ngữ ĐẠT)

| Cổng | VI | EN | JA |
|---|---|---|---|
| A13 `qc_pause_gate` | trung vị 0,85 s · <0,4 s: 0% · T20 lệch 0,00 s | 0,95 s · 0% · 0,00 s | 0,95 s · 0% · 0,00 s |
| A14 `qc_voice_gap` | mất giọng >3,5 s: 0 · câm trong câu >1,0 s: 0 · cùng lượt trộn | ĐẠT như VI | ĐẠT (lệch mtime 46 s) |
| A17 `qc_intro_gate` | LSQ 0,8228 · tương quan 0,999 — **có nhạc intro kênh** | 0,8263 · 0,999 | 0,8297 · 0,999 |
| H24 `qc_wave_gate` | 5/5 vai ĐẠT (chạm trần 1,1–2,9%) | 5/5 ĐẠT | 5/5 ĐẠT |
| `_final_check_t36.py` | **ĐẠT đủ 3 ngôn ngữ** (237 câu/ngôn ngữ) | | |

CER/UTMOS (đo 08/12 trên bộ câu gốc, không đổi hôm nay trừ 30 take đã nhận): VI median 11,35% (cận trên theo A15) · MOS 2,64; EN median 0,00% · mean 1,25% · MOS 3,43; JA median 8,24% · MOS 3,03. G9 trên bản đọc: ĐẠT mọi cặp liền kề (số liệu 08/12, cast không đổi).

## 6. Việc còn lại của người dùng

1. **Nghe các câu đầu-câu còn cờ** (EN 21 · JA 25 · VI 105 theo medium) trong các bảng `CanNghe_Tap36*_higgs.md` / nghe 2,5 s đầu file câu — rồi quyết: chấp nhận (như Tập 37 JA ngày 12/12), sửa từng câu, hay sinh thêm vòng. AI không tự kết luận các câu này "sạch".
2. Nghe duyệt giọng G10 toàn tập (bản ghép theo vai chưa chạy lượt này vì giọng không đổi so với 08/12 đã qua G10).
3. Điền nguồn `nguon_tham_khao` trước khi đăng; kiểm thương mại giọng mẫu JA (`assets/voice_ref_voxcpm2_ja3/…` ghi "chưa kiểm tra" trong provenance).
4. Gỡ 3 symlink `audio_s*_t44` trỏ vào thư mục t36 trước khi làm Tập 44.
5. Chưa dựng hình (bước 7–9): cần ảnh `assets/bg/t36_*` + `Bang_Shot_Anh_Tap36.md` + `map_shot_anh.py --check 36` (H28).

*Sao lưu lượt này:* `.work/_cu/t36_20261212_pre_qc/` (M3b cũ) · `t36_20261212_pre_headpick/` (bản gốc 30 câu đã thay) · `t36_20261212_pre_finalize/` (timeline cũ + provenance cũ). Log: `.work/_logs/{m3b,head,gen,finalize}_t36_*_20261212.log`.
