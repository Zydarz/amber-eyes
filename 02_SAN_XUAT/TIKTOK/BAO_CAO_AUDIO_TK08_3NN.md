# BÁO CÁO ÂM THANH — TikTok Tập 08 (VI · EN · JA)

*Ngày: 14/12/2026 · Engine: **VoxCPM2 trên Kaggle GPU** (kernel `amber-eyes-voxcpm-tk08-full`, dataset `amber-eyes-voxcpm-tk08`; 2 × Tesla T4, 25 phút)*
*Kịch bản: `KE_HOACH_CLIP_TAP08*.md` **bản 2 (01/12/2026)** → `SPEC_AUDIO_CLIP_TAP08.json` (đã dựng lại 14/12/2026: **50 câu/clip × 5 clip**, nền dọc `tk08_*`)*

## 1. Tóm tắt số đo

| Ngôn ngữ | Câu | PASS | FLAG | FAIL | CER > 12 % | Master đạt |
|---|---:|---:|---:|---:|---:|---:|
| VI | 50 | 48 | 2 | 0 | 2 | **5/5** |
| EN | 50 | 49 | 1 | 0 | 1 | **5/5** |
| JA | 50 | 44 | 6 | 0 | 6 | **5/5** |

Ngưỡng QC trong kernel: CER ≤ 12 % (Whisper large-v3), câm giữa câu ≤ 1,3 s, không clip mẫu. Tối đa 3 take/câu, chọn take theo CER.

## 2. Cổng QC master (LUFS −17…−15 · TP ≤ −1,5 dBFS · 45–95 s · câm > 0,3 s = 0)

| Ngôn ngữ | Clip | Thời lượng | LUFS | True peak | LRA | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---:|---:|---|
| VI | TK1 | 60.08 s | -16.1 | -1.7 dBFS | 3.6 | 0 | ✅ ĐẠT |
| VI | TK2 | 65.23 s | -16.0 | -1.8 dBFS | 5.4 | 0 | ✅ ĐẠT |
| VI | TK3 | 56.64 s | -16.0 | -1.8 dBFS | 2.8 | 0 | ✅ ĐẠT |
| VI | TK4 | 62.71 s | -16.0 | -2.8 dBFS | 3.1 | 0 | ✅ ĐẠT |
| VI | TK5 | 61.3 s | -16.1 | -2.3 dBFS | 5.1 | 0 | ✅ ĐẠT |
| EN | TK1 | 52.69 s | -16.0 | -1.5 dBFS | 2.7 | 0 | ✅ ĐẠT |
| EN | TK2 | 52.5 s | -15.9 | -1.7 dBFS | 2.9 | 0 | ✅ ĐẠT |
| EN | TK3 | 48.66 s | -16.0 | -1.5 dBFS | 2.7 | 0 | ✅ ĐẠT |
| EN | TK4 | 52.25 s | -16.0 | -1.5 dBFS | 2.6 | 0 | ✅ ĐẠT |
| EN | TK5 | 50.07 s | -16.0 | -1.5 dBFS | 3.1 | 0 | ✅ ĐẠT |
| JA | TK1 | 63.79 s | -16.0 | -2.6 dBFS | 4.6 | 0 | ✅ ĐẠT |
| JA | TK2 | 64.97 s | -15.9 | -2.5 dBFS | 6.3 | 0 | ✅ ĐẠT |
| JA | TK3 | 61.84 s | -16.0 | -2.3 dBFS | 4.8 | 0 | ✅ ĐẠT |
| JA | TK4 | 57.41 s | -16.0 | -2.7 dBFS | 3.7 | 0 | ✅ ĐẠT |
| JA | TK5 | 67.83 s | -16.0 | -2.7 dBFS | 5.7 | 0 | ✅ ĐẠT |

## 3. G9 / G14 — cao độ trên bản đọc (YIN chuẩn của kênh)

### VI

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 14.94 | ✅ |
| C-H | 8.99 | ✅ |
| C-N2 | 3.98 | ⚠ dưới 4 nc (không liền nhau) |
| D-H | 5.95 | ✅ |
| D-N2 | 10.96 | ✅ |
| H-N2 | 5.01 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

### EN

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 13.28 | ✅ |
| C-H | 9.02 | ✅ |
| C-N2 | 1.0 | ⚠ dưới 4 nc (không liền nhau) |
| D-H | 4.26 | ✅ |
| D-N2 | 12.27 | ✅ |
| H-N2 | 8.02 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

### JA

| Cặp vai | Nửa cung | Kết quả |
|---|---:|---|
| C-D | 16.32 | ✅ |
| C-H | 10.77 | ✅ |
| C-N2 | 3.49 | ⚠ dưới 4 nc (không liền nhau) |
| D-H | 5.55 | ✅ |
| D-N2 | 12.83 | ✅ |
| H-N2 | 7.28 | ✅ |

**Cặp vai liền nhau trong clip:** không cặp nào dưới 4 nc ✅

