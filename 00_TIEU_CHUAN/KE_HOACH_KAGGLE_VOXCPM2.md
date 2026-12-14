# KẾ HOẠCH — SINH AUDIO BẰNG VOXCPM2 TRÊN KAGGLE (0 ĐỒNG)

> Lập 11/12/2026 · **bản 2** (review: đơn vị = 1 tập × 3 ngôn ngữ; viết lại QC theo quy trình Mac M2 đã chạy thật). Trạng thái: **ĐỀ XUẤT, chưa chạy thử**. Mọi số thời gian là **ước lượng** — thay bằng số đo thật sau Giai đoạn 2 (L3).
> VoxCPM2 trên Kaggle là **engine mới**: luật Higgs không tự áp dụng; kết quả đo ghi thành `00_TIEU_CHUAN/QUY_TAC_VOXCPM2_KAGGLE.md` (L6). Phương án dự phòng: `KE_HOACH_RUNPOD_VOXCPM2.md`.
> QC lấy khung từ `QUY_TAC_HIGGS_MAC.md` (M1–M7, mục 6–7) + `run_audio_qc.py` — **dùng lại công cụ có sẵn, không viết pipeline mới**.

## 0. Hiện trạng ĐÃ ĐO (kiểm Kaggle 11/12/2026)

Đã có chạy thử VoxCPM2 trên Kaggle cho **Tập 32** (09/12/2026, mã: `.work/kaggle_voxcpm_t32/`, `build.py` + `kernel_template.py`, dataset `chiduong2026/amber-eyes-voxcpm-t32`; ghi chú trong code: "chỉ để SO SÁNH với Higgs — chưa vào sản xuất"). Kernel `amber-eyes-voxcpm-pilot1`, `-full-vi`, `-full-en`: COMPLETE.

| Lượt | Câu | Lời (s) | GPU-giây sinh | **RTF T4** | Thời gian kernel | PASS / FLAG (CER > 12 %) | Lần thử TB |
|---|---|---|---|---|---|---|---|
| pilot1 VI | 8 | — | — | 4,08 | ~19 phút (cả 3 NN × 2 mode) | 5 / 3 | 1,8 |
| pilot1 EN | 8 | — | — | 2,57 | | 7 / 1 | 1,2 |
| pilot1 JA | 8 | — | — | 3,08 | | 6 / 2 | 1,5 |
| **full VI** | **240** | **2.015** | **5.904** | **2,93** | **~65 phút** (2× T4) | **214 / 26** | 1,3 |
| full EN | ? | | | | | **chưa tải output về** | |

**Kết luận đo được:**
- **RTF thật trên T4 ≈ 2,6–4,1 (chậm hơn thời gian thực ~3 lần)**, không phải 0,6–1,2 như ước ở bản 2 ⇒ **mọi ước lượng thời gian ở mục 1 đã sửa theo số đo**.
- 1 ngôn ngữ (240 câu, 33,6 phút lời) ≈ **65 phút kernel** (gồm sinh + Whisper large-v3, tối đa 3 lần thử, 2 T4) ⇒ **1 tập × 3 NN ≈ 3,3 giờ quota** ⇒ **~8 tập/tuần** với 30 giờ (ít hơn nếu sinh lại nhiều).
- 26/240 câu VI FLAG; phần lớn là **câu `#1` đầu element** (`1.02#1`, `1.04#1`, `2.04#1`…) ⇒ nghi cắt đầu câu hoặc lỗi ASR A15 ⇒ cần `qc_head_gate.py`.
- Kernel hiện có: sinh + Whisper large-v3 + kiểm câm (`max_sil_s ≤ 1,3`) + chọn take, **CHƯA có**: `qc_head_gate` (CUT/EXTRA), UTMOS, F0/G9, A16 sha256, cắt đuôi M3, `vi_numbers`/`ja_cer` chuẩn hoá. Ngưỡng `th = 0,12` là CER chung cho mọi ngôn ngữ.
- Kernel **tải model từ HuggingFace mỗi lần** (`enable_internet: true`) ⇒ mất vài phút/kernel; nên lưu thành dataset.

⇒ **Không cần dựng từ đầu**: kế hoạch dưới đây = **nâng cấp `kaggle_voxcpm_t32/` thành công cụ chung cho mọi tập** (bỏ cứng `t32`, cấu hình theo `AE_EP`, L8) + bổ sung các bước QC còn thiếu.

## 1. Đơn vị và giới hạn

