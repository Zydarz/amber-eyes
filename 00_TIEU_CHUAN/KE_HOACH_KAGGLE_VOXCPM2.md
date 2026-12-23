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

## 7e. Pipeline TikTok (VoxCPM2) — bản dùng chung, tham số hoá theo tập (18/12/2026)

> Áp dụng cho **mọi tập TikTok** (TK15, TK16, …). Thay cho các thư mục rời `tk13/`, `tk14/`: mọi script nằm trong **`.work/kaggle_voxcpm/tk/`**, tham số hoá bằng `--ep XX` (L8 — không viết script riêng cho một tập).

| Bước | Lệnh | Việc |
|---|---|---|
| 1 | `py -3 .work/kaggle_voxcpm/tk/build.py --ep 15` | Sinh payload (3 ngôn ngữ) + thư mục kernel `ep15/kernel_tk15-full`. **Tự kiểm mã câu khớp 100 % giữa VI/EN/JA** (H23) trước khi tốn GPU |
| 2 | `kaggle kernels push -p ep15/kernel_tk15-full` | Đẩy kernel (2 × T4) |
| 3 | `py -3 .work/kaggle_voxcpm/tk/watch.py --ep 15` | Theo dõi + tải output (tự thử lại khi Kaggle lỗi SSL) |
| 4 | `py -3 .work/kaggle_voxcpm/tk/build_master.py --ep 15` | Dựng 18 master (BGM + ambience + loudnorm 2 lượt) |
| 5 | `py -3 .work/kaggle_voxcpm/tk/qc.py --ep 15` | QC: CER · F0 YIN · G9/G14 · cổng master (LUFS/TP/45–95 s/câm) + `CanNghe_TK15_*.md` |
| 6 | `py -3 .work/kaggle_voxcpm/tk/build_g14.py --ep 15 --targets=vi:TK1.01#8,…` | Kernel **vòng 2**: 8 take/câu cho câu FLAG thật (chỉ câu thật, **không** sinh lại vai phụ nếu G14 đã đạt) |
| 7 | `py -3 .work/kaggle_voxcpm/tk/select_g14.py --ep 15` | Chọn take theo cổng (CER ≤ 12 % · câm ≤ 1,3 s · F0 lệch ≤ 2 nc) + **vá vào bản đọc** (backup `.work/_cu/tkXX_g14_ban_goc/`) |
| 8 | `py -3 .work/kaggle_voxcpm/tk/report.py / prov.py / doc.py --ep 15` | Báo cáo + `provenance.json` (L7) + ghi vào `KE_HOACH_CLIP_TAPXX*.md` (L6) |

### ⚠ LỖI ĐÃ Gặp — duck BGM bị áp HAI LẦN (TK14)

`build_master_tk14.py` dòng `bgm = bgm * gain` rồi lại `mix = voice + bgm * gain + amb` ⇒ **gain áp 2 lần** ⇒ BGM bị đẩy xuống **−60,7 dBFS khi nói** (thấp hơn giọng 45,9 dB ⇒ **không nghe được** dưới giọng). TK13 áp 1 lần ⇒ BGM **−37,7 dBFS** (thấp hơn giọng 22,9 dB ⇒ nghe được nền nhạc).
Đo lại bằng `.work/_measure_bgm_duck.py` (chạy trên chính audio giọng của TK14).

**Luật:** duck BGM **đúng 1 lần** (đúng ý A2/A9). Script dùng chung `.work/kaggle_voxcpm/tk/build_master.py` đã sửa, có công tắc `AE_TK_BGM_DUCK=1` (mặc định) / `2` (y hệt TK14) để dựng lại khi cần.

### ⚠ Lỗi khác

- **Worker `multiprocessing` (Windows `spawn`) không thấy hàm nạp ở `if __name__ == "__main__"`** ⇒ `qc.py` phải nạp `voxcpm_yin_f0` **ở cấp module**, nếu không `NameError: name 'yin' is not defined` khi đo F0 song song.
- **Whisper JA nghe "Amber Eyes" ra nhiều biến thể** → `cer_norm.py` phải có đủ danh sách katakana **và** chuỗi Latin (TK15 gặp `Unrealize`, `アンベレアイズ`, `アンバラアイズ`; TK16 gặp `アンベアイズ`). Không có ⇒ 6–8 câu CTA bị báo lỗi đọc giả.
- **Kaggle CLI hay lỗi SSL (`SSLEOFError`) giữa chừng** khi tải output ⇒ **phải thử lại**; lỗi mạng tạm thời **không** phải kernel hỏng (`watch.py` đã tự phân biệt).

