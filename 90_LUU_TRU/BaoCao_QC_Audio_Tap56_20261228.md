# Báo cáo tạo và QC audio — Tập 56 (Bộ Ba Garanhuns), 28/12/2026

Trạng thái: **đã có đủ 3 master, CHƯA nghe duyệt, CHƯA commit.** Số liệu lấy từ log `.work/logs/*t56*` và từ việc chạy lại 4 cổng master.

## 1. Kết quả

| | Việt | Anh | Nhật |
|---|---:|---:|---:|
| Số câu | 221 | 221 | 221 |
| Thời lượng master (s) | 1948,91 | 1697,64 | 2122,72 |
| LUFS / đỉnh (dBFS) | −16,2 / −1,8 | −16,2 / −1,8 | −16,2 / −1,8 |
| 4 cổng master | ĐẠT | ĐẠT | ĐẠT |
| Lỗi cứng còn lại | 6 | 0 | 10 |
| CER cao, cần nghe | 10 (>15%) | 21 (>2%) | 7 (>15%) |
| Đầu câu chưa đo được | 0 | 0 | 1 (`1.04#1`) |
| CER trung vị | 9,09% | 0,00% | 6,78% |
| MOS (UTMOS, chỉ ghi nhận) | **2,58** (dưới 3,0) | 3,37 | 3,18 |
| Thời gian chạy (phút) | 147 | 123 | 146 |

Cả lượt: 27/12 18:38 → 28/12 01:35 (6 giờ 57 phút).

## 2. Luồng tạo

1. Đọc kịch bản VI/EN/JA; tách câu: `script_tap56{,_EN,_JA}.json`, 221 câu mỗi bản. `qc_script_vs_kichban.py` ĐẠT.
2. Tạo cấu hình bằng `.work/_setup_t56.py`:
   - Nhịp nghỉ: theo quy tắc chung, VI/EN 0,4 s, JA 0,3 s, cuối lượt 0,8 s. **Không chỉnh riêng cho câu hé lộ.**
   - Tiếng động: 7 cue theo thẻ `[SFX]`, không có lớp nền môi trường riêng.
   - Nhạc nền theo thẻ `[BGM]` từng hồi, chỉ dùng bản `_sach`.
   - Giọng: giữ nguyên bộ Tập 55.
   - Khai tập trong `edition.py` (bản lưu `.work/_cu/edition_truoc_t56.py`); chép `generate_higgs_prod_t56.py` từ Tập 55.
3. Chạy thử `--dry-run`, rồi `run_audio_all.py --ep 56`: lần lượt VI → EN → JA, Higgs Audio v3 trên Mac.

## 3. Luồng QC (mỗi ngôn ngữ)

```mermaid
flowchart TD
    A[Đo khoảng cách giọng G9] --> B[Sinh 221 câu]
    B --> C[QC từng câu: khoảng lặng, CER, đầu/đuôi câu]
    C --> D{Còn câu lỗi?}
    D -- "tối đa 3 vòng" --> E[Sinh lại, chỉ nhận bản sạch hơn] --> C
    D -- hết vòng hoặc sạch --> F[Đo lại bộ cuối + G9]
    F --> G[UTMOS] --> H[Trộn master, phụ đề]
    H --> I[4 cổng: nhịp nghỉ, mất giọng, sóng giọng, nhạc intro]
    I --> J[Người dùng nghe duyệt]
```

| Ngôn ngữ | Sinh lần đầu (phút) | Vòng 1 (sinh lại/nhận) | Vòng 2 | Vòng 3 |
|---|---:|---:|---:|---:|
| Việt | 81,3 | 61 / 45 | 27 / 11 | 17 / 4 |
| Anh | 72,0 | 38 / 17 | 27 / 7 | 21 / 1 |
| Nhật | 91,9 | 38 / 21 | 20 / 2 | 18 / 2 |

Lỗi cứng ở đầu vòng 1 → 2 → 3: Việt 41 → 10 → 6 · Anh 4 → 0 → 0 · Nhật 22 → 12 → 11.

### Cổng master

