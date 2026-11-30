# HỒ SƠ SẢN XUẤT TẬP 29 · "NỖI SỢ BỊ BỎ RƠI BỆNH LÝ & ẢO TƯỞNG KIỂM SOÁT TUYỆT ĐỐI" — VI EDITION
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

## B4. Báo cáo sản xuất Audio — VI (đo thật, 2026-11-26)

| Mục | Số đo |
|---|---|
| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac Apple Silicon, RAM 16 GB |
| Giọng mẫu | VoxCPM2 (tự tạo): H `H.wav` · D `D_NEW_subbass-husky_t02.wav` · C `C_NEW_alto-brisk_t03.wav` · N1 `W_MALE_YOUNG.wav` · N2 `W6_LOW.wav` |
| G14 — giới vai phụ (theo kịch bản) | N1 = "Nam thanh niên" ⇒ giọng **nam trẻ** `W_MALE_YOUNG` ✅ · N2 = "Nữ trung niên" ⇒ giọng **nữ trung niên** `W6_LOW` ✅ — bản gán vai RIÊNG cho Tập 29 (`g9_role_map_t29.json`), KHÔNG sửa bảng chung (Tập 28 giữ nguyên: N1 nữ · N2 nam) |
| Số câu | **240** (parity 1:1 với bản VI/EN/JA — mã câu giống nhau 100 %) |
| Cổng M3b (từng câu) | **239 OK · 0 NGHE · 0 TRIM · 1 REGEN** · regen_ids.txt còn 1 mã ⇒ yêu cầu 0 REGEN / 0 TRIM: TRƯỢT |
| Whisper CER (base, CPU) | trung vị **11.53 %** · trung bình **12.29 %** · vượt ngưỡng 15 %: **63/240** câu |
| UTMOSv2 MOS (CPU) | trung bình **2.56**/5,0 · thấp nhất 1.33 · cao nhất 3.41 · dưới 3,0: 218/240 |
| G9 — F0 trung vị trên bản đã sinh | D 87.6 Hz · H 121.2 Hz · N1 171.4 Hz · N2 183.2 Hz · C 206.9 Hz |
| G9 — cặp vai liền kề | H-N1 6.00 nc · N1-H 6.00 nc · H-D 5.62 nc · D-H 5.62 nc · H-C 9.26 nc · C-H 9.26 nc · H-N2 7.15 nc · N2-D 12.78 nc · D-C 14.88 nc (ngưỡng ≥ 4,0 nc) ⇒ ĐẠT |
| Master audio | **2174.22 s (~36.24 phút)** · I = **-16.3 LUFS** (chuẩn −16 ± 1) · TP = **-4.7 dBFS** (≤ −1,5) · LRA = 3.3 LU |

- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/xuat_ban/Tap29_master.mp3`
- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/xuat_ban/Tap29.srt`
- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/xuat_ban/CanNghe_Tap29_VI_higgs.md`
- Số đo QC gốc: `.work/quality_qc_utmos_ep29_vi.json` · `.work/g9_f0_t29_vi.json` · `.work/audio_s_higgs_t29/qc_voice_sentence.json`

## B5. Kiểm chứng bằng tai — người nghe mù (AGENTS Q1/Q4)

Dựng kit tại `.work/listen_kit_t29/` (`.work/build_listen_kit_t29.py`), upload rồi hỏi
`connector__matrix__audios_understand` **không nói trước đáp án**.

| Kit | Nội dung | Kết quả người nghe mù | Kết luận |
|---|---|---|---|
| A | `4.11#1` (câu bị cờ M3b) + 2 câu H khác | Chép **trọn vẹn** cả 3 câu · **1 người** nói xuyên suốt (G8 ổn định) · **không** cắt cụt, **không** nuốt chữ, **không** lặp · **không** có khoảng im lặng bất thường | `4.11#1` **ĐẠT** — cờ M3b là **sai sót của phép đo timestamp Whisper**, không phải lỗi audio |
| C | 5 vai × 1 câu (H·D·N2·N1·C·H), thứ tự xáo trộn | Nghe ra **4 giọng khác nhau (2 nam, 2 nữ)** · gom đúng: đoạn 1 + đoạn 6 = cùng một người (H) · đoạn 2 = giọng nam rất trầm (D) · đoạn 3 + 5 = hai giọng nữ (N2 + C) · đoạn 4 = một giọng riêng (N1) | **Tách bạch 5/5 vai** — không nhầm vai nào với vai khác |
| D | 5 vai × 1 câu, bố trí khác (H·D·N2·N1·C·H) | Nghe ra **5 giọng khác nhau** · đoạn 1 + 6 = cùng một giọng (H) · đoạn 2, 3, 4, 5 = 4 giọng hoàn toàn độc lập · mô tả khớp: đoạn 3 = "hơi trầm, đượm buồn, breathy" (N2 — đúng *"đau đớn, u uất"* của kịch bản) · đoạn 5 = "sáng, đanh, gọn" (C — đúng *"điềm đạm, khách quan"* của kịch bản) | Lần 2 xác nhận **tách bạch 5/5 vai** + **G8 ổn định** (H gom đúng 2 câu) |
| B | 5 vai × 2 câu (10 đoạn) | Bộ lọc an toàn từ chối (nội dung true-crime) | Không dùng được — đã thay bằng kit C + kit D |

