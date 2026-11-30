# BÁO CÁO — BỘ GIỌNG PHỤ ĐỒNG NHẤT VI / EN / JA (G14b)

**Ngày:** 26/11/2026 · **Yêu cầu:** người dùng 26/11/2026 — *"Tôi muốn đồng nhất 1 chất giọng cho cả 3 ngôn ngữ"*
**Phạm vi đã chốt:** 2 vai phụ (N1 nữ + N2 nam) · **không** dựng lại audio Tập 28 (chỉ chuẩn hoá kho giọng, áp dụng từ tập sau).

---

## 1. Câu hỏi: "cùng seed + cùng prompt" có đủ để là cùng một người không?

**Không — và đây là phát hiện quan trọng nhất của lượt này.**

Thử nghiệm đầu tiên: sinh EN và JA với **đúng prompt + đúng seed** của clip VI (`N1` seed 999, `N2` seed 456), chỉ đổi mã ngôn ngữ trong prompt và đọc bằng văn bản của ngôn ngữ đó:

| Vai | VI (gốc) | EN (cùng seed) | JA (cùng seed) |
|---|---|---|---|
| N1 (nữ) | 179,1 Hz | 198,3 Hz → **+1,8 nc** | 201,7 Hz → **+2,1 nc** |
| N2 (nam) | 177,3 Hz | 129,7 Hz → **−5,4 nc** | 131,9 Hz → **−5,1 nc** |

**Quan sát then chốt:** EN và JA **khớp nhau rất chặt** khi dùng cùng seed (0,29 nc) — tức cùng prompt + cùng seed **giữ được danh tính** giữa hai ngôn ngữ cùng hệ. Nhưng **chính cái seed đó** lại không cho ra giọng giống bản VI. Nói cách khác: giọng "bám" vào *ngôn ngữ của văn bản đọc*, không bám vào seed.

⇒ Bộ `W3` có sẵn cho EN/JA/KO **không dùng được** cho mục tiêu này: `voxcpm_generate_multilang.py` chọn take gần dải F0 nhất *riêng từng ngôn ngữ*, nên EN = seed 101, JA = seed 42, KO = seed 2024 ⇒ **3 người khác nhau**, dù prompt giống hệt.

## 2. Cách làm đã chốt

1. **Giữ nguyên prompt** (mô tả chất giọng) của bản VI cho mọi ngôn ngữ — chỉ đổi `Vietnamese Standard` → `English Standard` / `Japanese Standard`.
2. **Quét nhiều seed** cho mỗi (vai, ngôn ngữ), đo F0 từng take.
3. **Chọn take có F0 gần bản VI nhất** — F0 là đại lượng người nghe dùng để đoán "cùng một người" khi ngôn ngữ khác nhau.
4. Chuẩn hoá −18 LUFS / 24 kHz mono PCM16, đo **CER** bằng Whisper base cục bộ (`en_cer` / `ja_cer`).

**Đối chứng tất định (quan trọng):** sinh lại bằng **đúng prompt + seed + văn bản VI** ⇒ F0 lệch **0,0 Hz** (N1 seed 999) và **+0,5 Hz** (N2 seed 456) so với clip đang dùng ⇒ script sinh là tất định và tái lập được, đáng tin để dùng làm chuẩn.

## 3. Kết quả cuối (F0 mẫu đo bằng `.work/voxcpm_yin_f0.py` — YIN)

| Vai | Ngôn ngữ | Clip | Seed | F0 mẫu | Lệch so VI | CER | Thời lượng |
|---|---|---|---|---:|---:|---:|---:|
| **N1** nữ trung niên | VI | `assets/voice_ref_voxcpm2_g9/W6_LOW.wav` | 999 | 179,7 Hz | — | — | 28,13 s |
| | **EN** | `assets/voice_ref_voxcpm2_en/W6_LOW_EN.wav` | 101 | 199,5 Hz | +1,8 nc | **0,00 %** | 24,09 s |
| | **JA** | `assets/voice_ref_voxcpm2_ja/W6_LOW_JA.wav` | 777 | 195,7 Hz | +1,4 nc | **0,11 %** | 24,63 s |
| **N2** nam trẻ | VI | `assets/voice_ref_voxcpm2_extra/W_MALE_YOUNG.wav` | 456 | 177,3 Hz | — | — | 19,78 s |
| | **EN** | `assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_EN.wav` | 123 | 184,7 Hz | +0,8 nc | **0,00 %** | 22,23 s |
| | **JA** | `assets/voice_ref_voxcpm2_ja/W_MALE_YOUNG_JA.wav` | 7 | 187,3 Hz | +1,1 nc | **0,01 %** | 17,43 s |

Tất cả clip: 24 kHz · mono · PCM16 · −18 ± 0,1 LUFS · true peak ≤ −1,4 dBFS · có `.txt` kèm 100 % nội dung · Apache-2.0 (`kiem_tra_thuong_mai: đạt`).

### Quét seed đầy đủ (đo AC tại lúc chọn — số trong ngoặc là F0 Hz)

| Vai · ngôn ngữ | seed → F0 | Chọn |
|---|---|---|
| N1 EN | 42→206,9 · 101→190,5 · 2024→208,7 · 777→205,1 · 999→200,0 | **101** (190,5) |
| N1 JA | 42→230,8 · 101→193,5 · 2024→275,9 · 777→180,5 · 999→203,4 | **777** (180,5) |
| N2 EN | 123→184,6 · 456→132,6 · 789→117,6 · 101112→141,2 | **123** (184,6) |
| N2 JA (vòng 1) | 123→141,6 · 456→134,1 · 789→143,7 · 101112→151,9 | 101112 (151,9) |
| **N2 JA (vòng 2, chạy bù)** | **7→179,1** · 42→122,4 · 101→131,5 · 2024→175,2 · 777→147,2 · 999→132,6 · 31337→110,6 · 8080→149,1 | **7** (179,1) |
| N1 VI (đối chứng) | 42→201,7 · 101→195,1 · 2024→244,9 · 777→193,5 · **999→179,1** | (đúng clip gốc) |
| N2 VI (đối chứng) | 123→218,2 · **456→177,8** · 789→111,1 · 101112→189,0 | (đúng clip gốc) |