**Đơn vị sản xuất = 1 TẬP = 3 ngôn ngữ (VI + EN + JA)**, ~220–250 câu × 3 ≈ **700 câu, ~75 phút lời**. Tập chỉ "xong" khi **cả 3 ngôn ngữ** qua QC.

| Giới hạn Kaggle | Giá trị (cần kiểm lại trên tài khoản) | Hệ quả |
|---|---|---|
| Quota GPU | ~30 giờ/tuần | Lập kế hoạch theo tuần |
| Một phiên | tối đa 12 giờ | Mỗi kernel ≤ ~10 giờ việc, chạy tiếp được |
| GPU | 2× T4 16 GB | **Mỗi GPU một ngôn ngữ**; ngôn ngữ thứ 3 chia đôi theo hồi |
| Đầu ra | `/kaggle/working` ~20 GB | Nén theo tập × ngôn ngữ |
| Đầu vào | Dataset | Model, giọng mẫu, jobs |

**Thời gian cho 1 tập (3 ngôn ngữ) — theo số đo Tập 32 (mục 0):**

| Việc | Thời gian kernel (2× T4) |
|---|---|
| VI: sinh + Whisper + tối đa 3 lần thử (đo thật) | ~65 phút |
| EN, JA (RTF pilot thấp hơn VI) | ~50–65 phút mỗi NN |
| QC bổ sung (`qc_head_gate`, UTMOS, F0) — ước | +10–20 phút / NN |
| **Cộng** | **~3–4 giờ quota / tập** |

⇒ ~30 giờ/tuần ≈ **7–9 tập/tuần** (quota Kaggle tính theo thời gian phiên, 2 T4 không nhân đôi quota). Chi phí **0 đồng**. Một kernel 12 giờ chứa được **~3 tập**.

---

## 2. Dataset Kaggle

| Dataset | Nội dung |
|---|---|
| `amber-eyes-voxcpm2-model` | trọng số + wheel (tạo 1 lần; kernel sau không cần internet) |
| `amber-eyes-voice-ref-voxcpm2` / `…-en` / `…-ja` | giọng mẫu theo ngôn ngữ — **CẤM trộn** (§4.4 QUY_TAC_AUDIO_HIGGS). JA **đã có** (dùng sản xuất Higgs từ Tập 02 JA): bảng `.work/g9_role_map_JA.json` (+ bảng riêng từng tập `_JA_tXX`), clip `H_JA` · `D_JA` · `C_JA` · `N1_JA` · `N2_JA` (+ `W_MALE_YOUNG_JA`, `W5_HIGH_JA`). F0 trên giọng mẫu ≠ F0 khi VoxCPM2 đọc ⇒ đo lại G9 ở GĐ2 |
| `amber-eyes-qc-models` | Whisper (`base` + `large-v3`), UTMOSv2, (tuỳ chọn) WeSpeaker, DNSMOS |
| `amber-eyes-voxcpm2-jobs` | `jobs_tXX_{vi,en,ja}.json` + `tts_manifest_*_tXX.json` (mã câu, vai, văn bản đọc đã qua `vi_numbers`) |

## 3. Quy trình theo giai đoạn

### GĐ0 — Chuẩn bị trên máy nhà (0 đồng)
1. Kịch bản **cả 3 ngôn ngữ** đã chốt, **cùng bộ mã câu** (H23; Tập 09 từng lệch VN 207 / EN-JA 199 câu ⇒ `KeyError`). Kiểm: số câu và mã câu 3 ngôn ngữ trùng nhau.
2. `.work/voxcpm2_make_jobs.py --ep XX` xuất jobs + manifest cho **cả 3 ngôn ngữ một lần**; in số câu mỗi vai × ngôn ngữ.
3. `.work/kaggle_voxcpm2/kernel.py` (mục 4). **Hỏi người dùng duyệt** (L4: đổi engine giọng).

### GĐ1 — Dựng môi trường (1 kernel, ~1 giờ)
Cài VoxCPM2, kiểm chạy được trên T4 (fp16/fp32, tắt flash-attn nếu lỗi), lưu model + QC models thành dataset. Kiểm điều khoản thương mại → `provenance.json` (L7).

