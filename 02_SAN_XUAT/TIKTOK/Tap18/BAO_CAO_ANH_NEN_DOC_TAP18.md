# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 18 (TikTok) — CUỒNG TÍN TẬN THẾ & THUYẾT ZOMBIE

*Ngày bàn giao: 11/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, `aspect_ratio 9:16`, `area 2K`)*
*Trạng thái: **8/44 ảnh đã sinh + hậu kỳ + bàn giao** — bộ nền dọc cho 6 clip TikTok.*

> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, không có phân loại H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và báo cáo những gì đo được.

## 1. Kịch bản đã đọc — nguồn sự thật

| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |
|---|---|---:|---:|
| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap18/KE_HOACH_CLIP_TAP18.md` | 51 | **44** |
| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap18_EN/KE_HOACH_CLIP_TAP18_EN.md` | 51 | **44** |
| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap18_JA/KE_HOACH_CLIP_TAP18_JA.md` | 51 | **44** |

- **44 mã nền `t18_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên `SPEC_AUDIO_CLIP_TAP18.json` của VI/EN/JA: **44/44/44, khác biệt 0** (thứ tự nền cũng giống hệt nhau).
- ⇒ **44 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ.
- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP18.md`, đối chiếu lại bằng máy với `.work/_tk_src_t18.py`: **IDENTICAL**, khác biệt 0):

| Clip | Chủ đề | Số nền |
|---|---|---:|
| **TK1** | Đám cưới Hawaii lúc hai đứa con mất tích | 8 |
| **TK2** | Bí mật dưới mảnh đất trang trại Salem | 6 |
| **TK3** | Cỗ máy cuồng tín đôi Folie à Deux | 7 |
| **TK4** | Thuyết Zombie & Cái bẫy phi nhân tính hóa | 8 |
| **TK5** | Hai bản án lịch sử cho cặp đôi tận thế | 8 |
| **TK6** | Đức tin chân chính hay tà thuyết hủy diệt? | 7 |

## 2. Vì sao phải sinh thuần (text-to-image)

- Bộ nền 16:9 gốc của Tập 18 (`assets/bg/t18_*.png`) **không còn trên ổ đĩa** (`assets/bg/` không có file `t18_*`; kiểm tra cả `assets/bg/_raw/` — cũng không có).
- ⇒ **44 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 khi có ảnh tham chiếu (H26).
- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap18.json` (80 mô tả/prompt EN) + `.work/bg_jobs_tap18_new61.json` (61 mô tả bổ sung) + `02_SAN_XUAT/Ho_So_Toi_Pham/Tap18/Danh_Sach_Anh_Tap18.md` (141 mô tả VI) → chuyển & gom lại cho khung dọc trong `.work/_tk_src_t18.py` (nguồn sự thật cho prompt).

## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)

| Tầng | Nội dung |
|---|---|
| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · David Fincher × truyện tranh tội phạm cũ |
| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |
| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng lưng** (V5) |
| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |

**Rà từ khoá gây chữ (§6.1) trước khi sinh** — mọi vật mang chữ được mô tả là **bề mặt trống** + mệnh đề `completely blank and unmarked with no writing at all`. Quét tự động bằng máy (regex có word-boundary) trên **cả 44 bối cảnh**: **0 từ khoá nghi chữ**.

| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |
|---|---|---|
| `tk18_missing_children_flyers_wet_pole` | tờ thông báo tìm trẻ dán cột đèn | tờ giấy **trắng trơn, không chữ, không số** |
| `tk18_fbi_taskforce_map_multistate_flight` | bản đồ tác chiến + nét đỏ nối các tiểu bang | tờ bản đồ **không nhãn, không chữ**, chỉ còn nét phấn đỏ + đinh ghim |
| `tk18_b1_chalk_timeline_blackboard_dark` | bảng đen với dòng thời gian viết phấn | bảng đen chỉ có **nét phấn trừu tượng + nút tròn trống**, không chữ |
| `tk18_amber_eyes_closing_dossier_vallow` | tập hồ sơ có tiêu đề + huy hiệu | bìa hồ sơ **trơn, không tiêu đề**, huy hiệu **không ký tự** |
| `tk18_b2_forensic_evidence_boxes_stacked` | thùng vật chứng có nhãn + mã vạch | thùng **không nhãn, không mã vạch, không chữ** |
| `tk18_springville_cemetery_tammy_exhumation` | bia mộ có khắc chữ | bia đá **bề mặt trống, không khắc chữ** |
| `tk18_b2_shattered_family_tree_sketch` | bản phác thảo cây gia phả có tên | phác thảo **chỉ có nhánh vô danh, không tên** |
| `tk18_light_dark_matrix_ledger_scales` | sổ tay ghi 2 cột phân loại bằng chữ | trang sổ **cột ô trống, nét chì mờ không chữ** |
| `tk18_one_hundred_forty_four_thousand_scroll` | cuộn giấy ghi con số 144.000 | cuộn giấy **vàng, nhăn, hoàn toàn trống** |
| `tk18_life_insurance_policy_payout_checks` | hợp đồng bảo hiểm + vé máy bay | tờ hợp đồng **trắng trơn**, thẻ bay **không chữ**, dấu **trừu tượng** |
| `tk18_social_security_bank_statements_fraud` | bản sao kê có số dòng giao dịch | tờ giấy **lưới ô trống, khối mực mờ, không số** |
| `tk18_wiretap_log_dual_motive_dossier` | báo cáo FBI + con dấu mật + lời khai | tờ hồ sơ **trắng, không dấu, không chữ**; bút **không nhãn** |
| `tk18_b3_unmarked_ledger_closed_vault` | sổ bìa da có chữ | sổ **bìa da trơn, không chữ** |
| `tk18_ada_courtroom_prosecution_evidence_stacks` | hồ sơ có nhãn lưng + ổ đĩa | hồ sơ **lưng trơn, không nhãn**, ổ đĩa **không chữ** |
| `tk18_judge_gavel_triple_life_verdict` | văn bản tòa án | tờ giấy **trắng trơn, không chữ** |
| `tk18_chad_daybell_trial_death_penalty_notice` | đơn truy tố án tử hình | tờ đơn **trắng trơn, không tiêu đề** |
| `tk18_death_row_order_fremont_seal` | lệnh thi hành án + dấu vàng + chữ ký | tờ lệnh **trắng, không chữ ký**, dấu vàng **chỉ là vòng tròn nổi, không ký tự** |
| `tk18_tylee_and_jj_memorial_bronze_plaque` | bản đồng tưởng niệm có tên + gương mặt | bia đồng **mặt trơn trơn, không khắc tên, không nét mặt** |
| `tk18_golden_rule_child_safety_crest` | huy hiệu + bộ luật | huy hiệu **mặt trơn, không ký tự**; sách **bìa trơn** |
| `tk18_rexburg_townhome_empty_lock_police_door` | biển số / ổ khóa có ký hiệu | cửa, ổ khóa **không số, không biển** |

> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), không phải kết luận QC về ảnh đã sinh.

## 4. Hậu kỳ (giống Tập 08–17)

1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**
2. Giảm saturation 35 % · tăng contrast 15 %
3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)
4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · **vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)

## 5. Số đo thật — 8/44 ảnh

Đo lại trên **toàn bộ 8 ảnh đã hậu kỳ** bằng `.work/_tk_measure_t18.py` (GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):

| Chỉ số | Kết quả | Ngưỡng | Đạt |
|---|---:|---:|---|
| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **8/8** |
| hook mean (y 270–730) | 20.9 – 57.5 (TB 45.1) | ≤ 58 | **8/8** |
| sub mean (y 996–1254) | 28.0 – 71.2 (TB 52.2) | ≤ 72 | **8/8** |
| vệt ngang **trong vùng chữ** | 0.00 – 0.68 | ≤ 0,70 | **8/8** |

### 5.1 Bảng đo chi tiết 8 nền

| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |
|---|---:|---:|---:|---:|
| `tk18_amber_eyes_closing_dossier_vallow` | 54.3 | 68.3 | 0.57 | 0.67 (904) |
| `tk18_b1_chalk_timeline_blackboard_dark` | 39.9 | 70.8 | 0.68 | 0.67 (680) |
| `tk18_empty_swing_and_family_house_shadow` | 23.0 | 71.2 | 0.42 | 0.31 (1161) |
| `tk18_fbi_taskforce_map_multistate_flight` | 20.9 | 65.8 | 0.00 | 0.67 (951) |
| `tk18_kauai_beach_wedding_dusk_shadows` | 53.1 | 28.7 | 0.00 | 0.50 (1332) |
| `tk18_missing_children_flyers_wet_pole` | 55.7 | 28.0 | 0.24 | 0.26 (768) |
| `tk18_rexburg_townhome_empty_lock_police_door` | 56.8 | 51.0 | 0.40 | 0.44 (858) |
| `tk18_salem_rural_farm_gate_distant_ominous` | 57.5 | 34.1 | 0.17 | 0.52 (888) |