> Ghi chú: vòng 1 của N2 JA cho 151,9 Hz (lệch −2,8 nc, sát biên dải G14 143–190 Hz) ⇒ đã chạy vòng 2 quét 8 seed mới, tìm được seed 7 → 179,1 Hz.

## 4. Đã cập nhật trong hệ thống

| Nơi | Việc |
|---|---|
| `assets/voice_ref_voxcpm2_en/` · `_ja/` | 4 clip mới (`W6_LOW_EN`, `W_MALE_YOUNG_EN`, `W6_LOW_JA`, `W_MALE_YOUNG_JA`) + `.txt` + `refs.json` |
| `.work/kaggle_higgs/dataset_voxcpm2_en/` · `_ja/` | bản sao clip (pipeline EN/JA đọc từ đây — `generate_higgs_prod_*.py: role_ref_map`) |
| `.work/g9_role_map_EN.json` · `_JA.json` | N1/N2 trỏ sang clip mới; có ghi chú `_unified_2026-11-26`; bản gốc lưu ở `.work/_cu/unified_20261126/` |
| `provenance.json` | +4 dòng ( công cụ · prompt · seed · ngày · điều khoản · đã kiểm thương mại) |
| `AGENTS.md` §4b | luật **G14b** + bảng bộ giọng đồng nhất + bài học "cùng seed ≠ cùng người" |
| `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` §3.3 | nguyên tắc quét seed theo F0 + lệnh chạy |
| `00_TIEU_CHUAN/QUY_TAC_AUDIO_HIGGS.md` §4.1 · §14.3 | bộ giọng đồng nhất + bỏ bộ `W3` |
| `.work/check_vai_phu_gioi.py` | thêm 4 clip vào kho + phát hiện "audio đã xuất dùng clip cũ" (cảnh báo, không chặn) |

**Kiểm sau khi đóng gói:** `check_vai_phu_gioi.py --ep 28 --lang vi|en|ja` ⇒ **exit 0** cả 3 ngôn ngữ (giới N1/N2 khớp kịch bản; EN/JA chỉ còn cảnh báo "audio T28 đã xuất từ clip cũ" — đúng như đã chốt để sau).

## 5. Việc CÒN LẠI — cần người dùng nghe (R4)

Chưa có bước nghe duyệt. **Đây là cổng bắt buộc trước khi dùng cho tập mới.** File nghe (đường dẫn tương đối từ gốc repo):

**N1 (nữ trung niên) — nghe 3 file liên tiếp, phải thấy CÙNG một người:**
1. `assets/voice_ref_voxcpm2_g9/W6_LOW.wav`
2. `assets/voice_ref_voxcpm2_en/W6_LOW_EN.wav`
3. `assets/voice_ref_voxcpm2_ja/W6_LOW_JA.wav`

**N2 (nam trẻ) — nghe 3 file liên tiếp:**
4. `assets/voice_ref_voxcpm2_extra/W_MALE_YOUNG.wav`
5. `assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_EN.wav`
6. `assets/voice_ref_voxcpm2_ja/W_MALE_YOUNG_JA.wav`

**Câu hỏi cần trả lời:** ở 3 file của mỗi vai, nghe có ra **cùng một người** không? Nếu vai nào không khớp → báo lại, mình đổi seed khác (đã có sẵn các take thay thế trong `.work/voxcpm_raw/UNIFIED/`) hoặc đổi cách tiếp cận.

## 6. Bản ghi đã giữ (L5)

| Nội dung | Đường dẫn |
|---|---|
| Bảng gán vai EN/JA trước khi đổi | `.work/_cu/unified_20261126/g9_role_map_{EN,JA}.json.bak_*` |
| Báo cáo lượt sinh 1 (cùng seed) | `.work/_cu/unified_report_run1.json` |
| Báo cáo lượt quét seed | `.work/_cu/unified_report_sweep1.json` |
| Toàn bộ take thô (mọi seed, mọi ngôn ngữ) | `.work/voxcpm_raw/UNIFIED/` |
| Log sinh | `.work/logs/unified_voice_20261126.log` · `unified_voice_sweep_20261126.log` · `unified_voice_ja_n2_20261126.log` |

## 7. Chưa làm (theo phạm vi người dùng chốt)

- **Không** dựng lại audio Tập 28 EN/JA (người dùng chốt "để sau, chỉ giữ luật"). ⇒ Tập 28 EN/JA vẫn dùng giọng nữ cho N2 trong file đã xuất; bảng gán vai đã trỏ sang giọng nam ⇒ **tập sau mới đúng**.
- **Không** tạo clip nam cho bộ **KO** (chưa có vai phụ nam trong kịch bản KO hiện tại).
- **Không** đồng nhất 3 vai chính H/D/C qua các ngôn ngữ (người dùng chọn phạm vi chỉ 2 vai phụ). Lưu ý: H/D/C hiện vẫn **khác nhau** giữa VI/EN/JA (H: 109,4 / 117,6 / 122,1 Hz; D: 89,1 / 101,3 / 123,1 Hz; C: 209,6 / 197,5 / 254,0 Hz).