### Kết quả đo (18/12/2026)

| Tập | Câu/ngôn ngữ | FLAG thật | artifact ASR | Master đạt | G14 |
|---|---|---|---|---|---|
| TK15 | 51 × 3 | 1 (JA `TK6.01#1`) | 6 (JA CTA) | **18/18** | không trượt |
| TK16 | 51 × 3 | 2 (JA `TK1.01#1`, `TK5.01#6`) | 4 JA CTA + 2 VI (số) | **18/18** | không trượt |

- Vòng 2 (`tk15-g14`, `tk16-g14`, 8 take/câu): **không câu nào có take đạt cổng** ⇒ giữ bản gốc, đưa vào `CanNghe_*` — cùng tiền lệ TK14.
- Thời gian kernel vòng 1: **~30 phút/tập** (2 × T4, 153 câu, 3 take/câu tối đa).


## 7f. TikTok Tập 17 & 18 — VoxCPM2 trên Kaggle (19/12/2026)

> 51 câu × 3 ngôn ngữ × 2 tập = **306 câu**, dùng **đúng pipeline dùng chung** của §7e (`--ep 17` / `--ep 18`) — không copy script riêng (L8/A19).

### Quyết định của người dùng (19/12/2026)

| # | Vấn đề | Quyết định |
|---|---|---|
| 1 | SPEC Tập 17/18 trỏ **9 file BGM chưa có** trong `assets/bgm` (`bgm_turpin_ambient`, `bgm_tension_pulse`, `bgm_psychological_drone`, `bgm_acid_drone`, `bgm_reflective_outro`, `bgm_dark_investigation`, `bgm_courtroom_tension`, `bgm_turpin_hope`, `bgm_turpin_tension`) | **Map sang track có sẵn theo cảm xúc từng clip** (bảng `BGM_FALLBACK` trong `tk_common.py`) |
| 2 | Tập 18 có **vai mới `N`** (nhân chứng bà Kay Woodcock) | Dùng **giọng N1**: VI `W6_LOW.wav` · EN `N1_EN.wav` · JA `N1_JA.wav` (cần người duyệt theo L4) |
| 3 | Mức duck BGM khi trộn master | **1 lần** (−37,7 dBFS, nghe được dưới giọng — đúng A2/A9, y Tập 13) |

### Ba "khác biệt đầu vào" phải đi qua helper dùng chung (A20)

1. **Số trong lời đọc** — Tập 18 EN viết số thô (`2019`, `9`, `2020`, `12`, `30`) ⇒ chuẩn hoá bằng `en_read_text` (`.work/kaggle_voxcpm/tk/en_norm.py`, tái dùng `en_cer.en_year`): "twenty nineteen", "June ninth", "twenty twenty three", "May thirtieth, twenty twenty four". `display` giữ bản gốc để phụ đề vẫn hiện số. JA giữ chữ số Hán (đúng master YouTube: "九百十一"), VI không còn số.
2. **So số theo GIÁ TRỊ, không theo chuỗi ký tự** — xem bài học dưới.
3. **BGM fallback** — `build_master.py` chỉ dùng `BGM_FALLBACK` khi **file trong SPEC THIẾU** ⇒ Tập 15/16 giữ nguyên hình thức (hồi quy L9 an toàn). Báo cáo + `provenance.json` ghi **cả tên gốc (SPEC) lẫn file dùng thật**.

### ⚠ Bài học CER — kernel chỉ bỏ *chữ số*, không bỏ *ordinal* và *năm kiểu "twenty twenty"*

Kernel (`voxcpm_tk08_robust.py`) so CER bằng cách bỏ `NUMW` (chữ số + chữ đọc số cơ bản **tới "tenth"**) ở **cả hai vế** ⇒:

| Kịch bản (chữ) | Whisper viết | Hệ quả |
|---|---|---|
| "January **fourteenth**" | "January **14**" | "fourteenth" **không** bị bỏ ⇒ lệch |
| "May **twelfth**" | "May **12th**" | "twelfth" lưu lại, "th" lọt vào ⇒ lệch 2 edit |
| "twenty twenty three" | "2023" | OK (cả vế đều bị bỏ) |