## 4. Vai → giọng mẫu (F0 YIN: mẫu → bản đọc)

| Ngôn ngữ | Vai | Giọng mẫu | F0 mẫu | F0 đọc | Lệch |
|---|---|---|---:|---:|---:|
| VI | H (Host) | `109.4` | 109.4 Hz | 125.5 Hz | 2.4 nc |
| VI | D (Điều tra viên) | `89.1` | 89.1 Hz | 89.0 Hz | 0.0 nc |
| VI | C (Chuyên gia) | `209.6` | 209.6 Hz | 210.9 Hz | 0.1 nc |
| VI | N2 (Bác sĩ Hayashi) | `151.2` | 151.2 Hz | 167.6 Hz | 1.8 nc |
| EN | H (Host) | `119.1` | 119.1 Hz | 116.1 Hz | 0.4 nc |
| EN | D (Điều tra viên) | `85.0` | 85.0 Hz | 90.8 Hz | 1.1 nc |
| EN | C (Chuyên gia) | `200.5` | 200.5 Hz | 195.5 Hz | 0.4 nc |
| EN | N2 (Bác sĩ Hayashi) | `184.7` | 184.7 Hz | 184.5 Hz | 0.0 nc |
| JA | H (Host) | `125.6` | 125.6 Hz | 127.7 Hz | 0.3 nc |
| JA | D (Điều tra viên) | `88.9` | 88.9 Hz | 92.7 Hz | 0.7 nc |
| JA | C (Chuyên gia) | `234.6` | 234.6 Hz | 237.9 Hz | 0.2 nc |
| JA | N2 (Bác sĩ Hayashi) | `187.3` | 187.3 Hz | 194.5 Hz | 0.7 nc |

Lệch ≤ 2 nửa cung = giọng đọc giữ được danh tính (G8).

## 5. Câu cần nghe

- **VI**: 7/50 câu → `CanNghe_TK08_VI.md`
- **EN**: 10/50 câu → `CanNghe_TK08_EN.md`
- **JA**: 12/50 câu → `CanNghe_TK08_JA.md`

Nguyên nhân gồm: trạng thái FLAG/FAIL · CER > 12 % · câm giữa câu > 1,3 s · F0 lệch > 2 nc so với trung vị của vai.
Phần lớn lỗi CER là **lỗi ASR** (ví dụ `Aum` → `AWEM`, `Amber Eyes` → `AmberEye's`), các câu JA `TK4.01#2` (CER 34,6 %), `TK4.01#8`, `TK3.01#2` là lỗi đọc thật → đã đẩy kernel sinh lại `amber-eyes-voxcpm-tk08-regen1` (5 take/câu) để vá.

## 6. File bàn giao

| Ngôn ngữ | Thư mục | File |
|---|---|---|
| VI | `02_SAN_XUAT/TIKTOK/Tap08/` | `master_audio_TK1…TK5.wav` (48 kHz stereo) + `.mp3` (256 kbps) |
| EN | `02_SAN_XUAT/TIKTOK/Tap08_EN/` | `master_audio_TK1…TK5.wav` (48 kHz stereo) + `.mp3` (256 kbps) |
| JA | `02_SAN_XUAT/TIKTOK/Tap08_JA/` | `master_audio_TK1…TK5.wav` (48 kHz stereo) + `.mp3` (256 kbps) |

Mỗi master = giọng (rộp theo `pause_after` của MD bản 2) + BGM (`assets/bgm`) + nền môi trường tổng hợp → loudnorm 2 lượt I=−16 LUFS, TP ≤ −1,5 dBFS (A7).

## 7. Việc người dùng cần làm

- [ ] Nghe `CanNghe_TK08_VI.md` / `_EN.md` / `_JA.md` — đặc biệt 3 câu JA lỗi đọc thật và câu EN `TK2.01#8` (F0 bất ổn).
- [ ] Nghe vai **N2 (bác sĩ Hayashi)** ở cả 3 ngôn ngữ: đây là giọng nam đầu tiên dùng cho vai này trong series TikTok (bản master EN/JA trước đó gán giọng nữ `N2_EN`/`N2_JA`).
- [ ] Nghe phân vai H ↔ D ↔ C ở EN TK1/TK5 (D → C liền nhau): hai giọng cách nhau 13,3 nc, không lẫn được.
- [ ] Nếu ổn → bước dựng hình (`build_video3.py` với nền dọc `tk08_*`) rồi đóng gói.

---

*Giọng AI = VoxCPM2 clone (Apache-2.0) từ giọng mẫu VoxCPM2 Voice Design (Apache-2.0); không clone giọng người thật. QC: CER bằng Whisper large-v3 trong kernel (ngưỡng 12 %), F0 bằng YIN chuẩn của kênh trên bản đọc, master chuẩn hoá loudnorm 2 lượt I=−16 LUFS, TP ≤ −1,5 dBFS. Đã ghi `provenance.json`.*