### GĐ2 — Chạy thử 1 hồi × 3 ngôn ngữ — CỔNG BẮT BUỘC
Chạy đủ quy trình mục 4 trên ~50 câu × 3 ngôn ngữ. Mục tiêu:
- đo **RTF thật**, tính lại năng suất tuần;
- đo **CER nền** của Whisper trên từng ngôn ngữ với VoxCPM2 ⇒ **chốt ngưỡng multi-take** (mục 4, bước Q3);
- đo **F0 trung vị 5 vai × 3 ngôn ngữ** ⇒ bảng mốc vai + kiểm G9/G14;
- ghi phân bố UTMOS (+ SIM/DNSMOS nếu dùng) ⇒ chốt ngưỡng từ số đo.

**DỪNG — người dùng nghe duyệt** (G8, G10) cả 3 ngôn ngữ.

### GĐ3 — Sản xuất: mỗi kernel ≤ 3 tập (≤ 10 giờ)
Cập nhật dataset jobs → Save & Run All. **Kiểm log ≥ 30 phút/lần** (L11). Kernel xong ⇒ tải về, đối chiếu sha256 với `qc_voice_sentence.json`.

### GĐ4 — Trên Windows
`voice_role_check.py` (người dùng nghe) → `build_audio3.py` + cổng bước 6 (`qc_pause_gate`, LUFS, câm, `qc_wave_gate`, `qc_voice_gap`) → bước 7–11.

---

## 4. QC — chạy TRONG kernel, ngay sau khi sinh (theo `run_audio_qc.py`)

**Nguyên tắc** (từ M2 của Mac): **sinh xong toàn bộ một ngôn ngữ ⇒ giải phóng VoxCPM2 khỏi VRAM ⇒ mới nạp model QC.** QC chạy trên GPU Kaggle (miễn phí, nhanh hơn CPU máy nhà nhiều lần), nên dùng được Whisper `large-v3`.

Mỗi ngôn ngữ đi qua 7 bước; **file cuối = take đạt mọi cổng cứng, điểm cao nhất**.

| Bước | Việc | Công cụ | Cổng (ĐẠT khi) | Trượt ⇒ |
|---|---|---|---|---|
| **Q1** Sinh take 0 | 1 take/câu, cắt đuôi câm > 0,8 s @ −45 dBFS (M3), resample **24 kHz** | `kernel.py` | đủ 100 % câu | chạy tiếp |
| **Q2** Câm & độ dài | câm giữa > 1,0 s · có lời < 70 % · câm đầu > 0,5 s / đuôi > 0,8 s · dài > 1,6 × dự kiến | `qc_voice_sentence.py --fix --asr` (M3b) | 0 REGEN, 0 TRIM | REGEN ⇒ vào danh sách sinh lại; NGHE ⇒ ghi vào `CanNghe` (M3c: cờ "có lời < 70 %" ở giọng trầm có thể là hiện tượng đo) |
| **Q3** Đúng chữ | Whisper CER so kịch bản (`vi_numbers` cả 2 vế, Q3a) | Whisper `large-v3` trên GPU | CER ≤ **ngưỡng theo ngôn ngữ** | vào danh sách sinh lại |
| **Q4** Đầu / đuôi câu | đầu bị cắt (M3e), cắt đúng ranh giới từ (M3h), đọc thừa đuôi (M3d/M3f — JA căn ký tự) | `qc_head_gate.py --tail` | 0 CUT, 0 EXTRA | vào danh sách sinh lại; UNKNOWN ⇒ nghe |
| **Q5** Sinh lại + chọn take | sinh take 1, 2, 3 (seed mới) cho câu trượt; **tối đa 3 vòng** | `kernel.py` + Q2–Q4 trên take mới | có take đạt Q2+Q3+Q4 | sau 3 vòng vẫn trượt ⇒ **giữ take tốt nhất, ghi "người quyết"** (exit 1) — không sinh vô hạn |
| **Q6** Chốt bộ cuối (A16) | chạy lại Q2 + Q4 trên **bộ file cuối**, so **sha256** (không dùng mtime) | `qc_voice_sentence.py`, `qc_head_gate.py` | 0 REGEN · 0 CUT · 0 EXTRA | quay Q5 |
| **Q7** Chất lượng & vai | UTMOSv2 · F0 trung vị từng câu so mốc vai | `measure_quality_utmos.py` + F0 | UTMOS TB ≥ **3,0** (Mac đạt 3,37–3,46); F0 lệch mốc vai ≤ ~1,5 nửa cung | UTMOS thấp ⇒ nghe; F0 lệch ⇒ sinh lại (nguy cơ "thành người khác", G8) |