| Cổng | Việt | Anh | Nhật |
|---|---|---|---|
| Nhịp nghỉ (trung vị / < 0,4 s) | 0,75 s / 0% | 0,75 s / 0% | 0,65 s / 0% |
| Mất giọng > 3,5 s · câm trong câu > 1,0 s | 0 · 0 | 0 · 0 | 0 · 0 |
| Sóng giọng (khung chạm trần, mọi vai) | 1,4–3,0% | 1,6–2,8% | 1,6–2,9% |
| Nhạc intro (hệ số music_box) | 0,85 | 0,82 | 0,81 |

**G9 (ngưỡng 4 nửa cung):** đạt cả 3 bản. Host – Điều tra viên: Việt 5,45 · Anh 4,68 · Nhật **2,07** (qua nhờ cặp đã được người dùng duyệt bằng tai).

## 4. Vấn đề phát sinh

| # | Vấn đề | Đã xử lý | Còn lại |
|---|---|---|---|
| 1 | Tập 56 chưa được khai trong pipeline | Tạo cấu hình như mục 2 | Ảnh `thumb_bg` = `t56_a1_01` chưa kiểm có file; tiêu đề, chữ thumbnail, câu tóm tắt do AI đặt, chưa duyệt |
| 2 | **Ổ trống giảm từ 47,0 GB xuống 17,4 GB** lúc 22:38 (lượt Anh, vòng 2): swap tăng 0,9 → 27,6 GB, thư mục dự án chỉ tăng 2,8 GB | Lượt chạy không bị lỗi | Đây là số đo đầu tiên ủng hộ nghi vấn swap ở Tập 55. Nên giữ trống ≥ 35 GB trước khi chạy |
| 3 | 6 lỗi cứng VI, 10 lỗi cứng JA sau 3 vòng | Đã sinh lại tối đa theo quy trình | Cần người nghe và quyết |
| 4 | JA `2.05#1`: CER 343%, câm giữa 1,1 s, đầu câu bị cắt | Chưa | Gần như chắc hỏng, phải sinh lại. Cổng mất giọng trên stems không báo câu này dù M3b đo câm 1,1 s; chưa tìm hiểu vì sao |
| 5 | MOS tiếng Việt 2,58 (Tập 55: 2,61) | Chỉ ghi nhận | Hai tập liên tiếp dưới 3,0 |
| 6 | Lỗi công cụ từ Tập 55: crash khi ghi file trả mã 1, `run_audio_all.py` vẫn ghi "master ĐẠT" | Lượt này không crash | **Chưa sửa** |
| 7 | Kịch bản 4.06: lời độc thoại gán cho Isabel Cristina, không thấy nguồn (K3) | Giữ nguyên chữ | Chờ người dùng quyết |
| 8 | Kịch bản có chi tiết thịt người làm nhân bánh và tả thi thể (V9) | Giữ nguyên chữ | Rủi ro giới hạn quảng cáo |
| 9 | Câu "tổng mức hình phạt… hơn 71 năm" dễ hiểu sai: 71 năm là án phiên 2018, chưa cộng án 2014 | Giữ nguyên chữ | Chờ người dùng quyết; các dữ kiện khác chưa đối chiếu nguồn |
| 10 | Điều khoản thương mại của audio trong `provenance.json` | Ghi "chưa kiểm" | Kiểm trước khi đăng |

## 5. Việc người dùng cần làm

1. Nghe JA `2.05#1`, rồi các câu lỗi cứng:
   - VI: `1.10#7` `2.04#6` `2.05#6` `2.07#4` `3.05#8` `3.07#2`
   - JA: `1.02#3` `1.10#2` `2.04#6` `2.05#11` `4.04#1` `4.05#2` `4.09#1` `5.02#2` `5.04#1` và `1.04#1`
2. Nghe đoạn Host – Điều tra viên đổi vai ở bản Nhật.
3. Quyết định mục 7–9.
4. Nghe duyệt 3 master trước khi dựng hình (H14).

Danh sách câu đầy đủ: `.work/logs/run_audio_qc_{t56,EN_t56,JA_t56}_ketqua.md` và `CanNghe_*` trong `xuat_ban/`.
