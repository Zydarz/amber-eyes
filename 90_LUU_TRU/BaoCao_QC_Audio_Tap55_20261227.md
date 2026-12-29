# Báo cáo tạo và QC audio — Tập 55 (Peter Kürten), 27/12/2026

Trạng thái: **đã có đủ 3 master, CHƯA nghe duyệt, CHƯA commit.** Số liệu lấy từ log `.work/logs/*t55*`.

## 1. Kết quả

| | Việt | Anh | Nhật |
|---|---:|---:|---:|
| Số câu | 242 | 242 | 242 |
| Thời lượng master (s) | 2193,25 | 1911,22 | 2365,35 |
| LUFS / đỉnh (dBFS) | −16,2 / −1,8 | −16,2 / −1,7 | −16,2 / −1,8 |
| 4 cổng master | ĐẠT | ĐẠT | ĐẠT |
| Lỗi cứng còn lại | 11 | 4 | 0 |
| CER cao, cần nghe | 15 (>15%) | 21 (>2%) | 10 (>15%) |
| Đầu câu chưa đo được | 1 (`5.05#7`) | 0 | 1 (`5.03#9`) |
| UTMOS trung bình (chỉ ghi nhận) | **2,61** (cảnh báo <3,0) | 3,40 | 3,12 |
| Thời gian chạy (phút) | 183 | 139 | 152 + 4 chạy lại |

Cả lượt: 08:27 → 16:28.

## 2. Luồng tạo

1. Kéo code mới; khai Tập 55 trong `.work/edition.py`.
2. Tách kịch bản: `script_tap55{,_EN,_JA}.json`. Giữ nguyên lời, chỉ khớp số câu (người dùng chọn).
3. Diễn xuất `acting_tap55*.json` (242/242 câu có nhịp nghỉ), tiếng động `sfx_tap55.json`, bảng giọng `g9_role_map*_t55.json`.
4. Chạy `.work/run_audio_all.py --ep 55`: lần lượt VI → EN → JA bằng Higgs trên Mac.
5. Mỗi ngôn ngữ: sinh giọng → QC từng câu → sinh lại → trộn master → 4 cổng.

## 3. Luồng QC

```mermaid
flowchart TD
    A[Đo khoảng cách giọng G9] --> B[Sinh 242 câu]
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
| Việt | 91,7 | 76 / 38 | 46 / 20 | 35 / 15 |
| Anh | 82,1 | 42 / 15 | 31 / 8 | 26 / 2 |
| Nhật | 105,8 | 26 / 16 | 16 / 6 | 12 / 4 |

**G9 (ngưỡng 4 nửa cung):** đạt cả 3 bản. Riêng bản Nhật, Host – Điều tra viên chỉ 1,9 nửa cung, qua nhờ cặp đã được người dùng duyệt bằng tai.

## 4. Vấn đề phát sinh

| # | Vấn đề | Đã xử lý | Còn lại |
|---|---|---|---|
| 1 | Pull xung đột ở `provenance.json` và tiêu chuẩn dựng video | Gộp cả hai bên; bản lưu `.work/_cu/pre_pull_20261227/` | Stash vẫn còn, chưa commit |
| 2 | `edition.py` chưa có Tập 55 | Đã thêm | Ảnh `thumb_bg` chưa kiểm có file |
| 3 | AI báo nhầm bản Nhật lệch số câu (242 so với 239) | Đo lại: cả 3 đều 242, không sửa kịch bản | Không |
| 4 | **Ổ đầy** khi trộn bản Nhật lúc 16:22 (`No space left on device`; trống đo được 3,1 GB) | Chạy lại phần trộn lúc 16:24, ĐẠT | Nguyên nhân chưa chứng minh (nghi swap). Đã thêm log `.work/giam_sat_o_cung.py`, mới thử 3 mẫu |
| 5 | **Lỗi công cụ:** khi bản Nhật crash vì ổ đầy, `run_audio_all.py` hiểu mã thoát 1 là "cần người quyết", vẫn chạy 4 cổng và ghi "master ĐẠT 4 cổng" cho một lượt chưa trộn xong | Lượt chạy lại đã đo trên master mới | **Chưa sửa.** Lỗi ghi file phải trả mã thoát 2 |
| 6 | Lỗi cứng VI/EN đều là "đầu câu bị cắt" (riêng `4.08#8` thêm lỗi đuôi/khe) | Đã sinh lại 3 vòng | Cổng đầu câu tiếng Việt hay báo nhầm ⇒ nghe trước khi sinh lại |
| 7 | UTMOS tiếng Việt 2,61, dưới mức cảnh báo 3,0 | Chỉ ghi nhận | Nghe kỹ độ tự nhiên bản Việt |
| 8 | Hai nhân chứng (N1, N2) dùng chung một giọng; Hồi 4 dùng lại nhạc cello | Chủ ý khi cấu hình | Người dùng duyệt |

## 5. Lỗi cứng cần nghe

- **Việt (11):** 1.06#1, 1.07#3, 2.02#11, 2.04#1, 2.05#5, 2.05#12, 2.08#8, 3.07#7, 4.04#10, 4.08#8, 5.05#9
- **Anh (4):** 1.07#3, 1.07#6, 2.05#5, 2.08#8

Danh sách nghe đầy đủ: `CanNghe_Tap55{,_EN,_JA}_higgs.md` trong thư mục `xuat_ban` của từng bản.

## 6. Việc tiếp theo

1. Nghe các câu ở mục 5 và 2 câu chưa đo được; quyết định sinh lại câu nào.
2. Nghe duyệt 3 master. Chưa dựng hình trước khi chốt audio (H14).
3. Commit khi đã duyệt.
