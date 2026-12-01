# Báo cáo sản xuất Tập 28 — VI / EN / JA (01/12/2026)

## Thành phẩm (đo trên mp4 xuất cuối)
| Bản | File | Độ dài picture / master | LUFS | True peak | LRA |
|---|---|---|---|---|---|
| VI | `Tap28/xuat_ban/Tap28_master.mp4` (809 MB) | 2042,73 / 2042,74 s | −16,0 | −1,5 dBFS | 3,4 LU |
| EN | `Tap28_EN/xuat_ban/Tap28_EN_master.mp4` (785 MB) | 1982,27 / 1982,28 s | −16,0 | −2,0 dBFS | 3,7 LU |
| JA | `Tap28_JA/xuat_ban/Tap28_JA_master.mp4` (929 MB) | 2341,03 / 2341,06 s | −16,0 | −1,6 dBFS | ~4,3 LU |

Giải mã 0 lỗi cả 3 bản. Thumbnail: `xuat_ban/thumbnail.png` mỗi ngôn ngữ (nền `t28_a1_02_ngoc_bich_jewelry_shop_facade`).

## Quyết định (người dùng, 01/12/2026)
- **Chấp nhận các ảnh lỗi, không sinh lại, kết thúc sản xuất.** Ảnh lỗi còn trong video: `a3_22b` (chữ AI trên nhãn lọ), `a4_23b` (áp phích có chữ + mặt người), `a4_25b` (số trên cửa), và ảnh thẻ kết `a5_026` (chữ AI "GILDENR EYES", không có chữ AMBER EYES thật — vi phạm H12/H26).
- Chưa soi mắt 152 ảnh cũ; chưa nghe duyệt giọng (VI CER trung vị 11,5 %, MOS 2,56).

## Bài học / thay đổi cấu hình (`edition.py`, bản cũ ở `.work/_cu/t28_edition_20261201/`)
- `EPISODES["28"]` ban đầu **chỉ có cấu hình VI**: chạy `AE_LANG=en` rơi về script/master/thư mục VI ⇒ stems EN tạo từ master VI (sai) và cổng T20 báo lệch +60 s. Đã thêm nhánh EN, `thumb_bg`, chữ thumbnail EN/JA (tự dịch, cần duyệt), `mux_af`.
- **JA: true peak sau AAC −0,2 dBFS dù sample peak master −2,5 dBFS** ⇒ hạ trần limiter xuống −4 dBFS (`0.6310`), TP −1,6 (A11 #114). EN/VI dùng 0.7943 + `latency=1`.
- Mốc chương trong `mo_ta.txt`/`description.txt` là số giữ chỗ (05:00/10:00/…): đã vá theo timeline (VI 00:23/08:05/13:39/20:48/28:07 · EN 00:23/07:35/13:05/20:43/27:51 · JA 00:23/08:44/14:57/24:21/32:45). Không chạy lại `package.py` để khỏi mất nguồn (T10/T13/T15). Bản sao lưu: `.work/_cu/t28_desc_backup_20261201/`.
- `intro_kenh_JA_t28.mov` sao từ `intro_kenh_JA_t26.mov` (t24 = t26 từng byte).
- H24 chạy trên stems giả lập (VI/EN/JA ĐẠT); A14 không kiểm lại được ở máy này.