**Đối chiếu khách quan cho giới tính N1 (AGENTS Q4 — quyết định lớn cần ≥ 2 phép thử + F0):**

| File | F0 (autocorrelation) | F0 (YIN) | Nhận định |
|---|---|---|---|
| N1 `1.07#1` | 164,4 Hz | 164,9 Hz | nam |
| N1 `1.07#6` (đoạn người nghe mù nghe là nữ) | 171,4 Hz | 171,8 Hz | **nam** — dải an toàn 143–190 Hz |
| N1 `1.07#7` | 180,5 Hz | 177,6 Hz | nam |
| N2 `4.07#7` | 175,2 Hz | 176,3 Hz | nữ |
| C `5.04#5` | 203,4 Hz | 202,7 Hz | nữ |
| H `1.02#1` | 122,8 Hz | 124,6 Hz | nam |
| D `1.10#1` | 82,8 Hz | 82,9 Hz | nam |
| Mẫu `W_MALE_YOUNG.wav` | 177,8 Hz | 181,6 Hz | nguồn của N1 |

⇒ Hai phương pháp đo độc lập + F0 clip mẫu đều xác nhận **N1 là giọng nam**. Nhận định "nữ" của người nghe mù ở **cả hai** kit C và kit D là nhiễu mô hình theo cùng hướng (AGENTS Q4) — tuyệt đối không dùng để quyết định giới.

**Điểm cần người dùng cân nhắc (không tự sửa — L4 đổi giọng nhân vật phải có người dùng đồng ý):** giọng N1 (`W_MALE_YOUNG`, mô tả VoxCPM2 là *"a young man … light youthful timbre"*) có F0 164–181 Hz — cao hơn giọng nam trung bình, nên **người nghe mù có xu hướng nghe là nữ** (2/2 lượt nghe). Tuy vậy:
- F0 nằm trong dải bắt buộc 143–190 Hz của AGENTS (G14 bước 3) ⇒ ĐẠT;
- hai phương pháp đo độc lập đều cho F0 nam, khớp clip mẫu 177,8 Hz;
- người nghe mù vẫn **phân biệt được** N1 với N2 (khác hẳn về âm sắc: N2 "hơi trầm, đượm buồn, breathy" · N1 "trung bình-cao, sáng") ⇒ G9/G10 ĐẠT.

Nếu muốn N1 **chắc chắn** nghe ra là nam, phải đổi sang clip nam trầm hơn (ví dụ `assets/voice_ref_voxcpm2_extra/M_MID.wav`, 165,5 Hz) ⇒ sinh lại 7 câu × 3 ngôn ngữ. **Không tự đổi** vì L4.

## B6. Việc cần người dùng quyết định (không tự sửa — L4 / H23)

| # | Việc | Thực trạng | Phương án nếu người dùng chọn |
|---|---|---|---|
| 1 | Mâu thuẫn nội dung ở `4.02#2` / `4.02#3` | Cả 3 bản đều tự mâu thuẫn: `4.02#2` = "Hàng ngàn phóng viên" (EN: "Thousands" · JA: 数千人) còn `4.02#3` = "Hàng trăm phóng viên" (EN: "Hundreds" · JA: 数百人). Audio đã đọc **nguyên văn** cả hai câu theo kịch bản đã duyệt | Sửa kịch bản 1 trong 2 câu (giữ "ngàn" hoặc giữ "trăm") ⇒ phải sinh lại 1 câu × 3 ngôn ngữ; hoặc giữ nguyên như hiện tại |
| 2 | Giới của N1 (Tracy Edwards) | F0 khách quan 164–181 Hz (2 phương pháp độc lập) ⇒ **nam**, trong dải bắt buộc 143–190 Hz; người nghe mù bản VI nghe là nữ (2/2 lượt), bản JA nghe là nam. Tách bạch vai vẫn đúng 5/5 ở cả 3 ngôn ngữ | Nếu muốn chắc chắn nghe ra nam: đổi clip mẫu N1 sang `assets/voice_ref_voxcpm2_extra/M_MID.wav` (165,5 Hz) ⇒ sinh lại **7 câu × 3 ngôn ngữ**. Không tự đổi vì L4 |

