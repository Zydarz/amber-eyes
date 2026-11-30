# HỒ SƠ SẢN XUẤT TẬP 29 · "NỖI SỢ BỊ BỎ RƠI BỆNH LÝ & ẢO TƯỞNG KIỂM SOÁT TUYỆT ĐỐI" — EN EDITION
## HỒ SƠ JEFFREY DAHMER — CĂN HỘ 213, OXFORD APARTMENTS, MILWAUKEE

## B1. Thông tin tập

| Mục | Nội dung |
|---|---|
| Tập | 29 · Chuyên đề 2 — Bộ Ba Bóng Tối & Phổ Thái Nhân Cách |
| Hồ sơ vụ án | Jeffrey Dahmer — căn hộ 213, Oxford Apartments, Milwaukee (Wisconsin), 22/7/1991; phiên thẩm vấn 60 giờ của Thám tử Patrick Kennedy; phiên tòa Tòa án hạt Milwaukee, 1/1992 |
| Kịch bản VN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29/kichban_tap29_23102026.md` |
| Kịch bản EN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29_EN/kichban_tap29_EN.md` |
| Kịch bản JA | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29_JA/kichban_tap29_JA.md` |
| Số câu | 240 câu — mã câu giống nhau 100 % ở cả 3 ngôn ngữ (parity 1:1) |
| Phân vai | H (dẫn chuyện) 137 câu · D (điều tra viên) 37 · C (chuyên gia) 51 · N1 (Tracy Edwards) 7 · N2 (đại diện thân nhân nạn nhân) 8 |
| Bảng mapping shot ↔ ảnh | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/Bang_Shot_Anh_Tap29.md` — 152 shot · 152 ảnh (`assets/bg/t29_*.png`) · phủ 240/240 câu (H28) |
| Engine TTS | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — giọng mẫu tự tạo bằng VoxCPM2 |
| Cổng QC áp dụng | M3b (từng câu) · Whisper CER · UTMOSv2 MOS · G9 (F0) · A13 (nhịp nghỉ) · A14 (không mất giọng) · H24 (sóng badge) · EBU R128 |

### Quyết định sản xuất (L6)

| # | Quyết định | Lý do |
|---|---|---|
| 1 | **Bảng gán vai RIÊNG cho Tập 29** (`g9_role_map_t29.json` / `_EN_t29` / `_JA_t29`), KHÔNG sửa bảng gán vai chung | Tập 29 đảo ngược giới vai phụ so với Tập 28: kịch bản ghi N1 = "Nam thanh niên" (Tracy Edwards) và N2 = "Nữ trung niên" (đại diện thân nhân nạn nhân). G14 bắt buộc giới lấy từ KỊCH BẢN, mà bảng chung đang phục vụ Tập 26–28 (N1 nữ · N2 nam) |
| 2 | Giọng mẫu giữ nguyên bộ **VoxCPM2 đồng nhất VI/EN/JA** (W_MALE_YOUNG / W6_LOW) | G14b — "cùng nhân vật phải là cùng một người" ở cả 3 ngôn ngữ; lệch F0 ≤ 1,8 nc |
| 3 | N2 (nữ trung niên `W6_LOW`) dùng ở element 4.07 — kề H (4.06) và D (4.09), **không kề Chuyên gia** | `W6_LOW` chỉ cách Chuyên gia (C ≈ 205 Hz) ~1,8 nc ⇒ bị cấm khi đứng liền C (G14 bước 3) |
| 4 | Không sửa lỗi nội dung kịch bản ở `4.02#2` / `4.02#3` khi dựng audio | H23 — kịch bản phải ở bản đã được người dùng duyệt; đã ghi nhận để người dùng quyết định (xem mục "Việc cần người dùng quyết định") |