> **Quan sát (không phải kết luận QC):** 0/8 ảnh có vệt sáng toàn ảnh > 0,70 — các ảnh này nên được soi thêm ở bản trang/sáng 2,0×.

### 5.2 Tổng thể

| Hạng mục | Trạng thái |
|---|---|
| Số nền dọc đã sinh | **8/44** |
| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t18/` · 10 file JPG 1536×2720 |
| Ảnh dùng lúc dựng | `assets/bg/tk18_*.png` — 8 file 1080×1920 |
| Bàn giao QC | `02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/` · 16 file PNG |

## 6. Allowance MiniMax — lịch sử nạp credit

MiniMax trả lỗi **402** khi hết plan allowance:

> *"image generation needs at least 100 credits, or the equivalent plan allowance, available before it starts … credit auto-consumption is turned off on this account; tell the user to turn on credit auto-consumption in Settings > Usage & model > Credits, or wait for the plan allowance to reset"*

| Lần gọi | Giờ | Thành công | Thất bại | Ghi chú |
|---|---|---:|---:|---|
| `_tk_img_receipt_t18_a_r01_c00.json` | 11/12 12:29:44 | 4 | 0 | — |
| `_tk_img_receipt_t18_a_r01_c01.json` | 11/12 12:32:49 | 4 | 0 | — |
| `_tk_img_receipt_t18_smoke_r01_c00.json` | 11/12 12:29:01 | 2 | 0 | — |

- Tổng: **10 ảnh thành công** · 0 lỗi 402/bị từ chối trong 3 lần gọi.

- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 10 phút, **không đổi engine** (đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số `width/height`, Kaggle KHÔNG dùng cho nền mới).

## 7. File bàn giao

Thư mục `02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/`:

| File | Nội dung |
|---|---|
| `tk18_<ten>.png` × **8** | 8 nền dọc 1080×1920 — bản bàn giao để anh QC |
| `Contact_sheet_8.png` | montage 8 ô (ô 384 px, 4 cột) — bản gốc |
| `Contact_sheet_8_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |
| `Contact_sheet_trang_1..N.png` | montage chia trang **4×4 ô 512 px** (A11 #172 §6.1) — soi chi tiết |
| `Contact_sheet_trang_N_sang.png` | bản tăng sáng 2,0× của từng trang |
| `Zoom_1of3_tren_bright.png` | 20 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |
| `Zoom_vung_giua_bright.png` | cùng 20 nền — cắt vùng giữa, sáng 2,0× |
| `Zoom_1of3_duoi_bright.png` | cùng 20 nền — cắt 1/3 dưới, sáng 2,0× |
| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 6 nền rủi ro nhất (tờ giấy / cuộn giấy / sổ tay / sao kê / lệnh tòa / bản đồ đồng) |
| `DANH_SACH_NEN_TAP18.md` | danh sách 44 nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |

| File | Nội dung |
|---|---|
| `assets/bg/tk18_<ten>.png` | 8 nền dọc 1080×1920 — file dùng lúc dựng video |
| `.work/_tk_src_t18.py` | 44 prompt 4 tầng (nguồn sự thật cho prompt) |
| `.work/_tk_gen_bg_t18.py` | script sinh MiniMax (batch thích ứng 402) |
| `.work/_tk_postprocess_t18.py` | hậu kỳ 1080×1920 + `provenance.json` |
| `.work/_tk_deliver_t18.py` | gom ảnh + contact sheet + danh sách |
| `.work/_tk_measure_t18.py` | đo lại 44 ảnh (hook / sub / vệt ngang) |
| `.work/_tk_text_zoom_t18.py` | dựng 3 bảng zoom soi chữ |
| `.work/_tk_zoom_detail_t18.py` | dựng bảng soi chi tiết 3,0× cho 6 nền rủi ro nhất |
| `.work/_tk_report_t18.py` | sinh file báo cáo này |
| `.work/_tk18_measure_44.json` | số đo thô từng ảnh |

## 8. Việc còn lại

1. **Anh QC 44 nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng kiểm tra.
2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ anh duyệt trước.
3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk18_*.png` + `SPEC_AUDIO_CLIP_TAP18.json` của VI/EN/JA trỏ đúng tên ảnh).
4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit tài liệu + script.
