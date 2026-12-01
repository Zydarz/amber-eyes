# BÁO CÁO ẢNH NỀN DỌC (9:16) — CLIP TIKTOK TẬP 06 · KỊCH BẢN V2

*Ngày: 30/11/2026 · Ngôn ngữ: **VI / EN / JA** (dùng chung một bộ nền cho cả 3 bản)*
*Bản cũ (26 nền, kịch bản v1): `BAO_CAO_ANH_NEN_DOC_TAP06.md` (24/11/2026)*

---

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| Kịch bản | **v2** (viết lại 30/11/2026) — 5 clip · **50 câu** (10 câu/clip) |
| Số nền dọc dùng trong kịch bản v2 | **23 nền** (dùng chung VI/EN/JA) |
| Nền AI thật sinh lần này | **11 nền** (thay 11 bản *dự phòng crop 16:9* còn sót) |
| Nền AI thật có sẵn từ 24/11 | **12 nền** (giữ nguyên, không sinh lại) |
| Kích thước | 1080×1920 (chuẩn TikTok) — **23/23 đạt** |
| QC đo tự động (grayscale L) | **0 vi phạm** — hook ≤ 58, sub ≤ 72, không dòng nào > 70 % pixel sáng |
| H22 (≤ 3 shot / clip) | **0 vi phạm** ở VI · EN · JA |
| QC soi mắt | **11/11 nền mới** đã soi (H2/H19/H26) — không có chữ AI |
| Cổng về danh sách nền trong kế hoạch | 23 token · **0 token ngoài danh sách** · **0 token thiếu file** |
| **Spec JSON (VI/EN/JA)** | **✅ đã cập nhật sang v2** (30/11/2026) — 5 clip × 10 câu = 50 câu · 23 nền · 0 lỗi QC |

> **Cập nhật 30/11/2026 (sau khi báo cáo này):** `SPEC_AUDIO_CLIP_TAP06.json` ở cả 3 thư mục
> **đã được cập nhật sang bản 2** (50 câu, 23 nền) bằng script `.work/_build_tk_tap06_v2.py`
> parse trực tiếp từ bảng kế hoạch `.md`. Chi tiết: `BAO_CAO_SPEC_TAP06_V2_20261130.md`.

---

## 2. 11 nền đã sinh AI thật lần này

Bảng 16:9 gốc của Tập 06 làm **ảnh tham chiếu** (đã cắt sạch viền/letterbox) → MiniMax
image-generation (`connector__matrix__generate_image`, `aspect_ratio=9:16`, `area=2K`) → hậu kỳ H21.

| # | Mã nền dọc | Ảnh tham chiếu 16:9 | Xử lý | Dùng ở shot |
|---|---|---|---|---|
| 1 | `tk06_crawlspace_subterranean_tunnel` | `t6_crawlspace_subterranean_tunnel.png` | giữ chủ đề | TK2#9, TK4#1, TK4#8 |
| 2 | `tk06_forensic_trowel_damp_soil` | `t6_forensic_trowel_damp_soil.jpg` | giữ chủ đề | TK4#2 |
| 3 | `tk06_flashlight_beam_lime_dust` | `t6_flashlight_beam_lime_dust.png` | giữ chủ đề | TK4#4 |
| 4 | `tk06_gacy_house_daylight_winter` | `t6_gacy_house_daylight_winter.jpg` | giữ chủ đề | TK4#5, TK4#9 |
| 5 | `tk06_compartmentalization_floor_section` | `t6_psychological_floor_cross_section.jpg` | **đổi chủ đề** (mặt cắt ngang nhà) | TK4#6 |
| 6 | `tk06_two_faces_silhouette` | `t5_two_faces_silhouette.jpg` | **đổi chủ đề** (mặt chia đôi) | TK4#7 |
| 7 | `tk06_redflag_externalized_blame` | `t6_redflag_externalized_blame.png` | giữ chủ đề | TK5#6 |
| 8 | `tk06_dossier_gacy_case_06` | `t6_dossier_gacy_case_06.png` | **đổi góc** (bàn làm việc) | TK1#9, TK5#2 |
| 9 | `tk06_gas_station_neon_midnight` | `t6_gas_station_neon_midnight.png` | **đổi góc** (camera thấp, không lộ biển) | TK3#2 |
| 10 | `tk06_police_entry_summerdale` | `t6_police_entry_summerdale.jpg` | **đổi góc** (phía sau xe → không lộ biển số) | TK3#6, TK3#9, TK5#3 |
| 11 | `tk06_diner_counter_officers` | `t6_diner_booth_confrontation.jpg` | **đổi góc** (quầy, sĩ quan làm khán giả) | TK3#7 |