⇒ 4 câu EN (TK17 `fourteenth` ×2, TK18 `twelfth`, `thirtieth`) **có nguy cơ FLAG oan** và tốn vòng 2 vô ích.

**Cách sửa (đã áp dụng):** thêm nhánh EN vào `cer_norm.py` — so theo **giá trị số**:
* hai vế ghi **cùng giá trị** (chữ ↔ chữ số: "June ninth" ↔ "June 9th", "twenty twenty" ↔ "2020", "nine-one-one" ↔ "911", "two hundred thousand" ↔ "$200,000") ⇒ **bỏ phần số** khi tính CER ⇒ coi là artifact ASR;
* hai vế **khác giá trị** ("eighteen" ↔ "17", "twelfth" ↔ "thirteenth") ⇒ **giữ số** ở cả hai vế ⇒ lỗi đọc sai số vẫn bị phát hiện.

**Hồi quy L9:** 14 ca đơn vị đạt · TK13–TK16 (**102 câu VI/JA + 204 câu EN**) ⇒ **0 câu đổi phân loại** artifact/lỗi thật; VI/JA khớp 100 % bản cũ (không đổi nhánh), EN chỉ hạ giá trị `cer_norm`.

**Hiệu quả thật:** TK17 EN `TK1.01#2` ("At dawn on January fourteenth, two thousand eighteen" ↔ "At dawn on January 14, 2018") **12,5 % → 5,9 %** ⇒ artifact, **khỏi tốn vòng 2**; TK17 VI `TK6.01#2` ("Năm hai nghìn không trăm mười chín" ↔ "Năm 2019") → artifact.

### ⚠ Bài học — biến thể katakana của "Amber Eyes" **tăng theo từng tập**

| Tập | Biến thể Whisper dùng | Đã bổ sung `KANA_VARIANTS` |
|---|---|---|
| TK15 | アンベレアイズ · アンバラアイズ | có |
| TK16 | アンベライズ · アンベアイズ | có |
| TK17 | **アンベラーイズ** · **アンブレアライズ** | bổ sung 19/12/2026 |
| TK18 | **ヤンバライズ** (3 câu CTA) · アンバライズ · アンバラアイズ | bổ sung 19/12/2026 |

⇒ **Mỗi tập phải quét `report.json` của kernel** (`.work/_kana_variants_scan2.py`) và bổ sung danh sách, nếu không các câu CTA bị báo lỗi đọc giả. Lưu ý: regex khi quét phải **có kana nhỏ** (`ャュョヵヶ`) — "ヤンバライズ" mất kana nhỏ ⇒ quét không thấy.

### Kết quả đo vòng 1 (19/12/2026)

| Tập | Câu/ngôn ngữ | Master đạt | LUFS | TP | Thời lượng | G14 vòng 1 |
|---|---|---|---|---|---|---|
| TK17 | 51 × 3 | **18/18** | −15,9…−16,1 | ≤ −1,5 dBFS | 46,4–72,4 s | **TRƯỢT (EN)**: TK4 C→N2 = 3,32 · TK4 N2→C = 3,32 · TK6 N2→C = 3,32 |
| TK18 | 51 × 3 | **18/18** | −15,9…−16,1 | ≤ −1,5 dBFS | 46,7–68,1 s | không trượt (C–N không đứng liền nhau) |

- **Dự báo G14 trước khi tốn GPU** (`.work/_g14_forecast.py`, dựa trên F0 Tập 16) đã **đúng**: TK17 EN trượt ở cặp C–N2, TK18 xanh.
- **Lỗi đọc thật vòng 1:** TK17 = VI 2 · EN 1 · JA 6 · artifact ASR = VI 1 + EN 1 + JA 6 (CTA); TK18 = VI 1 · EN 1 · JA 4 · artifact = JA 6 (CTA).
- **Vòng 2:** TK18 = 19 câu (6 lỗi thật + 10 lệch F0 + vai N + …) × 8 take; TK17 = 27 câu (9 lỗi thật + 12 vai phụ N1/N2 cho G14 + 6 lệch F0) × 8 take.

### Kết quả CUỐI (sau vòng 2 — 19/12/2026)

