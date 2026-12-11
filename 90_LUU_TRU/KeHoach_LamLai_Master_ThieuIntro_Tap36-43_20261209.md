# KẾ HOẠCH LÀM LẠI MASTER THIẾU NHẠC INTRO KÊNH (Tập 36 · 41 · 42 · 43)

**Ngày lập:** 2026-12-09 · **Căn cứ:** `90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md` (lỗi `build_audio3.py:253-258` xoá sạch `bgm_music_box.mp3`) · **Trạng thái:** kế hoạch — **chưa thực thi, chờ người dùng duyệt**

---

## 1. Phạm vi và thứ tự ưu tiên

| Nhóm | Tập | Số master | Tình trạng hiện tại | Ưu tiên |
|---|---|---:|---|---|
| **A — có master, đủ đầu vào** | T43 (VI/EN/JA) | 3 | Giọng đủ 240/240/240 · sfx sheet có · master cũ 08/12 | **1 — làm trước (mẫu tham chiếu)** |
| **B — có master, thiếu sfx sheet** | T41 (VI/EN/JA) | 3 | Giọng đủ 227/225/242 · **`sfx_tap41.json` KHÔNG tồn tại** (không có trong git, không có backup) · master cũ 06–07/12 | 2 — **cần A/B đặc biệt** |
| **C — có master, đủ** | T42 (VI/EN/JA) | 3 | Giọng đủ 211/211/221 · sfx sheet có (07/12 13:27, **trước** khi dựng master 07/12 18:37) | 3 |
| **D — có master, đủ** | T36 (VI/EN/JA) | 3 | Giọng đủ 237/237/237 · sfx sheet có (08/12 14:27, **trước** master 08/12 19:18) | 4 |
| **E — chưa có master** | T31 · T32 · T35 · T39 · T40 · T70 · JH | 0 | Có manifest + timeline nhưng **không có giọng đọc** (đã dọn) | **Không làm lại** — sẽ đúng khi sản xuất mới với bản vá |

**Tổng: 12 master cần trộn lại. Ước tính ~2 giờ tổng (kể cả cập nhật hồ sơ).**

---

## 2. Nguyên tắc bắt buộc

1. **KHÔNG ghi đè thẳng.** Mỗi master được **dựng thử vào thư mục sandbox**, kiểm tra A/B với master cũ, rồi mới chép vào `xuat_ban/`.
2. **Tiêu chí A/B:** ngoài đoạn 0–22,41 s, master mới phải **khớp master cũ** (sai số cho phép do loudnorm ≤ 0,05 dB). Chênh lệch ở đâu là lớp âm thanh bị mất ⇒ **DỪNG**, không ghi đè.
3. **Mỗi lượt dựng phải qua đủ cổng:** A13 (nhịp nghỉ) · A14 (không mất giọng) · H24 (sóng badge) · **A4.4 (nhạc intro)** · EBUR R128 (−16 ± 1 LUFS · TP ≤ −1,5 dBFS) + thời lượng không đổi.
4. **Lưu trữ (L5):** sao lưu master cũ (bản mp3, ~600 MB cho 12 file) vào `.work/_cu/intro_fix_20261209/`.
5. **CẤM** sửa script cho riêng một tập (L8) ⇒ bước 0 tạo bộ dựng **dùng chung**.

---

## 3. Bước 0 — Chuẩn bị dùng chung (làm 1 lần, ~40 phút)

| # | Việc | File | Ghi chú |
|---|---|---|---|
| 0.1 | `build_audio3.py` hỗ trợ `AE_BUILD_OUT_DIR` để xuất sang thư mục thử | `.work/build_audio3.py` | 1 dòng: `OUT_DIR = Path(os.environ.get("AE_BUILD_OUT_DIR") or ED.OUT_DIR)` — mặc định không đổi hành vi |
| 0.2 | Bộ dựng master **dùng chung** cho mọi tập | `.work/build_master_ep.py` | Tách từ `build_master_t30.py` (logic vốn đã theo `AE_EP`/`AE_LANG`); giữ `build_master_t30.py` làm wrapper 1 dòng để không phá phiên khác (L8) |
| 0.3 | Nối cổng **A4.4** vào chuỗi `finalize` của bộ điều phối dùng chung | `.work/run_audio_qc.py` | Sau bước `finalize` ⇒ **mọi tập sản xuất sau này tự động có cổng** |
| 0.4 | Script A/B so sánh 2 master | `.work/qc_ab_diff_master.py` | Đo RMS + phổ từng cửa sổ, bỏ qua 0–22,41 s, báo đoạn lệch |
| 0.5 | Sao lưu 12 master cũ | `.work/_cu/intro_fix_20261209/` | 12 file mp3 (~600 MB) |