## B4. Báo cáo sản xuất Audio — EN (đo thật, 2026-11-26)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac Apple Silicon, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H_EN.wav` · D `D_EN.wav` · C `C_EN.wav` · N1 `W_MALE_YOUNG_EN.wav` · N2 `W6_LOW_EN.wav` |
| G14 — giới vai phụ (theo kịch bản) | N1 = “young male” ⇒ giọng **nam trẻ** `W_MALE_YOUNG_EN` ✅ · N2 = “middle-aged female” ⇒ giọng **nữ trung niên** `W6_LOW_EN` ✅ — bản gán vai RIÊNG cho Tập 29 (`g9_role_map_EN_t29.json`), KHÔNG sửa bảng chung (Tập 28 giữ nguyên: N1 nữ · N2 nam) |
| Số câu | **240** (parity 1:1 với bản VI/EN/JA — mã câu giống nhau 100 %) |
| Cổng M3b (từng câu) | **240 OK · 0 NGHE · 0 TRIM · 0 REGEN** · regen_ids.txt còn 0 mã ⇒ yêu cầu 0 REGEN / 0 TRIM: ĐẠT |
| Whisper CER (base, CPU) | trung vị **0.00 %** · trung bình **0.79 %** · vượt ngưỡng 2 %: **38/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **3.49**/5,0 · thấp nhất 2.64 · cao nhất 4.11 · dưới 3,0: 6/240 |
| G9 — F0 trung vị trên bản đã sinh | D 86.0 Hz · H 110.9 Hz · N2 179.1 Hz · C 186.0 Hz · N1 187.5 Hz |
| G9 — cặp vai liền kề | H-N1 9.10 nc · N1-H 9.10 nc · H-D 4.39 nc · D-H 4.39 nc · H-C 8.96 nc · C-H 8.96 nc · H-N2 8.31 nc · N2-D 12.70 nc · D-C 13.35 nc (ngưỡng ≥ 4,0 nc) ⇒ ĐẠT |
| Master audio | **1903.90 s (~31.73 phút)** · I = **-16.4 LUFS** (chuẩn −16 ± 1) · TP = **-4.7 dBFS** (≤ −1,5) · LRA = 4.0 LU |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_EN/xuat_ban/Tap29_EN_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_EN/xuat_ban/Tap29_EN.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_EN/xuat_ban/CanNghe_Tap29_EN_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep29_en.json` · `.work/g9_f0_t29_en.json` · `.work/audio_s_higgs_EN_t29/qc_voice_sentence.json`

## B5. Kiểm chứng bằng tai — người nghe mù (AGENTS Q1/Q4)

Dựng kit tại `.work/listen_kit_t29/` (`.work/build_listen_kit_en_t29.py`), upload rồi hỏi
`connector__matrix__audios_understand` **không nói trước đáp án** (prompt chỉ hỏi đặc tính kỹ thuật:
mấy giọng, giới, cao độ, tốc độ, âm sắc, đoạn nào cùng giọng, có cắt cụt/nuốt chữ/lặp/im lặng không).
Raw trả lời lưu tại `.work/listen_kit_t29/raw_EN.json`; đáp án khoá tại `.work/listen_kit_t29/EN_dap_an_khoa.json`.

| Kit EN | Nội dung (thứ tự xoay, seed 20261126) | Kết quả người nghe mù | Kết luận |
|---|---|---|---|
| EN_tach_bach | 5 vai × 2 câu = 10 đoạn, nối cách 0,7 s — thứ tự: 1=`5.04#7`(C) · 2=`4.07#1`(N2) · 3=`1.07#7`(N1) · 4=`3.03#1`(C) · 5=`1.10#1`(D) · 6=`5.05#9`(H) · 7=`1.02#1`(H) · 8=`1.07#1`(N1) · 9=`5.03#4`(D) · 10=`4.07#8`(N2) | Nghe ra **5 giọng nói riêng biệt** · gom đúng **5/5 vai**: {1,4}=C · {2,10}=N2 · {3,8}=N1 · {5,9}=D · {6,7}=H · **chép đúng nội dung 10/10 câu** (đối chiếu từng câu với `higgs_manifest.json`: "That is the shared responsibility…" · "For countless agonizing months…" · "That punch to his face…" · "Analysis of Dahmers developmental history…" · "When I received the midnight call…" · "When you feel uncomfortable…" · "On the night of July 22, 1991…" · "Even now, I can never forget…" · "Vigilance, professionalism…" · "Strict justice must be delivered…") · **không** cắt cụt, **không** nuốt chữ, **không** lặp, **không** im lặng bất thường | **Tách bạch 5/5 vai** · G8 ổn định (H gom đúng 2 câu) · mô tả khớp kịch bản: C = "sáng, đanh, thuyết minh" (đúng *"điềm đạm, khách quan"*), N2 = "trầm buồn, u tối, run" (đúng *"đau đớn, u uất"*), D = "bass điều tra viên", H = "trầm ráp phóng sự", N1 = "hồi hộp, căng thẳng" (đúng lời kể Tracy Edwards) |

**Giới tính N1 trong bản EN:** người nghe mù gọi N1 (đoạn 3 + 8) là **nữ**, trong khi F0 khách quan của N1 bản EN là **187,5 Hz** (trung vị toàn vai) — dải nam 143–190 Hz, và clip mẫu `W_MALE_YOUNG_EN.wav` cùng dải. Cùng hiện tượng với bản VI (người nghe mù nghe N1 là nữ ở 2/2 lượt) — theo AGENTS Q4 đây là **nhiễu mô hình**, không dùng để quyết định giới; đối chiếu khách quan 2 phương pháp + F0 clip mẫu mới là căn cứ quyết định. Ở bản **JA**, người nghe mù nghe N1 là **nam** — cho thấy đây là độ nhạy của bộ mô hình nghe với cao độ trung bình-khá cao của giọng nam trẻ, không phải lỗi tài sản. Người nghe vẫn **phân biệt được** N1 với N2 ở cả 3 ngôn ngữ ⇒ G9/G10 ĐẠT.

## B6. Việc cần người dùng quyết định (không tự sửa — L4 / H23)

| # | Việc | Thực trạng | Phương án nếu người dùng chọn |
|---|---|---|---|
| 1 | Mâu thuẫn nội dung ở `4.02#2` / `4.02#3` | Cả 3 bản đều tự mâu thuẫn: `4.02#2` = "Hàng ngàn phóng viên" (EN: "Thousands" · JA: 数千人) còn `4.02#3` = "Hàng trăm phóng viên" (EN: "Hundreds" · JA: 数百人). Audio đã đọc **nguyên văn** cả hai câu theo kịch bản đã duyệt | Sửa kịch bản 1 trong 2 câu (giữ "ngàn" hoặc giữ "trăm") ⇒ phải sinh lại 1 câu × 3 ngôn ngữ; hoặc giữ nguyên như hiện tại |
| 2 | Giới của N1 (Tracy Edwards) | F0 khách quan 164–188 Hz (2 phương pháp độc lập) ⇒ **nam**, trong dải bắt buộc 143–190 Hz; nhưng người nghe mù bản VI/EN nghe là nữ (JA thì nghe là nam). Tách bạch vai vẫn đúng 5/5 ở cả 3 ngôn ngữ | Nếu muốn chắc chắn nghe ra nam: đổi clip mẫu N1 sang `assets/voice_ref_voxcpm2_extra/M_MID.wav` (165,5 Hz) ⇒ sinh lại **7 câu × 3 ngôn ngữ**. Không tự đổi vì L4 |