**12 nền còn lại** (`closing_rose_closed_dossier`, `clown_costume_closet`, `clown_mirror_chiaroscuro`,
`crawlspace_trapdoor_opened`, `diner_booth_confrontation`, `highschool_ring_jas`,
`pharmacy_counters_renovation`, `polish_parade_chicago_1978`, `psychological_mask_metaphor`,
`psychological_mask_twin_silhouette`, `redflag_trick_handcuffs`, `secret_service_pin_handshake`)
đã là AI thật từ 24/11 → **giữ nguyên**, không sinh lại (tiết kiệm credit, không đổi bảng màu tập).

---

## 3. Chống chữ AI theo 4 bước (H26 + memory)

Áp dụng cho cả 11 nền mới:

1. **Bỏ chữ khỏi prompt** — không nhắc "sign / banner / plate / notice / label".
2. **Mô tả bề mặt trơn trống** — "plain unmarked blank surface", "blank ruled sheet", "completely blank and unmarked".
3. **Câu phủ định mạnh** — "no writing, no lettering, no characters, no numbers, no symbols of any kind anywhere".
4. **Đưa vật mang chữ ra khỏi khung** — biển số / huy hiệu xe **chỉ giải quyết được bằng đổi góc máy**:
   - `gas_station` → camera thấp, **roof fascia trên mái che ra khỏi khung** ⇒ không có chữ "GAS".
   - `police_entry` → camera **phía sau xe**, chỉ thấy đuôi xe + đèn đỏ ⇒ không lộ biển số/huy hiệu.

**Kết quả soi mắt 11/11:** không phát hiện chữ nào. Đã phóng to kiểm tra riêng ngăn kéo bàn làm việc
(`tk06_dossier_gacy_case_06`) — nét vẽ là **tay nắm ngăn kéo**, không phải chữ.

---

## 4. QC đo tự động (grayscale L, x 120–780)

| Ngưỡng | Yêu cầu | Kết quả |
|---|---|---|
| Vùng hook (y 270–730) | mean ≤ 58 | tối đa **57,4** (`tk06_compartmentalization_floor_section`) — 23/23 đạt |
| Vùng phụ đề (y 996–1254) | mean ≤ 72 | tối đa **71,8** (`tk06_crawlspace_subterranean_tunnel`) — 23/23 đạt |
| Vệt sáng ngang | không dòng nào > 70 % pixel > 120 | tối đa **0,68** (`tk06_psychological_mask_twin_silhouette`) — 23/23 đạt |
| Kích thước | 1080×1920 | 23/23 đạt |

Hậu kỳ H21 áp dụng: crop 9:16 → LANCZOS 1080×1920 → giảm saturation 35 % · tăng contrast 15 % →
noir vignette 45 % + hạt phim 35 mm (seed 42) → tối dải chữ (đo bằng L trong lúc tối).

---

## 5. Spec JSON — ĐÃ cập nhật sang v2 (30/11/2026)

Kế hoạch `.md` lên **v2** (50 câu, 23 nền) từ trước, nhưng `SPEC_AUDIO_CLIP_TAP06.json` ở cả 3 thư mục
vẫn là **v1** (45 câu, 26 nền). Chênh lệch đã được **sửa xong**:

- **5 câu chưa có trong spec**: `TK1.01#9`, `TK1.01#10`, `TK2.01#10`, `TK3.01#10`, `TK4.01#10`
  → nay đã có đủ 50 câu.
- **18 câu đổi nền** so với v2 (ví dụ `TK5.01#1` spec cũ = `closing_rose_closed_dossier`,
  v2 = `clown_mirror_chiaroscuro`; `TK5.01#5` spec cũ = `deserted_parking_lot_snow`,
  v2 = `clown_mirror_chiaroscuro`) → nay spec khớp 100 % bảng md.

**Cách làm:** script mới `.work/_build_tk_tap06_v2.py` parse trực tiếp bảng `.md` (nguồn sự thật)
→ sinh lại 3 file spec. Script builder v1 (`_build_tk_tap06.py`) đã **chặn** lại để không vô tình
ghi đè bản 2.

