# Tập 31 — Quyết định trong lượt sản xuất audio (09/12/2026)

Tài liệu này ghi lại các quyết định và bài học theo **AGENTS.md L6** (ghi lại mọi quyết
định trong lượt làm). Bộ sinh: **Higgs Audio v3** trên Apple Silicon (MLX), giọng mẫu
do **VoxCPM2** tạo (`assets/voice_ref_voxcpm2*`).

---

## 1. Nguồn sự thật

| Mục | Nguồn |
|---|---|
| Commit gốc | `8e3f3dce` — "feat(qc): bo dieu phoi run_audio_qc.py sinh + QC audio Higgs tu dong" (08/12/2026) |
| Quy tắc kỹ thuật | `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` §7 (bộ điều phối `run_audio_qc.py`) |
| Bộ điều phối | `.work/run_audio_qc.py` (watchdog 30 phút · nhịp tim 30 phút · khoá 1 tập×ngôn ngữ · chọn take có xét đầu câu) |
| Lệnh chạy | `python3 .work/run_audio_qc.py --ep 31 --lang vi\|en\|ja --notify` |

Script sinh của Tập 31 **đã nâng cấp** từ kiểu "một lèo" sang kiểu có `--phase`
(`gen|asr|pick|utmos|finalize`) để bộ điều phối điều khiển được:
`.work/generate_higgs_prod_t31.py`.

---

## 2. Quyết định của người dùng (09/12/2026)

### 2.1 G9 ở bản tiếng Anh — **giữ nguyên giọng, ghi hạn chế**

Số đo G9 bản EN (lượt 27–28/11/2026, đo trên **bản đã đọc**):

| Cặp liền kề | nc | Kết luận |
|---|---:|---|
| H–D | 5,16 | ĐẠT |
| H–C | 8,92 | ĐẠT |
| C–D | 14,08 | ĐẠT |
| H–N1 | 7,20 | ĐẠT |
| **N1–C** | **1,72** | **TRƯỢT** (ngưỡng ≥ 4,0) |
| H–N2 | 12,00 | ĐẠT |
| **N2–C** | **3,08** | **TRƯỢT** (ngưỡng ≥ 4,0) |

Nguyên nhân: vai N1 dùng `W_MALE_YOUNG_EN.wav` đọc ~168 Hz, vai C (`C_EN.wav`)
đọc ~186 Hz ⇒ gần nhau. Chỉ 9 câu (N1 = 5 câu ở element 1.07 · N2 = 4 câu ở
element 4.07) bị ảnh hưởng.

**Phương án đã cân nhắc và bị loại** (để tham khảo khi cần):
- Sinh `M_BARITONE_EN` (cùng prompt + seed 1010 của bản VI) cho N1: dải F0 mẫu
  146–160 Hz ⇒ bản đọc ~145–152 Hz ⇒ cách C_EN ~186 Hz chỉ ~3,7–4,6 nc — sát ngưỡng.
- Dùng take nữ cao có sẵn trong bộ sweep EN (`en_s1313`, F0 mẫu 358,2 Hz) cho N2.
- Bộ giọng EN hiện có (`W_MALE_YOUNG_EN` 181,8 Hz · `W5_HIGH_EN` 296,3 Hz ·
  `N1_EN` 183,2 Hz · `N2_EN` 263,7 Hz · `W6_LOW_EN` 193,5 Hz) — không có clip nào
  nằm ổn định trong dải đạt G9 với C_EN mà không phải sinh lại.

**Quyết định: giữ nguyên giọng EN, ghi rõ hạn chế G9 trong báo cáo** — đúng tiền lệ
Tập 30 (`90_LUU_TRU/BaoCao_Audio_Tap30_20261209.md`, người dùng chốt 09/12/2026).
Ghi nhận tại `.work/g9_role_map_EN_t31.json` → khoá `_t31_2026-12-09`.

### 2.2 Kịch bản tiếng Nhật — **làm theo kịch bản JA hiện có**

Bản JA **không** song song 1:1 với VI/EN:

| | Lượt nói (LOI) | Câu | Vai |
|---|---:|---:|---|
| VI | 40 | 242 | H · D · C · N1 · N2 |
| EN | 40 | 249 | H · D · C · N1 · N2 |
| **JA** | **29** | **283** | **H · D · N1 · N2 (không có vai C)** |

Kịch bản JA là bản kể lại dài hơn (mỗi lượt nói gộp nhiều ý, văn phong trích dẫn
「」), không phải bản dịch 1:1. Hồ sơ `KeHoach_Video_Tap31*.md` vẫn ghi mục tiêu
"parity 1:1 đúng 240 câu" ⇒ **hồ sơ đã lỗi thời so với kịch bản thực tế**.