**Ngưỡng CER (Q3) — chốt ở GĐ2, mốc khởi điểm:**

| Ngôn ngữ | Mac (Whisper `base` CPU) | Kaggle (`large-v3` GPU) — giả định, phải đo |
|---|---|---|
| EN | > 2 % ⇒ sinh lại | > 2 % |
| VI | > 15 % (CER nền 8–12 % do ASR yếu) | ~5–8 % — đặt = CER nền đo ở GĐ2 + biên |
| JA | > 15 % | ~5–8 %, như trên |

Lưu ý ASR (A15, Q6): đệm 0,5 s im lặng đầu file; câu trượt **chạy ASR lần 2** trước khi sinh lại; **CER cao ≠ lỗi TTS** (tên riêng phiên âm) ⇒ câu nghi ngờ phải nghe.

**Xếp hạng khi có nhiều take đạt cổng cứng:** ưu tiên CER thấp nhất; hoà ⇒ UTMOS cao hơn. (SIM WeSpeaker / DNSMOS từ quy trình người dùng gửi: **thêm như chỉ số phụ** nếu GĐ2 cho thấy chúng tách được take tốt/xấu; chuẩn hoá 0–1 trong nhóm take trước khi cộng.)

**Đầu ra mỗi tập × ngôn ngữ:** WAV 24 kHz · `qc_voice_sentence.json` (sha256) · `regen_ids.txt` (rỗng) · `quality_qc_utmos_epXX_<lang>.json` · `CanNghe_TapXX_<LANG>_voxcpm2.md` (câu NGHE/UNKNOWN/người quyết).

## 5. Kernel — cấu trúc

```
GPU0: VI (toàn tập)       → giải phóng → QC VI
GPU1: EN (toàn tập)       → giải phóng → QC EN
sau đó: JA chia đôi theo hồi cho GPU0/GPU1 → QC JA
vòng sinh lại Q5 cho cả 3 ngôn ngữ (gom câu trượt)
```
- Bỏ qua câu đã có file ⇒ hết 12 giờ thì chạy kernel mới tiếp tục.
- **CẤM 2 tiến trình ghi cùng một ngôn ngữ** (M7).
- Log `[tXX LANG GPUn] bước i/total RTF CER` + `status.json`; dừng an toàn ở ~10 giờ.

## 6. Theo dõi quota

| Tuần | Kernel | Tập (×3 NN) | Giờ GPU | RTF TB | % câu sinh lại VI/EN/JA | Quota còn |
|---|---|---|---|---|---|---|
| thử | | 1 hồi | | | | |

## 7. Rủi ro

| Rủi ro | Phòng |
|---|---|
| VoxCPM2 không chạy trên T4 (bf16/flash-attn) | Kiểm ở GĐ1; fp16/fp32 |
| VRAM: TTS + Whisper large-v3 cùng lúc | Tách pha (M2), giải phóng trước QC |
| Một ngôn ngữ trượt nhiều ⇒ tập không xong | Giới hạn 3 vòng; câu còn lại ⇒ người quyết |
| Phiên bị cắt 12 giờ | Dừng an toàn 10 giờ; chạy tiếp theo file có sẵn |
| Kaggle đổi quota | RunPod dự phòng |
| Giọng khác Higgs đã phát hành | Người dùng quyết phạm vi (L4) |

## 7b. Việc kỹ thuật tiếp theo (theo thứ tự)
1. Tải output `amber-eyes-voxcpm-full-en` về, chạy `analyze.py` ⇒ có số đo EN thật. Chạy full JA (chưa có).
2. Chạy `qc_head_gate.py --tail` + `qc_voice_sentence.py` trên 240 file VI đã có ⇒ biết 26 câu FLAG là lỗi cắt đầu thật hay lỗi ASR (A15).
3. Nghe so sánh VoxCPM2 vs Higgs Tập 32 (người dùng) ⇒ quyết có chuyển engine không (L4).
4. Nếu chuyển: tổng quát hoá `kaggle_voxcpm_t32/` → `kaggle_voxcpm/` (theo `AE_EP`), thêm bước Q4/Q6/Q7, ngưỡng CER theo ngôn ngữ, model thành dataset.

## 7c. Nhịp đọc VoxCPM2 so với Higgs (đo 11/12/2026, Tập 32 VI, 240 câu)