| Tập | Ngôn ngữ | Câu | PASS | FLAG | lỗi thật | artifact ASR | FAIL |
|---|---|---:|---:|---:|---:|---:|---:|
| TK17 | VI | 51 | 49 | 2 | **1** | 1 | 0 |
| TK17 | EN | 51 | 49 | 2 | **1** | 1 | 0 |
| TK17 | JA | 51 | 39 | 12 | **6** | 6 | 0 |
| TK18 | VI | 51 | 51 | 0 | **0** | 0 | 0 |
| TK18 | EN | 51 | 50 | 1 | **1** | 0 | 0 |
| TK18 | JA | 51 | 41 | 10 | **4** | 6 | 0 |

| Tập | Master đạt | LUFS | TP | Thời lượng | Câm > 0,3 s | G14 cuối | Take đã vá | Duck BGM |
|---|---|---|---|---|---|---|---|---|
| TK17 | **18/18** | −15,9…−16,1 | ≤ −1,5 dBFS | 46,4–72,0 s | 0 | **không trượt** (EN `N2` 3,32 → **4,42 nc**) | **14** (VI 7 · EN 4 · JA 3) | −37,2…−42,7 dBFS |
| TK18 | **18/18** | −15,9…−16,1 | ≤ −1,5 dBFS | 46,7–68,0 s | 0 | **không trượt** | **4** (VI 3 · EN 1) | −36,9…−43,1 dBFS |

- **Take đã vá (vòng 2):** chỉ vá khi take mới **CER thấp hơn bản gốc** (câu lỗi đọc thật) hoặc khi vai phụ cần **G14 ≥ 4 nc**; bản gốc giữ ở `.work/_cu/tk{ep}_g14_ban_goc/`.
  * TK17: `vi TK6.01#1` (5,0 %→0 %) · `vi TK1.01#1` (8,7 %→4,35 %) · `vi TK2.01#4` (13,0 %→8,7 %) + 11 take vai phụ N1/N2 (EN `N2` 3,32→4,42 nc, EN `N1` 6,70→8,77 nc).
  * TK18: `vi TK5.01#5` (15,8 %→10,5 %, lỗi đọc thật) + 3 take khác ⇒ **VI 0 FLAG**.
- **Còn lại cần nghe thật:** TK17 = VI 1 · EN 1 · JA 6; TK18 = VI 0 · EN 1 · JA 4 (chi tiết trong `CanNghe_TK17_*` / `CanNghe_TK18_*`).
- **G9 dưới 4 nc chỉ là cảnh báo** (C–N1 ở TK17; C–N ở TK18) — cặp này **không đứng liền nhau** trong clip nào ⇒ cổng quyết định G14 vẫn đạt, **không tự sửa** (L4).

### ⚠ Bài học — YIN thuần numpy quá chậm, phải vector hoá (đo F0)

- **Bản gốc** `.work/voxcpm_yin_f0.py` (vòng lặp tính `d[t]` bằng 800 phép trừ trên **mỗi khung**) chạy **10–30 s/file**, chỉ dùng ~10 % CPU ⇒ 243 file take vòng 2 của TK17 mất **~60 phút**, dễ bị gián đoạn khi runtime khởi động lại.
- **Bản vector hoá** (correlation bằng **FFT** + `cumsum` cho tổng bình phương trượt) chạy **0,3–0,6 s/file** ⇒ **nhanh 19–27×**, 243 file xong trong **85 s**.
- **Kiểm chứng (bắt buộc trước khi dùng):** đối chiếu **từng phần tử** với bản gốc trên 7 file (2 master + 5 take) ⇒ **cùng số phần tử**, sai số lớn nhất **0,0006 Hz**, trung vị lệch **≤ 0,00003 Hz**.
- **Hồi quy L9:** chạy lại `qc.py --ep 15/16` ⇒ **mọi giá trị F0 / G9 / G14 / cổng master giống hệt bản đã công bố**, `CanNghe_*` **IDENTICAL** (khác biệt duy nhất là `cer_norm` EN — nhánh số đã kiểm ở trên, không phải do YIN).
- Bản gốc giữ ở `.work/voxcpm_yin_f0_ref.py` + `.work/_cu/voxcpm_yin_f0_goc.py`; hàm `yin_ref()` còn nằm trong `voxcpm_yin_f0.py` để đối chiếu bất cứ lúc nào.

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