---

## 4. Bước 1 — Dựng thử + A/B (mỗi tập ~18 phút cho 3 ngôn ngữ)

Với mỗi tập A→D, lặp cho VI → EN → JA:

```bash
cd /Users/duonganhhai/CodeGit/amber-eyes
L=vi; EP=43
# 1) dựng thử ra sandbox
AE_EP=$EP AE_LANG=$L AE_BUILD_OUT_DIR=.work/_sandbox_t${EP}_$L \
  /Users/duonganhhai/ai/.venv/bin/python .work/build_audio3.py
# 2) đo A/B với master cũ (bỏ qua 0–22,41 s)
AE_EP=$EP AE_LANG=$L /Users/duonganhhai/ai/.venv/bin/python .work/qc_ab_diff_master.py \
  --old  02_SAN_XUAT/Ho_So_Toi_Pham/Tap${EP}/xuat_ban/Tap${EP}_master.mp3 \
  --new  .work/_sandbox_t${EP}_$L/Tap${EP}_master.mp3
```

**Tiêu chí đi tiếp / dừng:**

| Kết quả A/B | Hành động |
|---|---|
| Khớp ngoài 0–22,41 s (≤ 0,05 dB) | ✅ Chép sandbox → `xuat_ban/`, chạy cổng, tiếp tục |
| Lệch ở một đoạn cụ thể | ⛔ **DỪNG** — dò đoạn đó xem mất lớp gì (xem mục 6) |
| Thời lượng lệch | ⛔ DỪNG (timeline/SRT cũ sẽ hỏng) |

> **Riêng T41:** vì `sfx_tap41.json` không tồn tại, phải so kỹ từng đoạn. Nếu master cũ có lớp nền/SFX mà bản mới mất ⇒ **dừng T41**, khôi phục sheet trước (xem mục 6).

---

## 5. Bước 2 — Ghi thành phẩm + chạy đủ cổng (mỗi tập ~10 phút)

```bash
# chép master đã kiểm vào thư mục bàn giao (mp3 + wav)
cp .work/_sandbox_t43_vi/Tap43_master.mp3   02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/
cp .work/audio_master_t43.wav               02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.wav
# chạy cổng
AE_EP=43 AE_LANG=vi /Users/duonganhhai/ai/.venv/bin/python .work/qc_intro_gate.py
AE_EP=43 AE_LANG=vi /Users/duonganhhai/ai/.venv/bin/python .work/qc_pause_gate.py
AE_EP=43 AE_LANG=vi /Users/duonganhhai/ai/.venv/bin/python .work/qc_voice_gap.py
AE_EP=43 AE_LANG=vi /Users/duonganhhai/ai/.venv/bin/python .work/qc_wave_gate.py
```

Bộ dựng dùng chung (`build_master_ep.py`) làm hết chuỗi này trong 1 lệnh + tự sinh lại SRT + bảng `CanNghe_*_higgs.md` có thêm dòng cổng A4.4.

---

## 6. Bước 3 — Cập nhật hồ sơ (mỗi tập ~15 phút)

| Tài liệu | Việc |
|---|---|
| `90_LUU_TRU/BaoCao_Audio_Tap36_20261208.md` | Sửa mục "nền đầu file" (đang khẳng định sai) · thêm dòng cổng A4.4 · thêm số đo intro mới |
| `90_LUU_TRU/BaoCao_Audio_Tap42_20261207.md` | Như trên |
| `90_LUU_TRU/BaoCao_Audio_Tap43_20261208.md` | Như trên |
| **T41** | **Chưa có báo cáo QC** ⇒ tạo mới `BaoCao_Audio_Tap41_20261209.md` (theo mẫu T43) |
| `provenance.json` | Cập nhật 12 dòng mp3 + 12 dòng wav (`kiem_tra_thuong_mai` có A4.4) |
| `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` | Không cần sửa thêm (luật A17 đã có) |