Đã đối chiếu kỹ thuật: payload JA khớp **100 %** với script JA
(`export_higgs_payload.py --check` ⇒ 0 sai lệch `role` / `text_plain` / `emotion` /
`display`) ⇒ về kỹ thuật vẫn sinh được audio JA hoàn chỉnh.

**Quyết định: làm audio JA theo kịch bản JA hiện có**, ghi rõ chênh lệch parity
trong báo cáo. Hệ quả cần nêu rõ trong báo cáo tập:
- Master JA không có vai chuyên gia tâm lý (C).
- Thời lượng 3 bản master không bằng nhau ⇒ khi dựng video 3 ngôn ngữ phải dùng
  timeline riêng cho JA (`.work/timeline_s_JA_t31.json`).

---

## 3. Bài học / ghi chú kỹ thuật trong lượt này

1. **Bảng gán vai riêng theo tập là bắt buộc.** `.work/generate_higgs_prod_t31.py`
   trước đây dùng `higgs_paths.ROLE_MAP` (bảng **chung** `g9_role_map{,_EN,_JA}.json`
   — bảng của Tập 26–29) ⇒ gán sai N1/N2. Nay trỏ riêng
   `g9_role_map_t31.json` / `g9_role_map_EN_t31.json` / `g9_role_map_JA_t31.json`
   (đã có sẵn trong git). Đây chính là lỗi đã xảy ra ở Tập 30 (mục 6.4 báo cáo T30).

2. **Ba bản kịch bản Tập 31 KHÔNG có cùng mã câu** ⇒ file diễn xuất và bảng âm
   thanh phải dựng **riêng cho từng ngôn ngữ** (không dùng chung như Tập 30):
   - `.work/make_acting_tap31.py` → `acting_tap31{,_EN,_JA}.json` (100 % câu có nghỉ,
     0 mã lạ, giá trị 0,45–0,9 s ⇒ cổng A13 trước trộn đạt cả 3 ngôn ngữ).
   - `.work/make_sfx_tap31.py` → `sfx_tap31{,_EN,_JA}.json` (nền theo hồi + 7 tiếng
     động tại 3 mốc SFX của kịch bản 1.05 / 2.08 / 4.04 — mã mốc **khác nhau** giữa
     VI/EN và JA nên ánh xạ theo thứ tự mốc SFX).

3. **`silence_cue: null`** ⇒ Tập 31 thuộc nhóm 12 tập từng mất intro music box
   (A17). Bản vá trong `.work/build_audio3.py` (working tree, chưa commit) đã sửa
   đúng: chỉ ghi đè nhạc nền khi `silence_cue` có giá trị thật. Sau khi trộn bắt buộc
   chạy `qc_intro_gate.py` (exit 1 = TRƯỢT ⇒ DỪNG).

4. **Tốc độ sinh**: Higgs v3 MLX ≈ **21 s/câu** trên máy này (đo thật lượt này:
   câu đầu 70,3 s do nạp mô hình, câu sau 22,3 s / 15,1 s). Ẩn dụ ngân sách:
   VI 242 câu ≈ 1,5 h sinh · EN 249 câu ≈ 1,5 h · JA 283 câu ≈ 1,7 h.

5. **F0 đo trên bản đọc ≠ F0 giọng mẫu.** Ví dụ Tập 31 EN: giọng mẫu
   `W5_HIGH_EN` 296,3 Hz nhưng bản đọc 222,2 Hz; `W_MALE_YOUNG_EN` 181,8 Hz nhưng
   bản đọc 168,4 Hz ⇒ **không thể suy ra G9 từ F0 giọng mẫu**, phải đo trên bản đã
   sinh (đúng G9 của AGENTS.md).

---

## 4. Kết quả bản tiếng Việt (xong 09/12/2026 21:39)