**3 nền trên đĩa không còn dùng trong v2** (H22(a) — 0 ảnh thừa):
`tk06_deserted_parking_lot_snow`, `tk06_handcuff_trick_demonstration`, `tk06_redflag_charity_facade`.
Chúng **vẫn còn trên đĩa** (chưa xoá) vì chưa rõ bạn muốn xoá hay giữ lại làm dự phòng.
Xem báo cáo spec v2.

---

## 6. File liên quan

| File | Vai trò |
|---|---|
| `.work/_tk06_parse_v2.py` | parse bảng shot → nền từ kế hoạch v2 (VI/EN/JA) → `_tk06_v2_map.json` |
| `.work/_tk06_v2_map.json` | map máy đọc được: thứ tự shot, nền/clip, H22 |
| `.work/_tk06_prep_refs.py` | cắt viền/letterbox ảnh tham chiếu → `.work/tk06_refs/` |
| `.work/_tk_src_t06_v2.py` | 11 nền + prompt (4 bước chống chữ) |
| `.work/_tk_gen_bg_t06_v2.py` | sinh ảnh bằng MiniMax (upload → generate → tải về) |
| `.work/_tk_postprocess_t06_v2.py` | hậu kỳ H21 → `assets/bg/tk06_*.png` + `provenance.json` |
| `.work/_tk_qc_bg_t06_v2.py` | cổng QC: đo tự động + H22 + token + ảnh thừa |
| `.work/_tk06_montage_v2.png` | contact sheet 23 nền (1970×5368) để soi mắt |
| `.work/tk_img_raw_t06_v2/` | 11 ảnh MiniMax thô (1536×2720) + receipt (node_id) |
| `assets/bg/tk06_*.png` | 23 nền dọc 1080×1920 (dùng chung VI/EN/JA) |
| `.work/_cu/tk06_v2_img_20261130_1810/` | backup 11 bản crop dự phòng cũ |
| `.work/_cu/tk06_v2_prov_20261130_1810/` | backup `provenance.json` |

> Media (`assets/bg/`) **không** commit theo L10 — chỉ commit tài liệu + code + config.

---

## 7. Việc còn lại

| Việc | Trạng thái |
|---|---|
| 23 nền dọc cho kịch bản v2 | ✅ xong, 0 vi phạm QC |
| 11 nền dự phòng → AI thật | ✅ xong |
| Cập nhật `SPEC_AUDIO_CLIP_TAP06.json` (VI/EN/JA) sang v2 | ✅ **xong 30/11/2026** — 0 lỗi QC |
| Xoá / giữ 3 nền thừa | ⏸ **chờ bạn chốt** |
| Sinh lại `tk06_gas_station_neon_midnight` có xe (cho khớp lời "hai xe cảnh sát bám sát") | ⏸ bị chặn credit MiniMax — xem mục 8 |
| Đọc giọng 3 ngôn ngữ (TTS) | ⏸ bước sau — `est_duration_s` trong spec v2 là **ước lượng**, cần đo lại sau khi có audio |
| Dựng video | ⏸ chờ có audio + timeline |

---

## 8. Hạn chế: MiniMax hết allowance

Sau khi sinh đủ 11 nền, lần sinh lại `tk06_gas_station_neon_midnight` (bản có xe sedan + 2 đèn đuôi
đỏ cho khớp lời *"Hai xe cảnh sát dân sự liên tục bám sát chiếc Oldsmobile của Gacy"*) bị chặn:

```
402 — the plan allowance cannot cover this image generation and credit auto-consumption
is turned off on this account; at least 100 credits of balance are required
```

Nền đang dùng cho `TK3.01#2` **vẫn hợp lệ** (trạm xăng vắng, đèn huỳnh quang, sương mù — khớp
"từ sáng sớm đến nửa đêm" của câu thoại), chỉ thiếu chiếc xe. **Cách nâng cấp** (khi có credit):
1. Bật *Settings → Usage & model → Credits → credit auto-consumption* (hoặc nạp ≥ 100 credits).
2. `py -3 .work/_tk_regen_gas_station.py` → sinh lại đúng mã `tk06_gas_station_neon_midnight`.
3. `py -3 .work/_tk_postprocess_t06_v2.py` → ghi đè + cập nhật `provenance.json`.
4. `py -3 .work/_tk_qc_bg_t06_v2.py` → đo lại.
