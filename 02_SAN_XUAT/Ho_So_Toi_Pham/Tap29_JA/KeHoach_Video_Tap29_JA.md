# HỒ SƠ SẢN XUẤT TẬP 29 · "NỖI SỢ BỊ BỎ RƠI BỆNH LÝ & ẢO TƯỞNG KIỂM SOÁT TUYỆT ĐỐI" — JA EDITION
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


## B4. Báo cáo sản xuất Audio — JA (đo thật, 2026-11-26)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac Apple Silicon, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H_JA.wav` · D `D_JA.wav` · C `C_JA.wav` · N1 `W_MALE_YOUNG_JA.wav` · N2 `W6_LOW_JA.wav` |
| G14 — giới vai phụ (theo kịch bản) | N1 =「若い男性」⇒ 声は**若い男性** `W_MALE_YOUNG_JA` ✅ · N2 =「中年女性」⇒ 声は**中年女性** `W6_LOW_JA` ✅ — bản gán vai RIÊNG cho Tập 29 (`g9_role_map_JA_t29.json`), KHÔNG sửa bảng chung (Tập 28 giữ nguyên: N1 nữ · N2 nam) |
| Số câu | **240** (parity 1:1 với bản VI/EN/JA — mã câu giống nhau 100 %) |
| Cổng M3b (từng câu) | **234 OK · 6 NGHE · 0 TRIM · 0 REGEN** · regen_ids.txt còn 0 mã ⇒ yêu cầu 0 REGEN / 0 TRIM: ĐẠT |
| Whisper CER (base, CPU) | trung vị **10.34 %** · trung bình **11.56 %** · vượt ngưỡng 15 %: **74/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **2.96**/5,0 · thấp nhất 2.16 · cao nhất 3.88 · dưới 3,0: 139/240 |
| G9 — F0 trung vị trên bản đã sinh | D 84.2 Hz · H 122.4 Hz · N1 172.7 Hz · N2 184.3 Hz · C 228.6 Hz |
| G9 — cặp vai liền kề | H-N1 5.95 nc · N1-H 5.95 nc · H-D 6.48 nc · D-H 6.48 nc · H-C 10.81 nc · C-H 10.81 nc · H-N2 7.08 nc · N2-D 13.56 nc · D-C 17.29 nc (ngưỡng ≥ 4,0 nc) ⇒ ĐẠT |
| Master audio | **2265.26 s (~37.75 phút)** · I = **-16.2 LUFS** (chuẩn −16 ± 1) · TP = **-4.7 dBFS** (≤ −1,5) · LRA = 4.7 LU |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_JA/xuat_ban/Tap29_JA_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_JA/xuat_ban/Tap29_JA.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_JA/xuat_ban/CanNghe_Tap29_JA_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep29_ja.json` · `.work/g9_f0_t29_ja.json` · `.work/audio_s_higgs_JA_t29/qc_voice_sentence.json`

## B5. Kiểm chứng bằng tai — người nghe mù (AGENTS Q1/Q4)

Dựng kit tại `.work/listen_kit_t29/`, upload rồi hỏi `connector__matrix__audios_understand`
**không nói trước đáp án** (prompt chỉ hỏi đặc tính kỹ thuật: mấy giọng, giới, cao độ, tốc độ, âm sắc,
đoạn nào cùng giọng, có cắt cụt/nuốt chữ/lặp/im lặng bất thường không).
Raw trả lời lưu tại `.work/listen_kit_t29/raw_JA.json`; đáp án khoá tại `.work/listen_kit_t29/JA_dap_an_khoa.json`.

| Kit JA | Nội dung (10 đoạn, nối cách 0,7 s) | Kết quả người nghe mù | Kết luận |
|---|---|---|---|
| JA_tach_bach | 5 vai × 2 câu — thứ tự: 1=`1.07#1`(N1) · 2=`3.03#1`(C) · 3=`1.02#1`(H) · 4=`4.07#1`(N2) · 5=`1.10#1`(D) · 6=`5.05#9`(H) · 7=`1.07#7`(N1) · 8=`5.04#7`(C) · 9=`5.03#4`(D) · 10=`4.07#8`(N2) | Nghe ra **5 giọng nói khác nhau** · gom đúng **5/5 vai**: {1,7}=N1 (nam thanh) · {2,8}=C (nữ thuyết minh) · {3,6}=H (nam trầm ráp) · {4,10}=N2 (nữ trung niên) · {5,9}=D (nam bass) · **không** cắt cụt, **không** nuốt chữ, **không** lặp, **không** im lặng bất thường · mô tả khớp kịch bản: C = "điềm đạm, khách quan, thuyết minh học thuật" · N2 = "u sầu, nghẹn ngào, run, giọng nữ trung niên" · D = "trầm sâu, dày, điều tra viên" · H = "khô ráp, chất giọng phóng sự" | **Tách bạch 5/5 vai** · G8 ổn định (H gom đúng 2 câu) |

**Giới tính N1 trong bản JA:** người nghe mù nghe N1 là **nam** ("trung bình đến hơi cao, sáng, phẳng, trần thuật") — khớp F0 khách quan **172,7 Hz** (trung vị toàn vai, trong dải nam 143–190 Hz) và clip mẫu `W_MALE_YOUNG_JA.wav`. Ở bản VI và EN, người nghe mù lại nghe N1 là nữ — cùng một clip giọng, khác độ nhạy của bộ mô hình nghe; theo AGENTS Q4, căn cứ quyết định giới là **đo F0 2 phương pháp độc lập + F0 clip mẫu**, không phải nhận định của người nghe mù.

## B6. Việc cần người dùng quyết định (không tự sửa — L4 / H23)

| # | Việc | Thực trạng | Phương án nếu người dùng chọn |
|---|---|---|---|
| 1 | Mâu thuẫn nội dung ở `4.02#2` / `4.02#3` | Cả 3 bản đều tự mâu thuẫn: `4.02#2` = "Hàng ngàn phóng viên" (EN: "Thousands" · JA: 数千人) còn `4.02#3` = "Hàng trăm phóng viên" (EN: "Hundreds" · JA: 数百人). Audio đã đọc **nguyên văn** cả hai câu theo kịch bản đã duyệt | Sửa kịch bản 1 trong 2 câu (giữ "ngàn" hoặc giữ "trăm") ⇒ phải sinh lại 1 câu × 3 ngôn ngữ; hoặc giữ nguyên như hiện tại |
| 2 | Giới của N1 (Tracy Edwards) | F0 khách quan 164–188 Hz (2 phương pháp độc lập) ⇒ **nam**, trong dải bắt buộc 143–190 Hz; người nghe mù bản JA nghe là nam, bản VI/EN nghe là nữ. Tách bạch vai vẫn đúng 5/5 ở cả 3 ngôn ngữ | Nếu muốn chắc chắn nghe ra nam: đổi clip mẫu N1 sang `assets/voice_ref_voxcpm2_extra/M_MID.wav` (165,5 Hz) ⇒ sinh lại **7 câu × 3 ngôn ngữ**. Không tự đổi vì L4 |