| Hạng mục | Số đo | Ngưỡng | Kết luận |
|---|---|---|---|
| Số câu | 242 | — | — |
| Thời lượng master | 2248,9 s (~37,5 phút) | — | — |
| Loudness | **−16,2 LUFS** | −16 ± 1 | ĐẠT |
| True peak | **−1,7 dBFS** | ≤ −1,5 | ĐẠT |
| LRA | 3,2 LU | — | — |
| CER median / mean / max | 9,19 % / 9,47 % / 43,98 % | ≤ 15 % (A15 cận trên) | ĐẠT |
| UTMOS mean / min / max | **2,61** / 1,64 / 3,62 | ≥ 3,0 | CẢNH BÁO — nhưng **đúng mức nền của dự án**: Tập 30 = 2,62 · Tập 36 = 2,64 · Tập 43 = 2,62 (mọi tập VI đều 2,6–2,7) |
| G9 (đo trên bản đọc) | **ĐẠT** — H–D 5,80 · H–C 8,93 · D–C 14,73 · H–N1 14,67 · N1–C 5,74 · H–N2 4,92 · **N2–C 4,01** | ≥ 4,0 | ĐẠT (N2–C sát ngưỡng) |
| A13 nhịp nghỉ sau trộn | trung vị **0,85 s**, 0 % nghỉ < 0,40 s | ≥ 0,60 s · ≤ 25 % | ĐẠT |
| A13 lệch timeline ↔ master | −0,00 s | ± 0,05 s | ĐẠT |
| A14 khoảng mất giọng | 0 khoảng > 3,5 s · 0 khoảng câm trong câu > 1,0 s | = 0 | ĐẠT |
| A17 intro music box | LSQ 0,834 · năng lượng 99,7 % · tương quan 0,999 | ≥ 0,05 · ≥ 25 % · ≥ 0,50 | ĐẠT (bản vá `silence_cue: null` đã tác dụng) |
| H24 sóng giọng | C 2,3 % · D 1,4 % · H 2,8 % · N1 2,0 % · N2 2,1 % chạm trần; lệch chuẩn 0,24–0,25; p95 0,90 | ≤ 10 % · ≥ 0,15 · 0,6–1,0 | ĐẠT |

**Phần còn lại cần nghe tay**: 131 câu bị cờ "đầu câu bị cắt" (đặc tính cổng với tiếng Việt — xem mục 5) + 2 câu CER cao + 2 câu UNKNOWN ⇒ nằm trong
`02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/CanNghe_Tap31_VI_higgs.md`.

**Multi-take**: 3 vòng, tổng **55/488 câu** được thay bằng bản sạch hơn (vòng 1: 25/186 · vòng 2: 22/162 · vòng 3: 8/140).
Bản gốc bị thay sao lưu tại `.work/audio_s_higgs_t31/_truoc_doi_take/vong{1,2,3}/` (L5).

**Thời gian thực tế**: pha sinh 242 câu = 79,8 phút (vòng 1) → toàn bộ bản VI = 3 h 57 phút
(sinh v0 1 h 40 + 3 vòng multi-take 2 h 12 + A16/UTMOS/finalize 15 phút).

---

## 5. Kết quả bản tiếng Anh (xong 10/12/2026 01:20)

| Hạng mục | Số đo | Ngưỡng | Kết luận |
|---|---|---|---|
| Số câu | 249 | — | — |
| Thời lượng master | 2262,7 s (~37,7 phút) | — | — |
| Loudness / TP / LRA | **−16,2 LUFS** · **−1,7 dBFS** · 3,9 LU | −16 ± 1 · ≤ −1,5 | ĐẠT |
| CER median / mean / max | **0,00 %** / 0,93 % / 17,54 % | ≤ 2 % (EN) | ĐẠT — 21 câu > 2 % để nghe tay |
| UTMOS mean / min / max | **3,42** / 2,36 / 4,10 | ≥ 3,0 | **ĐẠT** (EN cao hơn hẳn VI) |
| **G9** | H–D 5,12 · H–C 9,06 · D–C 14,17 · H–N1 8,53 · **N1–C 0,53** · H–N2 16,98 · N2–C 7,92 | ≥ 4,0 | **TRƯỢT 1 cặp** (xem dưới) |
| A13 nhịp nghỉ | trung vị 0,85 s · 0 % nghỉ < 0,40 s · lệch −0,00 s | ≥ 0,60 s · ≤ 25 % · ± 0,05 s | ĐẠT |
| A14 khoảng mất giọng | 0 khoảng > 3,5 s · 0 khoảng câm trong câu > 1,0 s | = 0 | ĐẠT |
| A17 intro music box | LSQ 0,824 · năng lượng 99,7 % · tương quan 0,999 | ≥ 0,05 · ≥ 25 % · ≥ 0,50 | ĐẠT |
| H24 sóng giọng | C 2,8 % · D 2,1 % · H 1,8 % · N1 2,0 % · N2 1,5 % chạm trần; lệch chuẩn 0,22–0,27; p95 0,90 | ≤ 10 % · ≥ 0,15 · 0,6–1,0 | ĐẠT |