| Đo | VoxCPM2 | Higgs | Ghi chú |
|---|---|---|---|
| Tiếng/giây theo độ dài file câu (trung vị) | 3,81 | 4,07 | Tổng độ dài câu VoxCPM2 dài hơn 2,7 % |
| Độ dài câu Higgs / VoxCPM2 theo vai (trung vị) | | | **C 1,082** (VoxCPM2 nhanh hơn ~8 %) · N2 1,053 · N1 1,038 · H 0,951 · D 0,911 |
| Tốc độ khớp miệng VoxCPM2 (chỉ tính lúc đang nói) | H 4,45 · D 5,78 · C 5,22 · N1 4,34 · N2 5,87 tiếng/s | chưa đo được | stems Higgs T32 là `_PSEUDO` (có nhạc) |
| Khoảng lặng trong câu VoxCPM2 | 21,3 % | chưa đo | |

**Nguyên nhân gốc:** payload có `speed` theo vai (VI: H 0,88–0,90 · D 0,95–0,97 · C 0,92 · N 0,95; EN/JA 0,95–1,0) — Higgs áp dụng, còn **kernel VoxCPM2 bỏ qua `speed`** (VoxCPM2 không có tham số tốc độ) ⇒ đọc ở nhịp tự nhiên của giọng mẫu. Cảm nhận "nhanh hơn" khớp nhất với vai **C** (+8 %) và các vai phụ; H/D thì VoxCPM2 không nhanh hơn theo độ dài file — có thể do ít ngắt trong câu ⇒ **phải nghe + đo lại trên Tập 37**.

**Cách điều chỉnh (đề xuất, theo thứ tự ưu tiên):**
1. **Kéo giãn sau khi sinh theo vai** (time-stretch giữ cao độ: `rubberband`/`atempo`), hệ số = nhịp đích / nhịp đo, **chỉ trong khoảng 0,92–1,00** (dưới 0,92 dễ nghe méo). Đích: khớp nhịp Higgs đã phát hành của cùng vai × ngôn ngữ, hoặc theo `speed` của payload. Kéo giãn xong **phải đo lại F0** (G8: không đổi giọng) và CER.
2. **Tăng `_pause_after` giữa câu** (A13) nếu sau bước 1 vẫn thấy dồn — cổng `qc_pause_gate` vẫn là chuẩn.
3. Thử `cfg_value`/`inference_timesteps` khác hoặc giọng mẫu đọc chậm hơn — chỉ khi 1–2 không đủ (đổi giọng mẫu ⇒ L4).

## 7d. Kế hoạch Tập 37 (VoxCPM2 trên Kaggle)

Đầu vào đã sẵn: `edition.py` khối `"37"` đã sửa (vụ Nguyễn Đức Anh), payload VI 221 · EN 234 · JA 223 câu.

| Bước | Việc | Quota | Cổng |
|---|---|---|---|
| 0 | Sinh `acting_tap37_EN.json`, `_JA.json`; `qc_pause_gate --pre` 3 NN | 0 | ĐẠT A13 |
| 0b | `g9_role_map_t37` (+`_EN`/`_JA`): N1 = nam trẻ (chờ người dùng chốt) | 0 | G9/G14 trên giọng mẫu |
| 1 | Tổng quát hoá `kaggle_voxcpm_t32` → nhận `--ep 37`, dataset `amber-eyes-voxcpm-t37` (payload + giọng mẫu VI) | 0 | chạy `--dry-run` |
| 2 | **Pilot Hồi 1 × 3 NN** (~45 câu/NN) | ~30 phút | đo nhịp theo vai (7c), CER, F0, `qc_head_gate`; **người dùng nghe, chốt hệ số kéo giãn** |
| 3 | Full VI · EN · JA (3 kernel hoặc 1 kernel tuần tự) | ~3–3,5 giờ | Q2–Q6 (mục 4) |
| 4 | Kéo giãn theo vai (7c-1) → đo lại F0, CER, M3b, sha256 (A16) | 0 (máy nhà) | 0 REGEN · 0 CUT · F0 lệch ≤ 0,5 nc so với trước kéo giãn |
| 5 | `voice_role_check` (người dùng nghe) → `build_audio3.py` + cổng bước 6 | 0 | AGENTS bước 6 |

## 8. Việc người dùng phải làm
- [ ] Duyệt kế hoạch bản 2.
- [ ] Xác minh SĐT Kaggle, kiểm quota tuần thực tế.
- [ ] Nghe duyệt GĐ2 (cả 3 ngôn ngữ) trước khi chạy lô.