---

## 7. Bước 4 — Bàn giao

- ZIP mỗi tập theo quy ước sẵn có: `TapXX_VI_EN_JA.zip` (hiện có `Tap42_VI_EN_JA.zip`, `Tap36_Higgs_VI_EN_JA.zip`).
- Kiểm `unzip -t` + md5 master trong ZIP khớp thành phẩm.
- Báo cáo tổng kết cho người dùng (bảng cổng + số đo A/B).

---

## 8. Kinh phí và rủi ro

| Hạng mục | Ước tính |
|---|---|
| Thời gian dựng thử + A/B | 12 × ~6 phút = **~75 phút** |
| Thời gian ghi thành phẩm + cổng | 12 × ~2 phút = **~25 phút** |
| Cập nhật hồ sơ | **~40 phút** |
| **Tổng** | **~2 giờ** (chạy nền, không cần bạn canh) |
| Dung lượng | sandbox tối đa ~1,2 GB/lượt (dọn sau mỗi lượt) · sao lưu 600 MB · **hiện còn 49 GB** — không lo |

**Rủi ro:**

| Rủi ro | Mức | Xử lý |
|---|---|---|
| T41 mất lớp SFX/nền vì thiếu `sfx_tap41.json` | **Cao** | A/B bắt buộc; nếu lệch ⇒ khôi phục sheet từ kịch bản T41 (`.work/script_tap41.json` + `assets/sfx/`) hoặc dựng lại sheet như T42/T43; **không ghi đè khi chưa khớp** |
| Tập dựng lại lệch về âm lượng | Thấp | Tiến trình tất định (T30 dựng 2 lần cho md5 giống hệt) |
| Timeline/SRT cũ không khớp master mới | Thấp | Thời lượng không đổi ⇒ timeline/SRT giữ nguyên; bộ dựng tự sinh lại SRT từ timeline mới |
| Phiên khác đang chạy T36 (có file `.work/*_t36*` mới) | Trung bình | **Kiểm tra không có tiến trình nào đang dựng T36 trước khi bắt đầu**; nếu có ⇒ dời sang sau |
| RAM 16 GB bị tranh chấp khi chạy song song | Thấp | Chỉ chạy **1 lượt/lần** (đừng chạy song song — lần trước 3 build chết vì hết RAM) |

---

## 9. Việc KHÔNG cần làm

- **T31 · T32 · T35 · T39 · T40 · T70 · JH:** chưa có master ⇒ không có gì để làm lại. Khi sản xuất mới sẽ tự có intro (bản vá trong `build_audio3.py`) + tự qua cổng A4.4 (bước 0.3). *Lưu ý: nếu các tập này còn được phát lại trên kênh thì cần sản xuất lại từ đầu (~8–10 giờ/tập) — việc này nằm ngoài phạm vi kế hoạch này.*
- **35 tập có `silence_cue`** (T01–T29, T33, T34, T37, T38, T44): không bị lỗi ⇒ **không cần làm lại gì**.

---

## 10. Tóm tắt để người dùng duyệt

1. **Làm lại 12 master**: T43 → T41 → T42 → T36 (mỗi tập 3 ngôn ngữ).
2. **Quy trình mỗi lượt:** dựng thử sandbox → A/B so với master cũ (bỏ 0–22,41 s) → chỉ ghi đè khi khớp → chạy 4 cổng + EBUR → cập nhật hồ sơ.
3. **Thời gian ~2 giờ, chạy nền**; **cần bạn duyệt** vì có ghi đè thành phẩm (L4).
4. **Rủi ro lớn nhất: T41** (thiếu `sfx_tap41.json`) — sẽ dừng nếu A/B phát hiện mất lớp âm thanh.
5. **Nhóm 7 tập chưa có master**: không làm lại; cần sản xuất mới nếu vẫn phát lại.