**Hạn chế G9 đã ghi nhận (đúng quyết định của người dùng 09/12/2026):**
1 cặp liền kề trượt — **N1 → C = 0,53 nửa cung** (N1 đọc 181,8 Hz, C đọc 187,5 Hz).
Lưu ý so với lượt 27–28/11/2026: **N2 → C đã từ 3,08 nc lên 7,92 nc (đạt)**, vì take
mới của N2 rơi đúng vào F0 giọng mẫu `W5_HIGH_EN` (296,3 Hz); chỉ còn N1 → C trượt.
Nguyên nhân: `W_MALE_YOUNG_EN` đọc ~181,8 Hz gần bằng `C_EN` ~187,5 Hz.

**Phần còn lại cần nghe tay**: 23 câu cờ "đầu câu bị cắt" + 21 câu CER > 2 % + 4 câu UNKNOWN
⇒ `02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/CanNghe_Tap31_EN_higgs.md`.

**Multi-take**: 3 vòng, tổng **45/178 câu** được thay bằng bản sạch hơn (vòng 1: 22/71 · vòng 2: 14/56 · vòng 3: 9/51).
Bản gốc bị thay sao lưu tại `.work/audio_s_higgs_EN_t31/_truoc_doi_take/vong{1,2,3}/` (L5).

**Thời gian thực tế**: sinh v0 249 câu = 108,1 phút → toàn bộ bản EN = 3 h 25 phút.

---

## 6. So sánh cổng đầu câu giữa 3 bản (đặc tính, không phải lỗi)

| Bản | Tỉ lệ đầu câu OK ở bộ gốc | Tỉ lệ OK ở bộ take | Nguyên nhân |
|---|---:|---:|---|
| VI | 57/242 = 24 % | 27/186 = 15 % | Whisper Base phiên âm sai âm đầu tiếng Việt (có dấu) |
| EN | 190/240 = 79 % (Tập 30) | 34/71 = 48 % | Whisper Base đọc tiếng Anh ổn định hơn nhiều |


---

## 7. Quyết định bổ sung 10/12/2026 — JA: chấp nhận 3 câu REGEN, giữ master hiện tại

**Bối cảnh:** sau khi sửa 2 lỗi thật của JA (4 chỉ dẫn sân khấu bị nuốt vào tập lời đọc; take
`1.02#7` có hố câm 4,5 s), bản JA được tái dựng lúc 07:50–07:51 ngày 10/12/2026 và đã qua
**12/12 lượt cổng QC sau trộn** (A17 LSQ 0,8122 · A14 0 khoảng mất giọng · H24 4/4 vai · A13
trung vị 0,85 s, 0 % nghỉ ngắn) + UTMOS TB 2,93 + G9 ĐẠT.

Trong bộ số đo cuối còn **3 câu REGEN M3b** ("có lời" < 70 %):
`1.02#13` 60 % · `2.03#21` 68 % · `5.06#10` 65 %.

**Quyết định của người dùng (10/12/2026): chấp nhận, giữ master hiện tại — không sinh lại vòng 4.**

Lý do:
1. A14 đã đo **0** khoảng câm bên trong câu > 1,0 s ⇒ các khoảng trống trong 3 câu này đều
   < 1,0 s, không phá vỡ nhịp đọc và không vi phạm cổng nào.
2. Sinh lại vòng 4 tốn ~30 phút (3 câu × ~10 phút; không song song hoá được do M7), sau đó
   phải dựng lại master và chạy lại 4 cổng QC.
3. 3 câu đã nằm trong bảng nghe tay `CanNghe_Tap31_JA_higgs.md` để người duyệt nghe tay.

**Ghi nhận:** hạn chế đã ghi trong `provenance.json` (2 dòng master JA) và trong
`90_LUU_TRU/BaoCao_Audio_Tap31_20261210.md` §6 (bảng "Quyết định của người dùng") + §9.

**Tập trung còn lại để nghe tay:** VI 123 câu chỉ mang cờ đầu câu giả (bảng nghe 208 dòng) ·
EN 20 câu chỉ mang cờ đầu câu giả + 3 câu M3b (bảng nghe 59 dòng) · JA 30 cờ đầu câu giả +
3 câu M3b đã chốt nhận (bảng nghe 180 dòng).

**Chưa quyết:** 4 đề xuất tối ưu quy trình (`90_LUU_TRU/Quy_Trinh_San_Xuat_Audio_Tap31_20261210.md`
§5) — tôi chưa tự ý sửa script dùng chung; nếu áp dụng phải hồi quy Tập 01 (L9).
