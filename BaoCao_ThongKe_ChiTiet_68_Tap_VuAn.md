# BÁO CÁO TOÀN DIỆN KHO NỘI DUNG VÀ DỰ ÁN AMBER EYES
> **Thời điểm cập nhật:** 05/12/2026 (đợt 10 — **người dùng QC đạt Tập 59–61: đã nhập 456 ảnh (138 + 169 + 149) vào `assets/bg/`, `--check` + `qc_bg_mapping` ĐẠT cả 3 tập; Tập 61 sinh xong trên Kaggle sau khi hạn mức GPU mở lại** — xem mục XVIII) · trước đó: 05/12/2026 (đợt 9 — **sinh đủ ảnh Tập 66, 67, 68, 69 bằng Cloudflare: 632 ảnh, 4/4 cổng ĐẠT — xem mục XX**) · trước đó: 04/12/2026 13:24 (đợt 8 — **sửa `bg_jobs` Tập 62 & 64, sinh xong ảnh Tập 62–65 bằng Cloudflare — xem mục XIX**) · trước đó: 03/12/2026 14:15 (đợt 7 — **Kaggle FLUX Tập 59–60 sinh xong (307 ảnh), chờ QC, chưa nhập `assets/bg/`; Tập 61 bị chặn do hết hạn mức GPU tuần của Kaggle** — xem mục XVIII · trước đó đợt 6 — **sinh ảnh nền Tập 50–58 trên Kaggle FLUX.2-klein-4B: ĐỦ 1.388/1.388 ảnh, QC đạt, đã nhập `assets/bg/`, `--check` ĐẠT cả 9 tập** — xem mục XVII · trước đó đợt 5 — **sinh ảnh Tập 42/43 xong, Tập 44 dở** · trước đó: 30/11 10:30 đợt 3 — **sinh ảnh nền Tập 31 + Tập 32 bằng Cloudflare FLUX** · kịch bản Tập 31 thêm 8 câu thoại ⇒ bổ sung 2 ảnh mới + sửa 4 job · đối chiếu danh sách tập · viết lại `bg_jobs` Tập 42/44/45 · sinh ảnh Tập 33/34 · hoán đổi Tập 31 ↔ Tập 69)  
> **Kênh:** Amber eyes — Phân tích tâm lý học tội phạm qua những hồ sơ có thật & Chuyên đề giải mã hành vi.  
> **Tình trạng nghiệm thu hệ thống:**
> - **Cấu trúc thư mục chuẩn hóa:** Đã chuyển 100% các tập hồ sơ vào `01_KICH_BAN/Ho_So_Toi_Pham/` (**246 thư mục** — thêm Tập 69 ngày 27/11) và `02_SAN_XUAT/Ho_So_Toi_Pham/` (**245 thư mục**: Tap01–Tap68 × VI/EN/JA/KO theo bộ đã dựng). Gốc `01_KICH_BAN` và `02_SAN_XUAT` hoàn toàn sạch sẽ, 0 thư mục rác/lạc vị trí.
> - **Sắp xếp xen kẽ 69 tập vụ án:** Hoàn tất hoán vị vị trí, đồng bộ tên tập chính xác theo hồ sơ án thật, quốc gia thực tế, mã tiền tố ảnh (`assets/bg/`), bảng shot kỹ thuật và sổ kiểm định `provenance.json`. **Ngày 27/11/2026: thêm hồ sơ Đoàn Văn Sáng (Lạng Sơn) và hoán đổi vị trí Tập 31 ↔ Tập 69 (Đoàn Văn Sáng xuống Tập 31, Chris Watts lên Tập 69).**
> - **Kho tài sản ảnh Graphic Novel Noir:** Đo lại **30/11/2026 (sau đợt Tập 27 & 28)** — **5.296 file ảnh ở gốc `assets/bg/`**; tính cả thư mục con (`_raw/` 590 file · `outputs/` 150 · `_gemini_backup/` 3) là **6.039 file**. **32/69 tập đã đủ ảnh theo tên chuẩn** (Tập 10–41 — gồm **Tập 31 = 170/170** và **Tập 32 = 143/143** vừa sinh xong); **Tập 27 và Tập 28 đã tăng lên 176/176 ảnh và Tập 33 lên 152/152 ảnh (mục XIII)**; **Tập 42 có 210 file mẫu chung đã xoá ⇒ 0/151**; Tập 37 đã đủ 165/165 (01/12). **Còn 4.271 ảnh / 32 tập thiếu theo tên chuẩn**, trong đó 7 tập (T02–T06, T08, T09 = 400 ảnh) là ảnh cũ đặt tên không theo tập (xem VI.6/VII.8) ⇒ **thực cần sinh mới: 25 tập / 3.871 ảnh**.
> - **Series mới bổ sung:** Thêm series **"Bảy Tâm Lý Và Hành Vi" — 140 tập / 14 chuyên đề / 3.897 phần tử thoại / 26.912 câu / 765.276 từ** tại `01_KICH_BAN/BayTamLyVaHanhVi/` (140/140 tập có `kichban_tapXX.md` + `REVIEW_kichban_tapXX.md`); bên cạnh series 45 tập `TamLyHocToiPham` (**10.545 câu · 229.559 từ · 4.295 job ảnh nền**, 14/45 tập đạt ngưỡng H25/H27).
> - **Sản xuất video:** Tập 24 (VI/EN/JA) và Tập 25 (VI/JA) đã có `*_master.mp4` trong `xuat_ban/`; **Tập 25 EN đang dựng** (bắt đầu 27/11 08:00, 4 worker).

---

## I. TỔNG HỢP TOÀN BỘ KHO NỘI DUNG AMBER EYES

| Chỉ số tổng quan | Series 1: Hồ Sơ Vụ Án Thật | Series 2: Chuyên Đề Tâm Lý Học (45 tập) | Series 3: Bảy Tâm Lý Và Hành Vi (140 tập) | TOÀN KÊNH AMBER EYES |
|:---|:---:|:---:|:---:|:---:|
| **Số lượng tập** | **69 tập** (Tập 01 – 69) | **45 tập** (Tập 01 – 45) | **140 tập** (Tap01 – Tap140) | **254 tập hoàn chỉnh** |
| **Định dạng sản xuất** | Video Graphic Novel Noir (5 Hồi) | Podcast / Video Tài liệu Phân tích Tâm lý | Phim tài liệu tâm lý tội phạm (5 Hồi) | Graphic Novel Noir & Forensic Podcast |
| **Số câu thoại / lượt thoại** | **14,971 câu thoại** (14.737 + 234 câu của Tập 69 mới) | **10.545 câu** (229.559 từ) | **26.912 câu** (765.276 từ · 3.897 phần tử thoại) | **52.428 câu thoại** (3 series) |
| **Kho ảnh minh họa (`assets/bg/`)** | **7.120 ảnh** (đo 02/12) theo tiền tố tập · graphic novel noir | **4.295 job ảnh nền** (14/45 tập đạt H25/H27) | *Chưa lập `bg_jobs`* | **4.622 file** ở gốc (5.365 file tính cả thư mục con) |
| **Số shot kỹ thuật** | **14,357 shots** (Tập 25–40 đã có `Bang_Shot_Anh` + `shot_map`) | *45 kịch bản đã phân bổ 5 Hồi chuẩn* | *140 kịch bản đã phân bổ 5 Hồi chuẩn* | **14.357+ shots** |
| **Trạng thái cấu trúc thư mục** | `01_KICH_BAN/Ho_So_Toi_Pham/` (246)<br>`02_SAN_XUAT/Ho_So_Toi_Pham/` (245) | `01_KICH_BAN/TamLyHocToiPham/`<br>`02_SAN_XUAT/TamLyHocToiPham/` (135) | `01_KICH_BAN/BayTamLyVaHanhVi/` (14 chuyên đề × 10 tập) | **Đã phân loại riêng biệt, không xung đột** |
| **Video đã xuất bản (`*_master.mp4`)** | Tập 24 (VI/EN/JA) · Tập 25 (VI/JA), EN đang dựng | *chưa dựng* | *chưa dựng* | **5 file master.mp4** |

---

## II. CHI TIẾT SERIES 1: 69 HỒ SƠ VỤ ÁN CÓ THẬT (ĐÃ SẮP XẾP XEN KẼ HÀI HÒA)
- **Cơ chế hoán vị:** Đan xen các châu lục (Mỹ, Canada, Anh, Nhật Bản, Hàn Quốc, Việt Nam, Trung Quốc, Hồng Kông, Úc, Áo, Pháp, Đức, Ý, Brazil, Bỉ, Colombia, New Zealand...), các loại tội phạm (sát nhân hàng loạt, lừa đảo tài chính, thao túng tâm lý, án mạng gia đình, tội phạm công nghệ cao) và mức độ kịch tính.
- **Tiêu chuẩn dữ liệu:** 100% khớp bảng shot kỹ thuật, tiền tố ảnh `assets/bg/` đồng bộ với mã tập mới, sổ bản quyền `provenance.json` toàn vẹn.

| Tập | Tên tập / Hồ sơ vụ án | Quốc gia | Số câu | Số ảnh | Số shot | Cơ sở tính số shot |
|:---:|:---|:---:|:---:|:---:|:---:|:---|
| **Tap 01** | Hồ Sơ Gypsy Rose Blanchard & Dee Dee — Độc Dược Nhân Danh Tình Mẹ (Hội Chứng Münchausen) | Mỹ | **205** | **0** | **203** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 02** | Hồ Sơ Russell Williams — Đại Tá Hai Mặt & Vực Thẳm Leo Thang (Khi Ngưỡng Thỏa Mãn Sụp Đổ) | Canada | **203** | **0** | **161** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 03** | Hồ Sơ Edmund Kemper — Gã Khổng Lồ IQ 145 & Chiếc Gương Giải Phẫu Tâm Trí | Mỹ | **218** | **0** | **110** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 04** | Hồ Sơ Charles Cullen — Thiên Thần Tử Thần & Phức Cảm Chúa Trời Y Khoa | Mỹ | **212** | **0** | **103** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 05** | Hồ Sơ Dennis Rader (BTK) — Chiếc Đĩa Mềm Màu Tím & Cơn Nghiện Ái Kỷ 30 Năm | Mỹ | **209** | **0** | **110** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 06** | Hồ Sơ John Wayne Gacy — Nụ Cười Chú Hề & 29 Bí Mật Dưới Sàn Nhà | Mỹ | **212** | **0** | **129** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 07** | Hồ Sơ Michelle Carter & Conrad Roy — Bản Án Giết Người Bằng Tin Nhắn | Mỹ | **219** | **0** | **223** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 08** | Hồ Sơ Shoko Asahara & Aum Shinrikyo — Thao Túng Tâm Lý Tinh Hoa & Thảm Họa Sarin Tokyo | Nhật Bản | **218** | **0** | **223** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 09** | Hồ Sơ Charles Manson — Nghệ Thuật Xóa Bỏ Bản Ngã & Thảm Kịch Spahn Ranch | Mỹ | **207** | **0** | **204** | Bảng shot timeline đã neo audio master · 26/11: chưa có ảnh · 26/11: ảnh gốc còn ở `_raw/`, chưa có file theo tiền tố `tNN_` |
| **Tap 10** | Hồ Sơ Colleen Stan — Chiếc Hộp Gỗ Dưới Gầm Giường & Sự Bất Lực Tập Nhiễm | Mỹ | **240** | **71** | **244** | Bảng shot timeline đã neo audio master |
| **Tap 11** | Hồ Sơ Paul Bernardo & Karla Homolka — Cặp Đôi Ken & Barbie & Hội Chứng Điên Cuồng Đôi | Canada | **272** | **136** | **275** | Bảng shot timeline đã neo audio master |
| **Tap 12** | Hồ Sơ Jim Jones & Peoples Temple — Thảm Kịch Jonestown & Cuồng Giáo Tẩy Não | Mỹ / Guyana | **249** | **152** | **254** | Bảng shot timeline đã neo audio master |
| **Tap 13** | Hồ Sơ Jennifer Pan — Vỏ Bọc 'Con Nhà Người Ta' & Lời Nói Dối 10 Năm | Canada | **210** | **117** | **215** | Bảng shot timeline đã neo audio master |
| **Tap 14** | Hồ Sơ Betty Broderick — Sự Thao Túng Thực Tại (Gaslighting) & Cơn Thịnh Nộ Báo Thù | Mỹ | **210** | **147** | **215** | Bảng shot timeline đã neo audio master |
| **Tap 15** | Hồ Sơ Jodi Arias — Cơn Cuồng Ghen Rối Loạn Nhân Cách Ranh Giới (BPD) & Thảm Kịch Phòng Tắm | Mỹ | **220** | **150** | **225** | Bảng shot timeline đã neo audio master |
| **Tap 16** | Hồ Sơ John List — Kẻ Tước Đoạt Mạng Sống Cả Gia Đình & Cuộc Trốn Chạy 18 Năm | Mỹ | **257** | **147** | **262** | Bảng shot timeline đã neo audio master |
| **Tap 17** | Hồ Sơ Gia Đình Turpin — 13 Đứa Trẻ Trong Ngục Tù Ngoại Ô & Kiểm Soát Cưỡng Chế | Mỹ | **226** | **190** | **231** | Bảng shot timeline đã neo audio master |
| **Tap 18** | Hồ Sơ Lori Vallow & Chad Daybell — Hoang Tưởng Tôn Giáo Chia Sẻ & Bi Kịch Rexburg | Mỹ | **240** | **201** | **242** | Bảng shot timeline đã neo audio master |
| **Tap 19** | Hồ Sơ Nikolas Cruz — Màn Kịch 'Con Quỷ Trong Đầu' & Giả Bệnh Tâm Thần Trước Máy Quay | Mỹ | **241** | **205** | **238** | Bảng shot timeline đã neo audio master |
| **Tap 20** | Hồ Sơ Stephen McDaniel — Khoảnh Khắc Sụp Đổ Trước Ống Kính & Phản Ứng Đóng Băng Kỳ Dị | Mỹ | **241** | **187** | **240** | Bảng shot timeline đã neo audio master |
| **Tap 21** | Hồ Sơ Andrea Yates — Bi Kịch Cơn Loạn Thần Sau Sinh & Khi Ảo Giác Đánh Cắp Thiên Chức | Mỹ | **248** | **140** | **248** | Bảng shot timeline đã neo audio master |
| **Tap 22** | Hồ Sơ Dalia Dippolito — Nước Mắt Cá Sấu Của Kẻ Thuê Sát Thủ Giết Chồng | Mỹ | **248** | **140** | **140** | Bảng shot timeline đã neo audio master |
| **Tap 23** | Hồ Sơ Richard Ramirez (Night Stalker) — Ám Ảnh Bệnh Hoạn & Hội Chứng Say Mê Tội Phạm | Mỹ | **245** | **150** | **136** | Bảng shot timeline đã neo audio master |
| **Tap 24** | Hồ Sơ Lee Choon-jae — Ký Ức Kẻ Sát Nhân Hwaseong & Sự Thật 33 Năm Dưới Lớp Sương Mù | Hàn Quốc | **246** | **155** | **265** | Bảng shot timeline đã neo audio master |
| **Tap 25** | Hồ Sơ Yoo Young-chul — Sát Nhân Áo Mưa & Cơn Cuồng Nộ Thù Hận Xã Hội | Hàn Quốc | **230** | **140** | **235** | Quy tắc chuẩn (230 câu + 5 thẻ chuyển/kết) |
| **Tap 26** | Hồ Sơ Miyuki Ishikawa — Nữ Hộ Sinh Kotobuki & Tội Ác Dưới Vỏ Bọc Từ Thiện | Nhật Bản | **240** | **176** | **176** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 27** | Hồ Sơ Nguyễn Hải Dương — Thảm Án Bình Phước, Tổn Thương Ái Kỷ & Thao Túng Đồng Phạm | Việt Nam | **240** | **176** | **176** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh · tăng 152→176 ngày 30/11/2026 (tách 24 shot, sinh 24 ảnh Cloudflare; bản cũ `.work/_cu/bg_jobs_tap27_truoc_176_20261130.json`), chờ QC mắt 24 ảnh mới |
| **Tap 28** | Hồ Sơ Lê Văn Luyện — Cơn Cuồng Loạn Trong Đêm Mưa Bão & Bi Kịch Vị Thành Niên | Việt Nam | **240** | **176** | **176** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh · tăng 152→176 ngày 30/11/2026 (tách 24 shot, sinh 24 ảnh Cloudflare; bản cũ `.work/_cu/bg_jobs_tap28_truoc_176_20261130.json`), chờ QC mắt 24 ảnh mới |
| **Tap 29** | Hồ Sơ Jeffrey Dahmer — Nỗi Sợ Bị Bỏ Rơi Bệnh Lý & Ảo Tưởng Kiểm Soát Tuyệt Đối | Mỹ | **240** | **152** | **152** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 30** | Hồ Sơ Nguyễn Đức Nghĩa — Vỏ Bọc Thư Sinh & Cạm Bẫy Của Sự Quen Thuộc | Việt Nam | **240** | **204** | **204** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 31** | Hồ Sơ Đoàn Văn Sáng — Vỏ Bọc Công Quyền, Hội Nhóm Kín & Mười Tháng Sống Hai Mặt Tại Lạng Sơn | Việt Nam | **242** | **170** | **170** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 32** | Hồ Sơ Trương Tử Cường — Tướng Cướp Thế Kỷ & Tâm Lý Con Bạc Bệnh Lý Hồng Kông | Hồng Kông | **240** | **143** | **143** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 33** | Hồ Sơ Natascha Kampusch — 3.096 Ngày Dưới Lòng Đất & Ý Chí Sinh Tồn Đánh Bại Thao Túng | Áo | **240** | **152** | **152** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh · tăng 136→152 ngày 30/11/2026 (tách 16 shot, sinh 16 ảnh Cloudflare; bản cũ `.work/_cu/bg_jobs_tap33_truoc_152_20261130.json`), chờ QC mắt 16 ảnh mới |
| **Tap 34** | Hồ Sơ Ted Kaczynski (Unabomber) — Cơn Cuồng Nộ Trí Thức & Bước Đột Phá Ngôn Ngữ Học Pháp Y | Mỹ | **210** | **148** | **148** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 35** | Vụ Án Hello Kitty — Tâm Lý Nhóm Băng Đảng & Bước Thang Phi Nhân Hóa Hồng Kông | Hồng Kông | **238** | **150** | **150** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ 150/150 ảnh, sinh Cloudflare 30/11/2026 (12,3 phút, 0 lỗi), chờ QC mắt |
| **Tap 36** | Hồ Sơ Quái Vật Florence — Cơn Ác Mộng Đồi Tuscany & Phân Tích Địa Lý Hành Vi | Ý | **237** | **157** | **157** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 37** | Hồ Sơ Nguyễn Đức Anh — Tâm Lý Cuồng Yêu Hóa Sát Nhân & Hành Vi Tàn Sát Overkill Đồng Nai | Việt Nam | **221** | **165** | **165** | Số shot = số ảnh trong bảng mapping H28, đo 30/11/2026 · **30/11: mở rộng 122→165 job; rà 122 ảnh: giữ 107, loại 15 (chữ/mặt lộ/thòng lọng/lệch lời); còn 58 ảnh cần sinh (43 mới + 15 sinh lại)** — xem `90_LUU_TRU/BaoCao_Tap37_RaSoatAnh_165_20261130.md` · **01/12: đã sinh đủ 58 ảnh (43 mới + 15 sinh lại), 165/165 file, chờ QC mắt** |
| **Tap 38** | Hồ Sơ Aileen Wuornos — Nữ Sát Nhân Xa Lộ & Bi Kịch Thù Ghét Đàn Ông Tột Cùng | Mỹ | **218** | **188** | **188** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 39** | Hồ Sơ Lao Vinh Chi & Pháp Tử Anh — Tâm Lý Đồng Phạm & Mặt Nạ Nạn Nhân Suốt 20 Năm | Trung Quốc | **240** | **152** | **152** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh · tăng 135→152 ngày 01/12/2026 (tách 17 shot, sinh 17 ảnh Cloudflare; bản cũ `.work/_cu/bg_jobs_tap39_truoc_152_20261201.json`), chờ QC mắt 17 ảnh mới |
| **Tap 40** | Hồ Sơ Ted Bundy — Chiếc Bẫy Của Lòng Trắc Ẩn & Ảo Tưởng Kiểm Soát Tuyệt Đối | Mỹ | **238** | **154** | **154** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 41** | Hồ Sơ Dr. Harold Shipman — Thiên Thần Tử Thần & Phức Cảm Thượng Đế Y Khoa | Anh | **227** | **157** | **157** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · đủ ảnh |
| **Tap 42** | Hồ Sơ Tsutomu Miyazaki — Căn Phòng 5.000 Cuốn Băng & Vực Thẳm Tách Rời Thực Tại | Nhật Bản | **215** | **151** | **151** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **30/11: `bg_jobs` viết lại đúng kịch bản, cổng mapping ĐẠT, CHƯA sinh ảnh** · **30/11: ĐÃ XOÁ 210 ảnh cũ (bộ mẫu chung, sai nội dung) — Tập 42 hiện 0 có ảnh, người dùng sẽ tạo lại** · **01/12: sinh đủ 151/151 (Cloudflare), cổng ĐẠT** |
| **Tap 43** | Hồ Sơ Suzane von Richthofen — Nghịch Tử Dinh Thự Sao Paulo & Màn Kịch Đẫm Nước Mắt | Brazil | **240** | **159** | **159** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 157 ảnh · **01/12: sinh đủ 159/159, cổng ĐẠT** |
| **Tap 44** | Hồ Sơ Kip Kinkel — Tiếng Nói Trong Tâm Trí, Khởi Phát Tâm Thần Phân Liệt & Xả Súng Học Đường | Mỹ | **240** | **231** | **231** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **30/11: `bg_jobs` viết lại đúng kịch bản, cổng mapping ĐẠT, CHƯA sinh ảnh** · **02/12: sinh đủ 231/231 (109 ảnh còn lại), cổng ĐẠT** |
| **Tap 45** | Hồ Sơ Lâm Quá Vân — Đồ Tể Đêm Mưa & Phức Cảm Bái Vật Giáo Hồng Kông | Hồng Kông | **240** | **162** | **162** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **30/11: `bg_jobs` viết lại đúng kịch bản, cổng mapping ĐẠT, CHƯA sinh ảnh** · **02/12: sinh đủ 162/162, cổng ĐẠT** |
| **Tap 46** | Hồ Sơ Marc Dutroux — Ngôi Nhà Nỗi Sợ Marcinelle & Sự Phản Kháng Của Lương Tri Xã Hội | Bỉ | **241** | **151** | **151** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 151 ảnh · **02/12: sinh đủ 151/151, cổng ĐẠT** |
| **Tap 47** | Hồ Sơ Thùng Xi Măng Tân Trang — Nấm Mồ Bê Tông Trong Phòng Ngủ & 15 Năm Thù Hận | Đài Loan | **240** | **152** | **152** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 152 ảnh · **02/12: sinh đủ 152/152, cổng ĐẠT** |
| **Tap 48** | Hồ Sơ David Bain — Giai Điệu Buổi Bình Minh Đẫm Máu & Cuộc Chiến Pháp Đình Lịch Sử | New Zealand | **240** | **135** | **135** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 135 ảnh · **02/12: sinh đủ 135/135, cổng ĐẠT** |
| **Tap 49** | Hồ Sơ Charles Sobhraj — Bóng Ma Tuyến Đường Hippie Trail & Bậc Thầy Thao Túng | Pháp / Thái Lan | **243** | **190** | **190** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 190 ảnh · **02/12: 92/190 (hết quota) → 03/12: sinh đủ 190/190, cổng ĐẠT** |
| **Tap 50** | Hồ Sơ Joanna Dennehy — Nữ Sát Nhân Peterborough & Cơn Nghiện Bạo Lực Thuần Túy | Anh | **240** | **190** | **190** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **01/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 51** | Hồ Sơ Ngô Tạ Vũ — Thảm Án Đại Học Bắc Kinh & Sự Sụp Đổ Của Chiếc Mặt Nạ Hoàn Hảo | Trung Quốc | **240** | **133** | **133** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **01/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 52** | Hồ Sơ Gia Đình Setagaya — Bí Ẩn Đêm Giao Thừa & Hành Vi Kỳ Dị Của Kẻ Xâm Nhập | Nhật Bản | **221** | **153** | **153** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **01/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 53** | Hồ Sơ Rosemary Ndlovu — Nữ Cảnh Sát Lòng Tham & Bản Hợp Đồng Bảo Hiểm Đẫm Máu | Nam Phi | **242** | **145** | **145** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **01/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 54** | Kỳ Án Điêu Ái Thanh — Bí Ẩn Đại Học Nam Kinh & Tâm Lý Hủy Hoại Chứng Cứ Cực Đoan | Trung Quốc | **240** | **158** | **158** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **02/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 55** | Hồ Sơ Peter Kürten — Ma Cà Rồng Düsseldorf & Nguồn Cội Phân Tâm Học Tội Phạm | Đức | **242** | **193** | **193** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **02/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 56** | Hồ Sơ Bộ Ba Garanhuns — Ảo Tưởng Tẩy Rửa Dân Số & Thảm Kịch Cuồng Giáo Gia Đình | Brazil | **221** | **116** | **116** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **02/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 57** | Hồ Sơ Patrice Alègre — Bóng Đen Toulouse & Cuộc Cách Mạng Hồ Sơ Hành Vi Tại Pháp | Pháp | **227** | **150** | **150** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **02/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 58** | Hồ Sơ Thảm Án Snowtown — Những Chiếc Thùng Axit & Kẻ Thao Túng Lòng Thù Hận | Úc | **240** | **150** | **150** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **02/12: ĐỦ ảnh (Kaggle FLUX, QC đạt, đã nhập; `--check` ĐẠT)** |
| **Tap 59** | Hồ Sơ Pedro López — Quái Vật Dãy Andes & Sự Thao Túng Biên Giới Nam Mỹ | Colombia | **216** | **0** | **138** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **03/12: Kaggle FLUX đã sinh 138/138 (staging `.work/_kaggle_out/t59/png/`), chờ QC của người dùng, CHƯA nhập `assets/bg/`** |
| **Tap 60** | Hồ Sơ Sát Nhân Bạch Ngân — Bóng Ma 28 Năm & Bước Ngoặt Phả Hệ ADN | Trung Quốc | **240** | **0** | **169** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **03/12: Kaggle FLUX đã sinh 169/169 (staging `.work/_kaggle_out/t60/png/`), chờ QC của người dùng, CHƯA nhập `assets/bg/`** |
| **Tap 61** | Hồ Sơ Bóng Ma Heilbronn — Hồ Sơ Sát Nhân Vô Hình & Bài Học Về Ô Nhiễm Mẫu ADN | Đức | **240** | **0** | **149** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · **03/12: Kaggle push bị từ chối (hết hạn mức GPU tuần 30 giờ); chờ reset hoặc chuyển Cloudflare — chờ quyết định** |
| **Tap 62** | Hồ Sơ Adrian Lim — Gã Thầy Pháp Toa Payoh & Vi Mô Cuồng Giáo Giữa Chung Cư HDB | Singapore | **238** | **148** | **148** | 03/12: Đã viết lại kịch bản 238 câu thoại (A2, K10, V9, đối chiếu internet) + đồng bộ `Bang_Shot_Anh_Tap62.md` & `.work/bg_jobs_tap62.json` (152 jobs), còn thiếu 152 ảnh · **04/12: sửa `bg_jobs` (152→148), sinh đủ 148/148** |
| **Tap 63** | Hồ Sơ Moses Sithole — Kẻ Sát Nhân ABC & Cái Bẫy Tuyển Dụng Hậu Apartheid | Nam Phi | **231** | **144** | **144** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 144 ảnh · **04/12: sinh đủ 144/144** |
| **Tap 64** | Hồ Sơ Chu Khắc Hoa — Sát Nhân Cướp Bóng Ma & Tâm Lý Sói Đơn Độc Cực Đoan | Trung Quốc | **235** | **164** | **164** | 03/12: Đã viết lại kịch bản 235 câu thoại (A2, K10, V9, đối chiếu internet) + tạo `Prompt_Sinh_Anh_Tap64.md` & `.work/bg_jobs_tap64.json` (160 jobs), chờ sinh ảnh · **04/12: viết lại `bg_jobs` (160→164), sinh đủ 164/164, cổng ĐẠT** |
| **Tap 65** | Hồ Sơ Juana Barraza — Kẻ Giết Các Cụ Bà & Nữ Đấu Sĩ Lucha Libre Phục Thù Người Mẹ | Mexico | **211** | **134** | **134** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`), đo 30/11/2026 · còn thiếu 134 ảnh · **04/12: sinh đủ 134/134** |
| **Tap 66** | Hồ Sơ Mona Fandey — Nụ Cười Bí Ẩn Dưới Giá Treo Cổ & Vở Kịch Quyền Lực Đen Tối | Malaysia | **241** | **172** | **172** | Đã viết lại kịch bản 241 câu (03/12/2026) · **05/12: viết lại `bg_jobs` (nháp cũ hỏng) 172 job, sinh đủ 172/172 (Cloudflare), cổng H28 ĐẠT, chờ QC mắt — xem mục XX** |
| **Tap 67** | Hồ Sơ Cedric Maake — Kẻ Giết Người Wemmer Pan & Hội Chứng Tắc Kè Hoa | Nam Phi | **220** | **127** | **127** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`) · **05/12: sinh đủ 127/127 (Cloudflare, 7,1 phút, 0 lỗi), cổng ĐẠT, chờ QC mắt — mục XX** |
| **Tap 68** | Hồ Sơ Chu Khải Lượng — Màn Kịch Tìm Cha Mẹ Trước Ống Kính & Tổn Thương Ái Kỷ Hồng Kông | Hồng Kông | **241** | **170** | **170** | 03/12: viết lại kịch bản 241 câu thoại · **05/12: tạo `bg_jobs` mới 170 job (bảng cũ 160 shot lệch số câu, lặp cảnh "angle N" nên bỏ), sinh đủ 170/170 (Cloudflare), cổng ĐẠT, chờ QC mắt — mục XX** |
| **Tap 69** | Hồ Sơ Chris Watts — Chiếc Mặt Nạ Người Chồng Mẫu Mực & Hội Chứng Hủy Diệt Gia Đình | Mỹ | **240** | **163** | **163** | Số shot = số ảnh trong bảng mapping H28 (`shot_map`) · **05/12: sinh đủ 163/163 (Cloudflare, 9,2 phút, 0 lỗi), cổng ĐẠT, chờ QC mắt — mục XX** |

---

## III. CHI TIẾT SERIES 2: 45 TẬP CHUYÊN ĐỀ TÂM LÝ HỌC TỘI PHẠM  ·  *(+ Series 3: 140 tập "Bảy Tâm Lý Và Hành Vi" — xem mục IX.4)*

> **Đo lại 27/11/2026 (nguồn: `.work/tlhtp/index_45_tap.json`):** 45 tập · **10.545 câu thoại** · **229.559 từ** · 4.295 job ảnh nền · **14/45 tập đạt ngưỡng H25/H27** (01–07, 29, 30, 35–38, 40) · 8 tập trùng prompt (29, 30, 31, 32, 33, 34, 39, 43) · 4 tập chưa có `bg_jobs` (41, 42, 44, 45). Cột "Lượt thoại" / "Độ dài (từ)" dưới đây đã cập nhật theo số đo này (bản cũ ghi "681 lượt / 125.132 từ" — chỉ là mẫu chung).
- **Định dạng 5 Hồi chuẩn:**
  1. **Hồi 1 (The Hook):** Nghịch lý tâm lý mở màn.
  2. **Hồi 2 (Vox Pop):** Phỏng vấn góc nhìn người dân ngoài đường (N1, N2, N3).
  3. **Hồi 3 (Forensic & Psychological Analysis):** Chuyên gia tâm lý (Cáo) & Điều tra viên (Sói) giải mã cơ chế khoa học và mổ xẻ án thật.
  4. **Hồi 4 (Psychological Roots):** Nguồn cơn tâm lý "Liệu ai trong chúng ta cũng có thể vướng vào?".
  5. **Hồi 5 (Reflection & Red Flags):** Tấm gương phản chiếu, bài học cảnh báo đỏ sinh tồn và đúc kết triết lý nhân sinh từ Host (Cú).
- **Phân bổ 7 nhóm chuyên đề lớn:**
  - **Nhóm 1 (Tập 01 – 09):** Cơ chế phòng vệ vô thức (*Defense Mechanisms*).
  - **Nhóm 2 (Tập 10 – 17):** Cơ chế ngắt kết nối đạo đức (*Moral Disengagement* - Albert Bandura).
  - **Nhóm 3 (Tập 18 – 25):** Thao túng & Kiểm soát cưỡng chế (*Manipulation & Coercive Control*).
  - **Nhóm 4 (Tập 26 – 33):** Rối loạn nhân cách & Đặc tính bệnh lý (*Dark Tetrad & Pathology*).
  - **Nhóm 5 (Tập 34 – 37):** Tâm lý học xã hội & Động lực nhóm (*Social Dynamics & Group Behavior*).
  - **Nhóm 6 (Tập 38 – 42):** Hành vi hiện trường & Lập hồ sơ tội phạm (*Offender Profiling & Staging*).
  - **Nhóm 7 (Tập 43 – 45):** Tâm lý học nạn nhân & Bản năng sinh tồn (*Victimology & Survival Instincts*).

| Tập | Tên tập | Cơ chế tâm lý / Khái niệm | Vụ án / Hồ sơ dẫn chứng | Lượt thoại | Độ dài (từ) |
|:---:|:---|:---|:---|:---:|---:|
| **Tập 01** | Tập 01: Chiếc Gương Của Quỷ — Phóng Chiếu (Projection) & Ảo Tưởng Tự Vệ | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 1: Phóng Chiếu (Projection) & Chiếc Gương Vỡ Của Bản Ngã. | Vụ án Richard Farley (Ám ảnh cuồng yêu và phóng chiếu tội lỗi lên Laura Black - Sunnyvale, California năm 1988). | **230** | 5.995 |
| **Tập 02** | Tập 02: Chiếc Áo Khoác Đạo Đức — Hợp Lý Hóa (Rationalization) & Nghệ Thuật Tự Lừa Dối | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 2: Hợp Lý Hóa (Rationalization) & Chiếc Áo Khoác Đạo Đức. | Vụ lừa đảo Bernard Madoff (Wall Street) & Lời khai của các kẻ trộm cắp, tham ô tài chính. | **223** | 6.045 |
| **Tập 03** | Tập 03: Mặt Nạ Thiên Thần — Phản Ứng Ngược (Reaction Formation) & Khi Đạo Đức Hóa Ra Dã Tâm | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 3: Phản Ứng Ngược (Reaction Formation) & Mặt Nạ Của Sự Thánh Thiện. | Vụ án Mục sư Jim Jones (vỏ bọc bình đẳng, cứu rỗi nhân loại che đậy bạo quyền) & Các vụ án kẻ đạo đức giả cực đoan. | **218** | 5.788 |
| **Tập 04** | Tập 04: Lưỡi Dao Băng Giá — Trí Tuệ Hóa (Intellectualization) & Khi Tri Thức Vô Cảm | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 4: Trí Tuệ Hóa (Intellectualization) & Sự Lạnh Lùng Của Tri Thức. | Vụ án Nathan Leopold & Richard Loeb (Chicago 1924 - Triết lý Siêu nhân Nietzsche của hai sinh viên thiên tài) & Jeffrey Dahmer (khi miêu tả tội ác như thí nghiệm giải phẫu). | **208** | 5.446 |
| **Tập 05** | Tập 05: Vết Cắn Của Kẻ Hèn — Chuyển Dịch (Displacement) & Khi Kẻ Yếu Lĩnh Đạn | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 5: Chuyển Dịch (Displacement) & Bia Đỡ Đạn Của Sự Hèn Nhát. | Các vụ án bạo lực gia đình bột phát & Vụ án thảm sát nơi công cộng do bị dồn nén sỉ nhục (Vụ án George Hennard - Luby's Cafeteria 1991). | **215** | 5.263 |
| **Tập 06** | Tập 06: Bức Tường Vô Hình — Ngăn Khoang Tâm Lý (Compartmentalization) & Kẻ Hai Mặt | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 6: Ngăn Khoang Tâm Lý (Compartmentalization) & Bức Tường Ngăn Cách Hai Bản Ngã. | Vụ án Dennis Rader (BTK - Ban ngày trưởng ban nhà thờ, đêm đi săn mồi) & Đại tá Không quân Russell Williams. | **241** | 5.763 |
| **Tập 07** | Tập 07: Bức Màn Ảo Mộng — Phủ Nhận (Denial) & Khi Sự Thật Bị Tẩy Xóa | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 7: Phủ Nhận (Denial) & Ảo Tưởng Của Sự Vô Tội. | Vụ án Diane Downs (Oregon 1983 - người mẹ nổ súng vào ba con ruột nhưng kiên quyết phủ nhận, đổ cho kẻ lạ mặt) & Lời khai của các kẻ nghiện ngập, bạo hành. | **242** | 5.445 |
| **Tập 08** | Tập 08: Vực Thẳm Phân Cực — Chẻ Tách (Splitting) & Khi Thiên Thần Hóa Ác Quỷ | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 8: Chẻ Tách / Tư Duy Trắng - Đen (Splitting) & Khi Tình Yêu Hóa Hận Thù. | Vụ án Jodi Arias (Arizona 2008 - thần tượng hóa Travis Alexander rồi chuyển sang thù hận hủy diệt khi bị từ chối) & Rối loạn nhân cách ranh giới (BPD). | **241** | 5.350 |
| **Tập 09** | Tập 09: Thu Nhỏ Tội Ác — Giảm Thiểu Hóa (Minimization) & 'Chỉ Đùa Thôi Mà' | Nhóm 1: Cơ chế Phòng vệ Vô thức — Phần 9: Giảm Thiểu Hóa (Minimization) & Chiếc Kính Lúp Thu Nhỏ Tội Ác. | Lời khai của các kẻ bạo hành gia đình ("Tôi chỉ gạt nhẹ tay, cô ấy tự ngã") & Vụ án O.J. Simpson (các biên bản điều tra bạo hành gia đình trước năm 1994). | **243** | 5.131 |
| **Tập 10** | Tập 10: Tước Đoạt Nhân Tính — Phi Nhân Hóa (Dehumanization) & Khi Đồng Loại Thành Đồ Vật | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 1: Phi Nhân Hóa (Dehumanization) & Khi Con Người Bị Coi Là Rác Rưởi. | Lời khai của các sát nhân hàng loạt coi nạn nhân là "đồ vật thu thập" & Hiện tượng bắt nạt mạng hội đồng (*Cyberbullying*). | **242** | 5.058 |
| **Tập 11** | Tập 11: Mỹ Từ Che Tội Ác — Gán Nhãn Hoa Mỹ (Euphemistic Labeling) & Thuật Thôi Miên Ngôn Từ | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 2: Gán Nhãn Hoa Mỹ (Euphemistic Labeling) & Chiếc Mặt Nạ Ngôn Từ. | Đại án gian lận Enron (gọi hành vi lừa đảo sổ sách là "kỹ thuật tài chính sáng tạo") & Tội phạm có tổ chức gọi thủ tiêu người là "giải quyết công việc". | **243** | 4.619 |
| **Tập 12** | Tập 12: Mũi Giáo Ngược — Đổ Lỗi Cho Nạn Nhân (Victim Blaming) & Nỗi Đau Kép | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 3: Đổ Lỗi Cho Nạn Nhân (Victim Blaming) & Lời Nguyền Của Thế Giới Hoàn Hảo. | Lời khai của các kẻ xâm hại tình dục ("Do cô ta ăn mặc khiêu khích, đi chơi đêm một mình") & Kẻ lừa đảo qua mạng bảo "Tại tham thì thâm". | **242** | 4.573 |
| **Tập 13** | Tập 13: Giọt Nước Trong Biển Lửa — Khuếch Tán Trách Nhiệm (Diffusion of Responsibility) & Tội Ác Đám Đông | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 4: Khuếch Tán Trách Nhiệm (Diffusion of Responsibility) & Tội Ác Của Bầy Đàn. | Vụ bạo lực học đường tập thể & Thảm án bắt nạt mạng hội đồng (Cyber mobbing). | **241** | 4.444 |
| **Tập 14** | Tập 14: Thước Đo Của Quỷ — So Sánh Ưu Thế (Advantageous Comparison) & Ảo Tưởng Nhân Từ | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 5: So Sánh Ưu Thế (Advantageous Comparison) & Thước Đo Quỷ Dữ. | Lời khai của các kẻ trộm cắp, tham ô ("Tôi chỉ trộm tiền chứ có giết người cướp của đâu") & Tội phạm môi trường. | **243** | 4.338 |
| **Tập 15** | Tập 15: Nhân Danh Công Lý — Biện Minh Đạo Đức (Moral Justification) & Chiếc Bẫy Thánh Thiện | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 6: Biện Minh Đạo Đức (Moral Justification) & Khi Tội Ác Mang Danh Nghĩa Cao Cả. | Các vụ khủng bố cực đoan (nhân danh tôn giáo/lý tưởng) & Án mạng vì danh dự (*Honor Killing*). | **242** | 4.476 |
| **Tập 16** | Tập 16: Chiếc Đinh Ốc Vô Tội — Chuyển Dịch Trách Nhiệm (Displacement of Responsibility) & Nỗi Sợ Phục Tùng | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 7: Chuyển Dịch Trách Nhiệm (Displacement of Responsibility) & Chiếc Khiên Mệnh Lệnh. | Thí nghiệm chấn động của Stanley Milgram (Yale 1961 - gạt cần điện giật 450V) & Phiên tòa xét xử Adolf Eichmann (Jerusalem 1961 - "Tôi chỉ là chiếc đinh ốc làm theo lệnh"). | **242** | 4.479 |
| **Tập 17** | Tập 17: Khoảng Cách Vô Cảm — Phớt Lờ Hậu Quả (Distortion of Consequences) & Tội Ác Sau Màn Hình | Nhóm 2: Cơ chế Ngắt kết nối đạo đức (Albert Bandura) — Phần 8: Bóp Méo Hoặc Phớt Lờ Hậu Quả (Disregard or Distortion of Consequences) & Khoảng Cách Vô Cảm. | Tội phạm lừa đảo công nghệ cao xuyên quốc gia (Cybercrime & Romance Scams) & Hành vi che mắt nạn nhân trước khi gây án. | **242** | 4.376 |
| **Tập 18** | Tập 18: Ngọn Đèn Mờ Ảo — Thao Túng Thực Tại (Gaslighting) & Mạng Nhện Tâm Trí | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 1: Thao Túng Thực Tại (Gaslighting) & Nghệ Thuật Làm Điên Loạn Nạn Nhân. | Vở kịch cổ điển Gaslight (1938) & Hồ sơ các vụ bạo lực tinh thần gia đình biến nạn nhân thành người tâm thần. | **247** | 4.381 |
| **Tập 19** | Tập 19: Chiếc Bẫy Ngọt Ngào — Bắn Phá Tình Cảm (Love Bombing) & Cú Rơi Hạ Bệ (Devaluation) | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 2: Bắn Phá Tình Cảm & Thu Hồi Tình Cảm (Love Bombing & Devaluation) & Cơn Nghiện Thao Túng. | Vụ lừa đảo tình ái xuyên quốc gia Shimon Hayut (Kẻ lừa đảo Tinder - The Tinder Swindler) & Chu kỳ bạo lực ái kỷ. | **240** | 4.373 |
| **Tập 20** | Tập 20: Ngọn Lửa Cứu Tinh — Hội Chứng Đấng Cứu Thế (Hero Complex) & Kẻ Tự Tạo Thảm Họa | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 3: Hội Chứng Đấng Cứu Thế / Thiên Thần Áo Trắng (Hero / Savior Complex) & Kẻ Đốt Nhà Đi Cứu Hỏa. | Các vụ án "Thiên thần tử thần" trong ngành y tế (Hồ sơ Y tá sát thủ Charles Cullen / Beverley Allitt) & Những kẻ cố tình tạo ra thảm họa để được tôn vinh. | **244** | 4.421 |
| **Tập 21** | Tập 21: Vòng Kim Cô Của Mẹ — Hội Chứng Münchausen Do Ủy Thác & Địa Ngục Tình Thân | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 4: Hội Chứng Münchausen Do Ủy Thác (Münchausen Syndrome by Proxy) & Vỏ Bọc Tình Mẫu Tử. | Vụ án chấn động thế giới Dee Dee & Gypsy Rose Blanchard (Missouri 2015). | **241** | 4.321 |
| **Tập 22** | Tập 22: Xiềng Xích Vô Hình — Gắn Kết Sang Chấn (Trauma Bonding) & Nghịch Lý Nạn Nhân | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 5: Gắn Kết Sang Chấn (Trauma Bonding) & Cơn Nghiện Bạo Hành. | Vụ án bạo lực gia đình leo thang & Hồ sơ các nạn nhân bị bắt cóc, buôn bán người quay trở lại với kẻ thủ ác. | **241** | 4.100 |
| **Tập 23** | Tập 23: Màn Kịch Đảo Vai — Kỹ Thuật DARVO & Bậc Thầy Đóng Vai Nạn Nhân | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 6: Kỹ Thuật DARVO (Deny, Attack, and Reverse Victim and Offender) & Bậc Thầy Đảo Vai. | Các phiên tòa xét xử tội phạm xâm hại tình dục và bạo lực gia đình (Chiến thuật phản đòn tại tòa án). | **244** | 4.150 |
| **Tập 24** | Tập 24: Tấm Lưới Tàng Hình — Mồi Chài (Grooming) & Nghệ Thuật Bào Mòn Ranh Giới | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 7: Mồi Chài & Thử Nghiệm Ranh Giới (Grooming) & Nghệ Thuật Thuần Hóa Con Mồi. | Các vụ án lạm dụng tình dục vị thành niên & Lừa đảo bẫy nợ, buôn người xuyên biên giới. | **242** | 4.205 |
| **Tập 25** | Tập 25: Chiếc Lồng Kính — Cô Lập Xã Hội (Isolation) & Đòn Bẩy Tam Giác Hóa (Triangulation) | Nhóm 3: Các dạng Thao túng & Kiểm soát cưỡng chế — Phần 8: Cô Lập Xã Hội & Tam Giác Hóa (Isolation & Triangulation) & Chiếc Lồng Giam Vô Hình. | Vụ án kiểm soát cưỡng chế (*Coercive Control*) dẫn đến thảm kịch gia đình & Chiến thuật chia để trị của kẻ bạo hành ái kỷ. | **241** | 4.200 |
| **Tập 26** | Tập 26: Quân Cờ Trong Bóng Tối — Hội Chứng Xảo Quyệt (Machiavellianism) & Triết Lý Kẻ Săn Mồi | Nhóm 4: Rối loạn nhân cách & Đặc tính bệnh lý — Phần 1: Hội Chứng Xảo Quyệt (Machiavellianism) & Bàn Cờ Thao Túng. | Vụ án kẻ chủ mưu Charles Manson (thao túng gia tộc Manson gây thảm án mà không trực tiếp ra tay) & Tội phạm cổ cồn trắng. | **242** | 4.226 |
| **Tập 27** | Tập 27: Lâu Đài Bong Bóng — Nói Dối Bệnh Lý (Pathological Lying) & Thảm Kịch Mạo Danh | Nhóm 4: Rối loạn nhân cách & Đặc tính bệnh lý — Phần 2: Nói Dối Bệnh Lý (Pathological Lying / Pseudologia Fantastica) & Chiếc Bẫy Danh Tính Giả. | Vụ án Jean-Claude Romand (Pháp, năm một nghìn chín trăm chín mươi ba - mạo danh bác sĩ Tổ chức Y tế Thế giới suốt mười tám năm). | **242** | 4.198 |
| **Tập 28** | Tập 28: Vực Thẳm Leo Thang — Cơn Nghiện Ảo Tưởng & Khi Ngưỡng Thỏa Mãn Sụp Đổ | Nhóm 4: Rối loạn nhân cách & Đặc tính bệnh lý — Phần 3: Cơn Nghiện Ảo Tưởng & Leo Thang Kích Thích (Fantasy Escalation) & Ngưỡng Thỏa Mãn Sụp Đổ. | Vụ án Đại tá Không quân David Russell Williams (Canada) & Ted Bundy — Quỹ đạo leo thang từ rình mò, trộm đồ lót sang đột nhập và tước đoạt sinh mạng. | **242** | 4.230 |
| **Tập 29** | Tập 29: Ảo Mộng Cuồng Si — Ảo Tưởng Cuồng Yêu (Erotomania) & Phát Đạn Vì Tình Ái | Nhóm 4: Rối loạn nhân cách & Đặc tính bệnh lý — Phần 4: Ảo Tưởng Cuồng Yêu (Erotomania) & Bẫy Ám Ảnh Của Sát Thủ Đơn Độc. | Vụ ám sát hụt Tổng thống Ronald Reagan của John Hinckley Jr. (Washington D.C., ngày ba mươi tháng ba năm một nghìn chín trăm tám mươi mốt - ám ảnh diễn viên Jodie Foster). | **242** | 5.836 |
| **Tập 30** | Tập 30: Hai Bản Mặt Ác Quỷ — Thái Nhân Cách vs. Chống Đối Xã Hội (Psychopath vs. Sociopathy) | Nhóm 4: Thái Nhân Cách & Nhân Cách Chống Đối Xã Hội (Psychopathy vs. Sociopathy). | Bảng đối chiếu Ted Bundy (Psychopath bẩm sinh, kẻ săn mồi lạnh lùng quyến rũ) vs. Aileen Wuornos (Sociopath hình thành do sang chấn bạo lực và bốc đồng phẫn nộ). | **245** | 5.717 |
| **Tập 31** | Tập 31: Sụp Đổ Hoàng Cung — Cơn Thịnh Nộ Ái Kỷ (Narcissistic Rage) & Kẻ Hủy Diệt Gia Đình | Nhóm 4: Rối loạn nhân cách & Đặc tính bệnh lý — Phần 6: Ái Kỷ Bệnh Lý (NPD) & Cơn Thịnh Nộ Ái Kỷ (Narcissistic Rage) & Thảm Án Hủy Diệt Gia Đình. | Đại án John Emil List (Westfield, New Jersey, ngày mùng chín tháng mười một năm một nghìn chín trăm bảy mươi mốt - sát hại mẹ, vợ và ba con ruột rồi lẩn trốn mười tám năm dưới danh tính mới). | **240** | 5.549 |
| **Tập 32** | Tập 32: Vết Thương Của Kẻ Khát Quyền Lực — Bạo Dâm Bệnh Lý & Khoái Lạc Đau Đớn (Sadism) | Nhóm 4: Bạo Dâm Bệnh Lý & Khoái Cảm Quyền Lực (Sexual Sadism Disorder & Everyday Sadism). | Vụ án Moors Murders (Ian Brady và Myra Hindley — Vương quốc Anh thập niên một nghìn chín trăm sáu mươi). | **244** | 5.397 |
| **Tập 33** | Tập 33: Tiếng Nói Vô Hình Trong Đêm — Loạn Thần & Ảo Giác Ra Lệnh (Command Hallucinations) | Nhóm 4: Loạn Thần, Hoang Tưởng & Ảo Giác Ra Lệnh (Psychosis & Command Hallucinations). | Thảm án Andrea Yates (Trầm cảm sau sinh chuyển thành loạn thần trầm trọng — Houston, Texas năm hai nghìn không trăm lẻ một). | **242** | 5.149 |
| **Tập 34** | Tập 34: Khi Mặt Nạ Thay Thế Lương Tâm — Phi Cá Nhân Hóa (Deindividuation) & Đám Đông Cuồng Nộ | Nhóm 5: Tâm Lý Học Đám Đông — Phi Cá Nhân Hóa (Deindividuation) & Hiệu Ứng Mặt Nạ Vô Danh. | Bạo lực sân cỏ thảm họa Heysel (Bỉ năm một nghìn chín trăm tám mươi lăm) & Làn sóng bắt nạt hội đồng trên không gian mạng (Cyber Mobbing dẫn đến cái chết của Hana Kimura năm hai nghìn không trăm hai mươi). | **243** | 4.950 |
| **Tập 35** | Tập 35: Cái Bẫy Của Quyền Lực — Tuân Phục Mù Quáng & Tư Duy Nhóm (Obedience & Groupthink) | Nhóm 5: Sự Tuân Phục Mù Quáng & Tư Duy Nhóm (Blind Obedience & Groupthink). | Thảm sát giáo phái Đền thờ Nhân dân Jonestown (Guyana năm một nghìn chín trăm bảy mươi tám, hơn chín trăm người thiệt mạng) & Thí nghiệm nhà tù Stanford (Philip Zimbardo năm một nghìn chín trăm bảy mươi mốt). | **240** | 7.361 |
| **Tập 36** | Tập 36: Cơn Điên Của Hai Kẻ Cuồng Si — Rối Loạn Hoang Tưởng Chia Sẻ (Folie à deux) | Nhóm 5: Rối Loạn Hoang Tưởng Chia Sẻ (Folie à deux / Shared Psychotic Disorder) & Cặp Đôi Tội Phạm. | Ngôi nhà kinh hoàng phố Cromwell (Fred và Rose West — Gloucester, Vương quốc Anh giai đoạn một nghìn chín trăm sáu mươi bảy đến năm một nghìn chín trăm tám mươi bảy). | **230** | 7.425 |
| **Tập 37** | Tập 37: Sự Câm Lặng Của Đám Đông — Hiệu Ứng Người Ngoài Cuộc (Bystander Effect) & Sự Thật Vụ Án Kitty Genovese | Nhóm 5: Tâm lý học xã hội & Động lực nhóm — Phần 4: Hiệu Ứng Người Ngoài Cuộc (Bystander Effect) & Huyền Thoại Ba Mươi Tám Nhân Chứng. | Vụ án Catherine "Kitty" Genovese (Kew Gardens, Queens, New York, ngày mười ba tháng ba năm một nghìn chín trăm sáu mươi tư - Sự thật đằng sau bài báo chấn động của tờ New York Times). | **227** | 6.843 |
| **Tập 38** | Tập 38: Chữ Ký Của Kẻ Sát Nhân — Thủ Đoạn Gây Án (MO) vs. Dấu Ấn Ký Tên (Signature) | Nhóm 6: Tâm Lý Học Hình Sự Hiện Trường — Phương Thức Gây Án (Modus Operandi) vs. Dấu Ấn Hành Vi (Signature). | Phương pháp phác họa tâm lý FBI Behavioral Analysis Unit (John Douglas & Robert Ressler) & Hồ sơ Peter Sutcliffe (The Yorkshire Ripper — Vương quốc Anh thập niên một nghìn chín trăm bảy mươi). | **220** | 6.878 |
| **Tập 39** | Tập 39: Chiếc Chăn Đắp Cho Người Đã Khuất — Hành Vi Hủy Bỏ Biểu Tượng (Undoing) | Nhóm 6: Hành Vi Hủy Bỏ Biểu Tượng (Undoing / Symbolic Restitution) & Nỗi Cắn Rứt Muộn Màng. | Các vụ án mạng gia đình và người thân (Dấu vết đắp chăn, đặt gối dưới đầu, lau rửa vết máu, vuốt mắt nạn nhân tại hiện trường). | **222** | 5.070 |
| **Tập 40** | Tập 40: Vở Kịch Vụng Về Của Ác Quỷ — Dàn Dựng Hiện Trường Giả (Crime Scene Staging) | Nhóm 6: Tâm Lý Học Dàn Dựng Hiện Trường (Crime Scene Staging) & Cuộc Đấu Trí Với Khoa Học Hình Sự. | Các vụ án ngụy tạo hiện trường tự sát, tai nạn hoặc trộm cướp giả (Phương pháp phân tích mâu thuẫn hành vi của Hazelwood và Douglas). | **243** | 5.238 |
| **Tập 41** | Tập 41: Kỷ Vật Của Bóng Tối — Chiến Lợi Phẩm (Trophies) & Chu Kỳ Thời Gian Nguội | Nhóm 6: Chiến Lợi Phẩm (Trophies & Souvenirs) & Chu Kỳ Thời Gian Nguội (Cooling-off Period). | Phân loại tội phạm giết người hàng loạt (Serial Killer) vs. Giết người liên hoàn bộc phát (Spree Killer) & Hồ sơ Jeffrey Dahmer (Milwaukee, Wisconsin năm một nghìn chín trăm chín mươi mốt). | **178** | 4.965 |
| **Tập 42** | Tập 42: Ngọn Lửa Của Kẻ Khát Danh — Hội Chứng Herostratus & Tội Ác Bắt Chước (Copycat Effect) | Nhóm 6: Hội Chứng Herostratus & Hiệu Ứng Bắt Chước (Copycat Effect / Media Contagion). | Thảm sát trường trung học Columbine (Eric Harris và Dylan Klebold — Colorado năm một nghìn chín trăm chín mươi chín) & Làn sóng lây nhiễm truyền thông tự sát và bạo lực học đường. | **225** | 5.626 |
| **Tập 43** | Tập 43: Nghịch Lý Trong Căn Hầm — Hội Chứng Stockholm & Bản Năng Sinh Tồn Tuyệt Vọng | Nhóm 7: Tâm lý học nạn nhân & Sinh tồn — Phần 1: Hội Chứng Stockholm (Stockholm Syndrome) & Chiến Lược Sinh Tồn Trong Hầm Ngục. | Vụ cướp ngân hàng Sveriges Kreditbanken tại quảng trường Norrmalmstorg, Stockholm, Thụy Điển (ngày hai mươi ba tháng tám năm một nghìn chín trăm bảy mươi ba - Con tin Kristin Enmark và tên cướp Jan-Erik Olsson). | **242** | 5.199 |
| **Tập 44** | Tập 44: Chiếc Lồng Vô Hình — Sự Bất Lực Tập Nhiễm (Learned Helplessness) & Ý Chí Tự Do | Nhóm 7: Nạn Nhân Học & Cơ Chế Sinh Tồn — Sự Bất Lực Tập Nhiễm (Learned Helplessness) & Xiềng Xích Vô Hình. | Thí nghiệm tâm lý của Martin Seligman (năm một nghìn chín trăm sáu mươi bảy) & Tám năm bị giam cầm trong hầm tối của Natascha Kampusch (Áo giai đoạn một nghìn chín trăm chín mươi tám đến năm hai nghìn không trăm lẻ sáu). | **215** | 4.974 |
| **Tập 45** | Tập 45: Bản Năng Sinh Tồn Cuối Cùng — Đóng Băng, Lấy Lòng (Freeze & Fawn) & Ánh Sáng Tự Thức | Nhóm 7: Nạn Nhân Học & Cơ Chế Sinh Tồn — Phản Ứng Đóng Băng & Lấy Lòng Kẻ Đe Dọa (Freeze & Fawn Response) & Tổng Kết Toàn Bộ Chuỗi Chuyên Đề 45 Tập. | Thuyết Đa Thần Kinh Phế Vị (Polyvagal Theory của Stephen Porges) & Mô hình 4F của Pete Walker & Các vụ án nạn nhân bị tê liệt hành vi trước bạo lực. | **183** | 3.988 |

---

## IV. BẢO CHỨNG CHẤT LƯỢNG & ĐỒNG BỘ KỸ THUẬT
1. **Toàn vẹn tham chiếu code:**
   - Script lõi `.work/edition.py` nhận diện chính xác đường dẫn `01_KICH_BAN/Ho_So_Toi_Pham/` và `02_SAN_XUAT/Ho_So_Toi_Pham/`.
   - Các công cụ `parse_kichban.py`, `build_audio3.py`, `build_video3.py`, `package.py` vận hành trơn tru với mọi cờ `AE_EP=XX`.
2. **Quản lý tài sản số:**
   - **4.622 file ảnh nền graphic novel noir** lưu tại `assets/bg/` (đo 27/11/2026) — 4.389 ảnh theo tiền tố tập; khớp tuyệt đối với bảng shot của các tập đã có ảnh **và mapping ĐẠT** (Tập 42 là ngoại lệ — xem mục IX.1).
   - 100% kịch bản đạt tiêu chuẩn V9 (không mô tả bạo lực giật gân rẻ tiền, tập trung 100% vào phân tích cơ chế tâm lý và hành vi).

---

## V. ĐÁNH GIÁ TIẾN ĐỘ PHỦ ẢNH NỀN GRAPHIC NOVEL NOIR & KẾ HOẠCH BỔ SUNG
> **Kiểm tra thực tế kho đĩa (`assets/bg/`, `assets/bg/_raw/`):**

1. **Hiện trạng phủ ảnh thực tế (đo lại 02/12/2026 17:30 — đối chiếu `bg_jobs_tapXX.json` với từng file `assets/bg/tNN_*.png`):**
   - **Đã đủ ảnh nền (48 tập):** **Tập 10 → 48** (39 tập liên tục) và **Tập 50 → 58** (9 tập). Cổng `map_shot_anh --check` ĐẠT cho các tập đã kiểm; Tập 50–58 sinh bằng **Kaggle FLUX.2-klein-4B** (mục XVII), Tập 42–48 bằng Cloudflare (mục XV–XVI).
   - **Tổng ảnh có file theo `bg_jobs` (tập 02–69):** **7.120 ảnh**; `provenance.json` **8.170 bản ghi**.
   - **Dở dang (1 tập):** **Tập 49** — **92/190** ảnh (hết quota Cloudflare), thiếu **98**.
   - **Chưa có ảnh nền (8 tập, 1.154 ảnh):** Tập 59 (138) · 60 (169) · 61 (149) · 62 (130) · 63 (144) · 65 (134) · 67 (127) · 69 (163).
   - **Chưa có `bg_jobs` (2 tập):** Tập 64, 68 (kịch bản chưa mở rộng — H23). *(Tập 66 đã viết lại kịch bản 241 câu & lập 169 shot ngày 03/12/2026.)* **Tập 01–09:** quy trình cũ, ảnh gốc ở `assets/bg/_raw/`, không theo tiền tố `tNN_` (Tập 02–06, 08, 09 có `bg_jobs` nhưng chưa sinh).
   - **Ảnh còn phải sản xuất (tập 49, 59–63, 65, 67, 69):** **1.252 ảnh** (98 + 1.154).
   - *Số cũ (27/11: 27/69 tập đủ, 4.463 ảnh còn thiếu) đã lỗi thời; Tập 42 đã sinh lại đủ.*

2. **Kế hoạch triển khai sinh ảnh đợt tiếp theo:**
   - **Đợt 1 (Ưu tiên các tập kịch bản 240 câu tiêu biểu, theo số lượng ảnh tăng dần):**
     - Tap 43 (Suzane von Richthofen - Brazil, còn thiếu 157 ảnh — đợt 26/11 bị dừng giữa chừng)
     - Tap 45 (Lâm Quá Vân - Hồng Kông, 174 ảnh)
     - Tap 54 (Điêu Ái Thanh - Trung Quốc, 158 ảnh)
     - Tap 58 (Thảm án Snowtown - Úc, 150 ảnh)
   - **Nguồn sinh ảnh:** **Cloudflare Workers AI FLUX.1-schnell** (user chốt 25/11/2026 — không dùng Kaggle). Hạn mức 10.000 neurons/tài khoản/ngày × 6 tài khoản ⇒ ~360 ảnh/ngày; chia 3 tiến trình song song, mỗi tập ghim 1 account.
   - **Quy trình chuẩn hóa:** Lập bảng prompt graphic novel noir → Chạy sinh ảnh hàng loạt qua Cloudflare FLUX → Đánh số tiền tố `tXX_` → Đưa vào `assets/bg/` và cập nhật `provenance.json` → soi mắt 100 % → `map_shot_anh.py --check`.
   - **Quy tắc bắt buộc khi sinh ảnh (bài học Tập 37–39, mục VIII.4):** không dùng câu cấm chữ (*no text / no signage*) — FLUX bỏ qua và còn vẽ chữ; phải **loại vật thể mang chữ khỏi khung** và mô tả bề mặt trơn (*blank / unmarked / plain*). **Áp dụng cả cho Tập 41/42 — hiện prompt 2 tập này vẫn còn mệnh đề "no text" kiểu cũ ⇒ rủi ro chữ AI cao, bắt buộc soi mắt 100 % trước khi dựng (xem mục IX.1).**

## VI. CẬP NHẬT 25/11/2026 — KIỂM TRA PROMPT ẢNH & MAPPING SHOT TẬP 26–68

### VI.1. Kết quả kiểm tra prompt sinh ảnh (`qc_bg_mapping.py`, cổng H27)
- **Đo lại 27/11/2026 — Đạt (36 tập):** 26–41, 43, 46–63, 65, 67 (mã câu hợp lệ, prompt không trùng, phủ 100% câu).
- **Đo lại 27/11/2026 — Trượt (3 tập):**
  - **Tập 42** (Tsutomu Miyazaki): M1 **130/210 mã sai** · M5 **208/215 câu chưa phủ** · M4 **114/210 MẪU CHUNG** — `bg_jobs_tap42.json` là bộ mẫu chung tạo 26/11, **chưa viết lại** (mục IX.1).
  - **Tập 44** (Suzane von Richthofen): M1 **178/175 mã sai** · M5 **205/240 câu chưa phủ**.
  - **Tập 45** (Lâm Quá Vân): M1 **81/174 mã sai** · M5 **147/240 câu chưa phủ**.
  - *[Đính chính 25/11: Tập 49 trượt do đo nhầm file `…_backup_61cau.md`; đã viết lại toàn bộ 190 prompt — nay **ĐẠT**, xem VI.7.]*
- **Chưa có `bg_jobs`:** Tập 64, 66, 68. Ba tập này **bị loại khỏi mapping** theo quyết định của người dùng. **Tập 69 (mới 27/11/2026) cũng chưa lập `bg_jobs`.**
- **Ảnh thực tế trong `assets/bg/` (đo 25/11/2026):** đủ ảnh Tập 26–30; Tập 40 có 145/149 (thiếu `t40_a1_21…`, `t40_a2_14…`, `t40_a2_28…`, `t40_a5_02…`); Tập 31–39 và 41–67 **chưa có ảnh nào** theo đo này. ⚠ Số liệu này **không khớp** mục V ở trên (mục V ghi đã có ảnh Tập 01–32, 34, 35, 37–40) — cần đối chiếu lại thư mục ảnh/`kaggle_flux` trước khi sinh thêm.

### VI.2. Bảng mapping shot ↔ ảnh
- Script: `.work/map_shot_anh.py` (`py -3 .work/map_shot_anh.py [XX ...]`). Gán **từng câu → đúng 1 ảnh**, gộp các câu liên tiếp cùng ảnh thành 1 shot.
- Đầu ra mỗi tập: `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX/Bang_Shot_Anh_TapXX.md` (bảng để dựng video) + `.work/shot_map_tapXX.json`.
- Kết quả 39 tập: **37 tập không lỗi, mỗi ảnh đúng 1 shot**; Tập 26 (đã sửa, xem VI.3); Tập 40 còn 1 lỗi: câu `5.05#11` bị 2 ảnh cùng nhận (`t40_a5_23_closing_card…`, `t40_a5_27_final_amber_eyes_insignia_seal`) ⇒ ảnh `a5_27` chưa có shot.
- Thời lượng shot là **ƯỚC LƯỢNG** (3,6 tiếng/s + nghỉ 0,45 s/câu); thời lượng thật lấy từ `timeline_s` sau khi có audio (H14). Phần lớn tập có 35–100 shot ước > 15 s (H10) — cần đo lại khi có timeline.

### VI.3. Tập 26 — nguyên nhân lặp ảnh và cách sửa
- **Nguyên nhân:** `bg_jobs_tap26.json` có 32 job `t26_aN_xNN_…` được chèn **vào giữa** đoạn câu mà job gốc đã phủ, nhưng job gốc **không được cắt lại**: nó chỉ còn 2 mã đầu mút (vd `"1.04#7,1.06#1"`), trong khi các câu giữa thuộc job "x". ⇒ 9 ảnh bị gán vào 2 vị trí cách quãng. **Không thiếu ảnh; prompt gốc đúng cảnh** — sai ở mã câu.
- **Cách sửa (người dùng chọn 25/11/2026):** mỗi job gốc chỉ giữ mã câu đầu; mã câu thứ hai chuyển sang **job mới có prompt riêng** (đặt tên hậu tố `b`). Sao lưu trước khi sửa: `.work/_cu/bg_jobs_tap26_truoc_tach_lap_20261125.json`.
- **Sau sửa:** 167 → **176 job/ảnh**; `qc_bg_mapping.py 26` ĐẠT (M1 0/176 · M5 0/240 · M4 176/176); `map_shot_anh.py 26`: 176 shot, **0 ảnh lặp**.

| # | Ảnh gốc (giữ câu) | Ảnh mới (câu) | Cảnh mới |
|---|---|---|---|
| 1 | `t26_a1_07_midnight_interrogation_waseda_precinct` (1.04#7) | `t26_a1_07b_gravedigger_statement_lamplit_bench` (1.06#1) | Bàn thẩm vấn, mũ vải + cốc trà, bóng sĩ quan đối diện |
| 2 | `t26_a1_13_forensic_detectives_assembling_dossier` (1.07#7) | `t26_a1_13b_police_hq_corridor_urgent_arrest_order` (1.09#1) | Hành lang trụ sở cảnh sát lúc rạng đông, bóng sĩ quan lên xe |
| 3 | `t26_a1_16_arrest_of_ishikawa_collaborators` (1.09#6) | `t26_a1_16b_cold_clinic_hallway_unsettling_stillness` (1.10#1) | Hành lang nhà hộ sinh trống, bóng đèn trần, dãy cửa đóng |
| 4 | `t26_a2_02_benevolent_facade_charity_trap` (2.02#3) | `t26_a2_02b_kind_offer_across_tea_table` (2.04#1) | Bóng người phụ nữ rót trà đối diện cặp vợ chồng, hơi trà bốc lên |
| 5 | `t26_a2_05_heavy_door_locks_behind_victim` (2.04#6) | `t26_a2_05b_indifferent_empty_desk_no_adoption_search` (2.06#1) | Bàn làm việc trống, sổ trắng, điện thoại tắt, ghế phủ bụi |
| 6 | `t26_a3_06_compartmentalization_dark_mind` (3.03#7) | `t26_a3_06b_compassion_mask_hairline_crack` (3.04#1) | Mặt nạ sứ nứt một đường mảnh trước gương tối |
| 7 | `t26_a3_11_institutional_blindspot_complicity` (3.05#7) | `t26_a3_11b_spotless_hospital_corridor_hidden_rot` (3.06#1) | Hành lang bệnh viện sạch bóng, vài cánh cửa hé mở vào bóng tối |
| 8 | `t26_a5_04_transparency_as_shield` (5.03#3) | `t26_a5_04b_predator_shadow_over_struggling_family` (5.04#1) | Bóng gia đình co ro dưới đèn đường, bóng người áo dài cúi xuống |
| 9 | `t26_a5_08_amber_eyes_four_redflags_overview` (5.04#8) | `t26_a5_08b_amber_window_parent_vigilance` (5.05#1) | Bóng phụ huynh nắm tay trẻ nhìn ra phố tuyết, cửa sổ hổ phách |

- **Trạng thái: ĐÃ SINH ẢNH 25/11/2026** (xem mục VII): 9 ảnh `…b` đã sinh trên Kaggle GPU bằng `FLUX.2-klein-4B`, soi mắt 100 % (H2/H19/H20 — không còn chữ AI, không lộ mặt, không bạo lực/thi thể), đã ghi `provenance.json` (L7). Cổng `py -3 .work/map_shot_anh.py --check 26` **ĐẠT**: 176 shot · lỗi mapping 0 · ảnh thiếu file 0.
- Prompt mới tuân thủ: không chữ/nhãn (H26), không vẽ nạn nhân/bạo lực (H1/V9), người chỉ ở dạng bóng.
- **Bài học (ghi cho A11):** khi chèn job mới vào giữa đoạn câu của job cũ, **phải cắt lại mã câu của job cũ** — mã câu rời rạc (`a#7,b#1`) làm một ảnh lặp 2 vị trí; cổng `qc_bg_mapping.py` hiện chưa bắt lỗi này (M1/M4/M5 đều xanh).

### VI.4. Rà các tập còn lại và xử lý Tập 40 (25/11/2026)
- **Rà 39 tập** (mã câu rời rạc, câu bị 2 ảnh nhận, ảnh lặp): ngoài Tập 26 chỉ **Tập 40** có lỗi cùng loại. 37 tập còn lại sạch (mỗi ảnh đúng 1 shot).
- **Tập 40 — câu `5.05#11` bị 2 ảnh cùng nhận: ĐÃ XỬ LÝ (25/11/2026).** `5.05#11` giữ ảnh `t40_a5_23_closing_card_amber_eyes_dossier`; job `a5_27` được viết lại thành cảnh mới cho câu `5.05#4` (xem VI.5). `qc_bg_mapping.py 40` ĐẠT; `map_shot_anh.py 40`: 154 shot, **0 lỗi, 0 ảnh lặp**.
- **Tập 40 — tách 5 shot ước > 35 s (vi phạm H22 ≤ 30 s/nền)** thành 2 shot, mỗi shot một ảnh; job gốc giữ 2 câu đầu, job mới (hậu tố `b`) nhận câu còn lại. Sao lưu: `.work/_cu/bg_jobs_tap40_truoc_tach_shot_dai_20261125.json`. Sau sửa: 149 → **154 job**; `qc_bg_mapping.py 40` ĐẠT (M1 0/154 · M5 0/238 · M4 154/154); shot dài nhất ước 30 s.

| # | Ảnh gốc (giữ câu) | Ảnh mới (câu) | Cảnh mới |
|---|---|---|---|
| 1 | `t40_a1_03_social_blindspot_concept_halo_effect` (1.02#3–4) | `t40_a1_03b_television_glow_charming_stranger_stereotype` (1.02#5–6) | Phòng khách thập niên 70 sáng bởi ti vi cũ, bóng gia đình, giá tạp chí bìa trống |
| 2 | `t40_a2_14_political_campaign_office_posters` (2.02#4–5) | `t40_a2_14b_two_desks_dual_shadow_crisis_line` (2.02#6–7) | Hai bàn kề nhau ở đường dây nóng, bóng trên tường khác dáng người |
| 3 | `t40_a4_15_fbi_agent_hagmaier_late_night_tapes` (4.08#1–2) | `t40_a4_15b_interview_room_door_ajar_amber_beam` (4.08#3–4) | Phòng vấn tối, cửa hé, vệt sáng hổ phách trên sàn |
| 4 | `t40_a5_10_red_flag_survival_rule_2_trust_instincts` (5.03#5–6) | `t40_a5_10b_open_car_door_headlights_run_to_lit_houses` (5.03#7–8) | Ven đường đêm sương, cửa xe mở, bóng người chạy về phía nhà sáng đèn |
| 5 | `t40_a5_12_fbi_vicap_modern_data_center` (5.04#1–2) | `t40_a5_12b_wall_map_linked_agencies_amber_threads` (5.04#3) | Bản đồ tường trơn không nhãn, chỉ hổ phách nối các cơ quan |

- **Ảnh cần sinh cho Tập 40:** xem danh sách đầy đủ **10 ảnh** ở VI.5.
- **Chưa xử lý (chỉ ghi nhận):** 8 shot ước 30–34 s ở Tập 27 (`3-066`), 29 (`4-107`), 36 (`5-148`, `5-151`, `5-156`), 37 (`3-064`, `4-082`), 47 (`1-023`). Mức vượt nhỏ (≤ 3,6 s) so với sai số của ước lượng ⇒ **chờ có `timeline_s` rồi đo thật**, chỉ tách nếu thật sự > 30 s.

### VI.5. DANH SÁCH ẢNH TẬP 40 CẦN SINH LẠI (25/11/2026) — 10 ảnh
Prompt đã ghi sẵn trong `.work/bg_jobs_tap40.json` (154 job; hiện có 144 file trong `assets/bg/`). Sao lưu: `.work/_cu/bg_jobs_tap40_truoc_sua_prompt_20261125.json`. Ảnh `a5_27` cũ đã sao vào `.work/_cu/bg_old_20261125/t40_replaced/` (file gốc trong `assets/bg/` vẫn còn — **sinh ảnh mới phải ghi đè đúng tên `t40_a5_27_guarded_open_heart_boundary_gate.png`, rồi xoá `t40_a5_27_final_amber_eyes_insignia_seal.png` khỏi `assets/bg/`** để H22 không còn ảnh thừa).

| # | Tên ảnh (`assets/bg/<tên>.png`) | Câu | Lý do sinh | Nội dung prompt mới |
|---|---|---|---|---|
| 1 | `t40_a1_21_composite_sketch_pasted_on_walls` | 1.11#1 | Thiếu file | Góc phố đêm, cột đèn + tường gạch dán các tờ giấy trơn bay trong gió; viết lại theo H26 (mô tả "giấy trơn không dấu", bỏ mệnh đề phủ định) |
| 2 | `t40_a2_14_crisis_hotline_headset_desk_night` *(ĐỔI TÊN từ `…political_campaign_office_posters`)* | 2.02#4–5 | Thiếu file + **prompt cũ sai nghĩa** (văn phòng chiến dịch, trong khi câu nói về đường dây nóng phòng chống tự tử) | Phòng đường dây nóng Seattle thập niên 70: bàn gỗ, điện thoại quay số, tai nghe, đèn ấm |
| 3 | `t40_a2_28_nighttime_highway_lonely_motel_neon` | 2.08#8 | Thiếu file | Nhà nghỉ ven quốc lộ mưa đêm; biển hiệu thay bằng hộp đèn đỏ trơn (tránh AI vẽ chữ neon) |
| 4 | `t40_a5_02_crowd_gathered_outside_prison_gates` | 5.02#2 | Thiếu file | Đám đông bóng người trước cổng nhà tù lúc tảng sáng; thêm pháo hoa nhỏ phía xa cho khớp lời |
| 5 | `t40_a5_27_guarded_open_heart_boundary_gate` *(ĐỔI TÊN + viết lại từ `…insignia_seal`)* | 5.05#4 | Câu `5.05#11` đã có ảnh `a5_23` ⇒ `a5_27` thừa; chuyển sang câu `5.05#4` ("không đóng chặt trái tim nhưng có ranh giới an toàn") | Con đường vườn thắp đèn dẫn qua cổng sắt mở rộng trong tường đá thấp, hàng rào bao quanh |
| 6 | `t40_a1_03b_television_glow_charming_stranger_stereotype` | 1.02#5–6 | Mới tách shot dài | Phòng khách thập niên 70 sáng ánh ti vi cũ |
| 7 | `t40_a2_14b_two_desks_dual_shadow_crisis_line` | 2.02#6–7 | Mới tách shot dài | Hai bàn kề nhau, bóng trên tường khác dáng người |
| 8 | `t40_a4_15b_interview_room_door_ajar_amber_beam` | 4.08#3–4 | Mới tách shot dài | Phòng vấn tối, cửa hé, vệt sáng hổ phách |
| 9 | `t40_a5_10b_open_car_door_headlights_run_to_lit_houses` | 5.03#7–8 | Mới tách shot dài | Ven đường đêm sương, cửa xe mở, bóng người chạy về nhà sáng đèn |
| 10 | `t40_a5_12b_wall_map_linked_agencies_amber_threads` | 5.04#3 | Mới tách shot dài | Bản đồ tường trơn không nhãn, sợi chỉ hổ phách nối các cơ quan |

- **Sau khi sinh:** soi 100 % 10 ảnh (H2/H19/H20 — đặc biệt chữ AI vẽ ở ảnh #1, #3, #4), ghi `provenance.json` (L7), chạy lại `py -3 .work/map_shot_anh.py 40` (cột "Có file" phải 154/154).
- **Trạng thái 25/11/2026: ĐÃ SINH XONG** (xem mục VII) — 10/10 ảnh có file, soi mắt 100 %, ghi `provenance.json`; cổng `py -3 .work/map_shot_anh.py --check 40` **ĐẠT**: 154 shot · lỗi mapping 0 · ảnh thiếu file 0.
- ⚠ **Việc chưa làm (cần lưu ý):** `provenance.json` đang có dòng cho `t40_a2_14_political_campaign_office_posters` và `t40_a5_27_final_amber_eyes_insignia_seal` (tên cũ) — chưa sửa, cần cập nhật khi sinh ảnh mới. Thư mục `.work/_staging_bg_jobs/bg_jobs_tap40.json` là **bản cũ** (chưa có 5 job `b`, tên cũ) — nếu chạy `_sync_bg_jobs.py` có thể ghi đè bản mới.
  - *[25/11: đã ghi 10 dòng mới cho 10 ảnh mới; 2 dòng tên cũ ở trên vẫn còn trong sổ (ảnh cũ đã được sao sang `.work/_cu/bg_old_20261125/t40_replaced/`), xem mục VII.5.]*

### VI.6. KIỂM KÊ ẢNH TRONG `assets/bg/` THEO TẬP (đo 25/11/2026 · 26/11/2026 · **đo lại 27/11/2026**, quét từng file `tNN_*.png|jpg`)
- **Đo lại 27/11/2026:** `assets/bg/` có **4.622 file ảnh** ở gốc + `_raw/` (590 file), `_gemini_backup/` (3), `outputs/` (150, toàn `t15_*`) ⇒ **5.365 file**. Trong 4.622 ảnh gốc: **4.389 ảnh theo tiền tố tập** + 233 ảnh tên cũ không theo tập (`bedroom_door.png`, `cage.png`, `deedee_room.png`…). Đếm theo tiền tố tập và đối chiếu `bg_jobs_tapXX.json`.
- **Tập có đủ ảnh theo job (đo 27/11):** **10–30, 36, 37, 38, 39, 40, 41** (27 tập — đủ 100 % **và** mapping ĐẠT); **Tập 42 có đủ 210 file nhưng mapping TRƯỢT** (mục IX.1). *[25/11: thêm Tập 26 và Tập 40 — xem mục VII; 26/11: thêm Tập 37, 38, 39 — xem mục VIII; **27/11: thêm Tập 41 — xem mục IX.1**]*
- **Tập thiếu một phần:** ~~**26** (167/176 — thiếu 9 ảnh `…b`), **40** (145/154 — cần sinh 10 ảnh, xem VI.5)~~ → **25/11/2026: ĐÃ ĐỦ — 26 (176/176), 40 (154/154).**
- **27/11/2026 — Tập 43 (Suzane von Richthofen) mới có 2/159 ảnh**: đợt Cloudflare 26/11 bị dừng giữa chừng ⇒ còn thiếu **157 ảnh** (xem mục IX.1).
- **Tập KHÔNG có ảnh nào trong `assets/bg/`:**
  - ⚠ **SỐ CŨ (27/11) — đo lại 01/12/2026: xem mục XIV.** Hiện còn 24 tập cần sinh 3.871 ảnh; Tập 31–41 đã đủ.
  - ~~**Có `bg_jobs` hợp lệ nhưng chưa đủ ảnh (29 tập, cần sinh 4,463 ảnh):** 31, 32, 33, 34, 35, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 65, 67.~~
  - *[26/11/2026: Tập 37, 38, 39 đã sinh đủ bằng Cloudflare — xem mục VIII; Tập 36 đã đủ 157 ảnh. **27/11/2026: Tập 41 (157) đã sinh đủ bằng Cloudflare và cổng ĐẠT; Tập 42 có đủ 210 file nhưng `bg_jobs` là bộ mẫu chung ⇒ phải sinh lại; Tập 43 mới có 2/159 — xem mục IX.1.**]*
  - ~~**`bg_jobs` trượt cổng (1 tập):** 49~~ → **[25/11/2026: ĐÃ viết lại toàn bộ 190 prompt, cổng ĐẠT; vẫn cần sinh 190 ảnh — xem VI.7.]**
  - **Chưa có `bg_jobs` (3 tập):** 64, 66, 68. **Tập 69 (mới 27/11/2026) cũng chưa lập `bg_jobs`.**
  - (Tập 02–09 chỉ còn ảnh gốc trong `assets/bg/_raw/`, không còn `t2_…t9_*.png` ở gốc; Tập 01 dùng ảnh tên cũ như `bedroom_door.png`, không theo tiền tố `tNN_`; Tập 07 không có `bg_jobs`. Ngoài phạm vi 26–68, ghi để tham khảo.)

> ⚠ **BẢNG DƯỚI ĐÂY LÀ SỐ ĐO 27/11/2026, ĐÃ CŨ** (vd Tập 31/32/35 ghi 0 ảnh, thực tế nay 170/143/150; Tập 37 ghi 122 job, nay 165; Tập 39 ghi 135, nay 152; Tập 42 ghi 210 file, nay 0; Tập 44/45 ghi 175/174 job, nay 231/162). **Số hiện hành: bảng mục XIV.**

| Tập | Số ảnh cần sinh (= số job) | Ảnh hiện có | Ghi chú ảnh nằm nơi khác |
|---|---|---|---|
| 31 | 163 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 32 | 143 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 33 | 136 | **136/136** | ✅ Đã sinh 30/11/2026 (Cloudflare FLUX) — cổng H28 ĐẠT |
| 34 | 148 | **148/148** | ✅ Đã sinh 30/11/2026 (Cloudflare FLUX) — cổng H28 ĐẠT |
| 35 | 150 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 36 | 157 | 157 | ✔ đã đủ ảnh (26/11) |
| 37 | 122 | 122 | ✔ đã đủ ảnh (26/11) |
| 38 | 188 | 188 | ✔ đã đủ ảnh (26/11) |
| 39 | 135 | 135 | ✔ đã đủ ảnh (26/11) |
| 41 | 157 | **157** | ✔ đã đủ ảnh (27/11, Cloudflare FLUX) |
| 42 | 210 | **210** | ⚠ có file nhưng `bg_jobs` là bộ mẫu chung — mapping TRƯỢT, phải viết lại & sinh lại |
| 43 | 159 | **2** | ⚠ đợt Cloudflare 26/11 bị dừng — còn thiếu 157 ảnh |
| 44 | 175 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 45 | 174 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 46 | 151 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 47 | 152 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 48 | 135 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 50 | 190 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 51 | 133 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 52 | 153 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 53 | 145 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 54 | 158 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 55 | 193 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 56 | 116 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 57 | 150 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 58 | 150 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 59 | 138 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 60 | 169 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 61 | 149 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 62 | 130 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 63 | 144 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 65 | 134 | 0 | cũ trước xáo (sai vụ án), không dùng lại |
| 67 | 127 | 0 | cũ trước xáo (sai vụ án), không dùng lại |

- **Ảnh nằm ngoài `assets/bg/` — KHÔNG dùng được:**
  - `.work/_backup_before_shuffle/assets_bg/` và `.work/_cu/bg_old_20261124/tXX/` có ảnh `t31–t35, t37–t39` (vài trăm file) — là ảnh sinh **trước khi xáo thứ tự tập 24/11/2026**, mô tả vụ án cũ (H27) ⇒ sai nội dung với kịch bản hiện tại.
  - `.work/kaggle_flux/out_t37_k1|k2` có 148 ảnh `t37_*` nhưng **0/122 tên khớp job hiện tại** của Tập 37 ⇒ cũng là bộ cũ, không dùng.
  - `kaggle_flux` của Tập 26 (32 file) đều đã nằm trong `assets/bg/`; Tập 27–30 có dư ảnh ở kaggle_flux so với số job (đã chép đủ vào `assets/bg/`).
- **Đính chính mục V:** câu "đã có ảnh Tập 01–32, 34, 35, 37–40" **không đúng với đĩa hiện tại** — mục V viết trước khi xáo tập (24/11) và dọn đĩa. Hiện chỉ có ảnh dùng được cho Tập 10–30 và Tập 40; **[25/11/2026: Tập 40 đã đủ 154/154]**; 33 tập có prompt chưa có ảnh, 4 tập chưa có prompt hợp lệ.

### VI.7. VIẾT LẠI PROMPT TẬP 49 & XÁC ĐỊNH TẬP CHƯA THỂ VIẾT (25/11/2026)
- **Tập 49 — đã viết lại toàn bộ `bg_jobs_tap49.json`:** 190 job / 190 ảnh cho **243 câu** (nhóm 1–2 câu liên tiếp mỗi ảnh, đa số ≤ 15 s ước). Sao lưu bản cũ: `.work/_cu/bg_jobs_tap49_truoc_viet_lai_20261125.json`.
  - Kiểm tra: `qc_bg_mapping.py 49` **ĐẠT** (M1 0/190 · M5 0/243 · M4 190/190); `scan_bg_content.py 49`: 0 job > 75 từ, 0 từ V9, 0 từ gợi chữ; `map_shot_anh.py 49`: 190 shot, 0 ảnh lặp, 10 shot ước > 15 s, 0 shot > 30 s.
  - Quy ước prompt: không chữ/nhãn (mô tả bề mặt "trơn, không dấu" — H26); người chỉ ở dạng bóng, không lộ mặt (H1); không bạo lực/thi thể/nạn nhân (V9); hộ chiếu, thư, hồ sơ luôn là giấy trắng không chữ.
  - Bảng để dựng: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap49/Bang_Shot_Anh_Tap49.md`. **190 ảnh chưa sinh** (cột "Có file" 0/190); sau khi sinh: soi 100 % (đặc biệt ảnh có hộ chiếu, thư, bản đồ, sổ — nguy cơ AI vẽ chữ), ghi `provenance.json`.
  - ⚠ Cần kiểm lại: trong kịch bản có câu `3.04#6` nhắc "kim tiêm" và `2.06#3` nhắc thuốc gây mê — prompt đã né, nhưng nội dung kịch bản vẫn cần rà K4/V9 khi duyệt kịch bản (không thuộc phạm vi prompt ảnh).
- **Tập 64, 66, 68 — CHƯA viết prompt (cố ý):** kịch bản hiện chỉ có **52 / 61 / 49 câu** (Tập 49 đầy đủ có 243; các tập 26–63 có 207–243 câu). Theo H23, kịch bản phải ở bản tốt nhất (≈ 240 câu, 5 hồi, đủ 10 chỉ dấu) **trước** khi lập ảnh; viết prompt lúc này sẽ phải làm lại khi kịch bản mở rộng. Cần mở rộng kịch bản (K1–K10) rồi mới sinh `bg_jobs`.
- **Sửa công cụ:** `.work/qc_bg_mapping.py` và `.work/map_shot_anh.py` chọn nhầm file kịch bản `…_backup_61cau.md` cho Tập 49 (chọn file sắp xếp cuối theo tên). Đã loại file có chữ `backup` khỏi danh sách (sao lưu bản cũ: `.work/_cu/qc_bg_mapping_truoc_loc_backup_20261125.py`); chạy lại cổng cho 39 tập khác: kết quả không đổi (39 tập vẫn ĐẠT).
- **Cập nhật tổng số ảnh cần sinh (Tập 26–67):** Tập 26 (9) + Tập 40 (10) + 33 tập có prompt sẵn (4.928) + **Tập 49 (190)** = **5.137 ảnh**; Tập 64, 66, 68 chưa tính (chờ kịch bản).

### VI.8. HOÀN THIỆN MAPPING & LUẬT DỰNG VIDEO (25/11/2026)
- **Mapping hoàn thiện cho 40 tập:** 26–63, 65, 67 (có cả Tập 49). Mỗi tập có `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX/Bang_Shot_Anh_TapXX.md` + `.work/shot_map_tapXX.json`; 40/40 tập **0 lỗi mapping, 0 ảnh lặp**. **Tập 64, 66, 68 để nguyên** (kịch bản chưa mở rộng).
- **Luật mới H28 trong `AGENTS.md`** (CLAUDE.md/GEMINI.md đã `@AGENTS.md` nên mọi AI đều đọc): AI dựng video Tập 26–68 **phải đọc `Bang_Shot_Anh_TapXX.md`** và dựng đúng ảnh cho đúng câu; cổng bắt buộc `py -3 .work/map_shot_anh.py --check XX` ĐẠT trước ảnh tĩnh và dựng hình (0 lỗi mapping · bảng không cũ · mọi ảnh có file). Cập nhật thêm L1 (danh sách file phải đọc), bước 7 và bước 9 của quy trình; ghi bẫy vào `TIEU_CHUAN_DUNG_VIDEO.md` A11 #194. Bản sao lưu: `.work/_cu/AGENTS_truoc_H28_20261125.md`, `.work/_cu/TIEU_CHUAN_truoc_A11_194_20261125.md`.
- **Hiện `--check` ĐẠT:** Tập 26 (176/176 ảnh) · Tập 27–30 (đủ ảnh) · Tập 36 (157/157) · **Tập 37 (122/122)** · **Tập 38 (188/188)** · **Tập 39 (135/135)** · Tập 40 (154/154 ảnh) — 26/11/2026. **27/11/2026:** Tập 41 **ĐẠT** (157 shot · lỗi mapping 0 · bảng không cũ · ảnh thiếu 0) · Tập 25 **ĐẠT** (139 shot) · **Tập 42 TRƯỢT — 216 lỗi mapping** (`bg_jobs` là bộ mẫu chung) · Tập 43 TRƯỢT (thiếu 157 ảnh). **TRƯỢT vì thiếu ảnh:** Tập 49 (190) và các tập chưa sinh ảnh — đây là việc người dùng sinh ảnh, mapping không lỗi.

### VI.9. NỐI MAPPING VÀO PIPELINE DỰNG (25/11/2026)
- **Vấn đề:** `build_video3.py` đọc `shots_tXX.json` do `parse_shots.py` sinh từ bảng shot mục 6 của KeHoach; Tập 26+ không có bảng đó ⇒ luật H28 chưa có đường thực thi.
- **Đã sửa:** `.work/map_shot_anh.py --shots XX [--lang vi|en|ja] [--endcard TÊN]` sinh thẳng `.work/shots[_EN|_JA]_tXX.json` từ bảng mapping + `timeline_s_tXX.json` đo thật. Schema giống hệt `shots_t10.json` (cùng bộ khoá, kể cả `flags`); mỗi shot dùng đúng ảnh trong `Bang_Shot_Anh_TapXX.md`; liền mạch; có shot thẻ kết (H12). Tự DỪNG khi: lỗi mapping, thiếu ảnh, thiếu timeline, timeline thiếu mã câu, thứ tự câu lệch. `AGENTS.md` H28 (f) + bước 7 đã cập nhật. Sao lưu: `.work/_cu/map_shot_anh_truoc_shots_20261125.py`.
- **Đã kiểm (timeline GIẢ dựng từ số từ của Tập 27):** 153 shot (152 + thẻ kết), phủ 240/240 câu đúng thứ tự, ảnh khớp mapping 152/152, shot liền mạch, bộ khoá trùng `shots_t10.json`; cổng dừng đúng khi thiếu timeline / timeline lệch mã câu.
- **CHƯA kiểm:** chưa render thật bằng `build_video3.py` (Tập 26+ chưa có audio/timeline thật). Đây là rủi ro còn lại — shot `template=None` + `role=None` theo H26 (khung chỉ ảnh + số) chưa được thử trên renderer; cần chạy ảnh tĩnh (bước 8) ngay khi có audio đầu tiên. Thẻ kết chưa có ảnh riêng (mặc định mượn ảnh shot cuối); EN/JA/KO của `edition.py` mới hỗ trợ tới Tập 29.

---

## VII. SINH ẢNH NỀN TẬP 26 & TẬP 40 TRÊN KAGGLE GPU (25/11/2026)

> Báo cáo đầy đủ (đo đạc, log kernel, QC, sổ xuất xứ): **`90_LUU_TRU/BaoCao_TaoAnh_Tap26_Tap40_20261125.md`**

### VII.1. Phạm vi
- **Tập 26:** thiếu **9** ảnh (job hậu tố `…b` do tách lặp ảnh — mục VI.3) ⇒ **176 job / 176 ảnh**.
- **Tập 40:** thiếu **10** ảnh (5 ảnh thiếu file + 5 job `…b` do tách shot > 30 s — mục VI.4–VI.5) ⇒ **154 job / 154 ảnh**.
- Tổng **19 ảnh**, tất cả đều là job bắt buộc đã có trong `Bang_Shot_Anh_TapXX.md`.

### VII.2. Cách sinh
- Kaggle GPU · `black-forest-labs/FLUX.2-klein-4B` (Apache-2.0 — thương mại được) · 1056×592 → LANCZOS **2112×1188** · 5 steps · guidance 2.2 · hậu kỳ Color 0.65 / Contrast 1.15 / vignette / film grain (theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` v1.0).
- **2 kernel song song** (2 phiên GPU độc lập — mục 5.2 tiêu chuẩn: cấm 2 worker trong 1 phiên vì tràn System RAM): `amber-eyes-flux2-t26-40-miss-k1` (10 ảnh, 10/10 OK) + `amber-eyes-flux2-t26-40-miss-k2` (9 ảnh, 9/9 OK, 676 s). Seed kho riêng `460013…460139`.
- **3 lô detext** (luật mục 6.1 — gỡ vật mang chữ, mô tả bề mặt trơn, thêm “completely blank and unmarked with no writing at all”): 5 ảnh (seed 470xxx) → 1 ảnh bản đồ (480013) → 1 ảnh bản đồ (490013). **0 lỗi sinh** qua mọi lượt ⇒ tổng **26 lượt sinh** cho 19 ảnh dùng được.

### VII.3. QC kết quả (soi mắt 100 %)
- Kích thước **19/19 đúng 2112×1188**; montage 4×5 ô 512 px + zoom full-res các vùng nghi ngờ.
- Lần 1 phát hiện **5 ảnh có chữ AI** (bìa tạp chí, chồng giấy viết tay, tranh treo, màn hình, biển gỉa) → đã sinh lại; lần 2 còn 2 bảng nhỏ trên bản đồ → sinh lại; lần 3 còn 3 dòng chữ ở góc màn hình → sinh lại với màn hình ở trạng thái **tắt**. **Cuối cùng: 0 chữ AI còn sót** (H26), không lộ mặt (H1/V5), không bạo lực/thi thể (V9).

### VII.4. Sổ xuất xứ & cổng kiểm
- `provenance.json`: lượt này **+48 dòng mới** (16 dòng ảnh mới + 32 dòng bổ sung cho 32 ảnh `_x` Tập 26 bị quên ghi sổ từ lô 24/11 — seed dựng lại theo công thức lô, ghi rõ trong `ghi_chu`) và **7 dòng cập nhật** (5 ảnh detext + 2 ảnh bản đồ). **Mọi ảnh `t26_*`/`t40_*` trên đĩa đều có dòng sổ (0 thiếu).** Tổng sổ tại lúc kiểm: **6.181 dòng** (còn tăng do các phiên song song).
- `py -3 .work/map_shot_anh.py --check 26` → **ĐẠT** · 176 shot · lỗi mapping 0 · ảnh thiếu file 0.
- `py -3 .work/map_shot_anh.py --check 40` → **ĐẠT** · 154 shot · lỗi mapping 0 · ảnh thiếu file 0.

### VII.5. Việc còn lại (chờ người dùng quyết)
1. **Ảnh thừa Tập 40:** `assets/bg/t40_a5_27_final_amber_eyes_insignia_seal.png` (ảnh cũ đã bị job mới thay; bản sao ở `.work/_cu/bg_old_20261125/t40_replaced/`) — mục VI.5 yêu cầu xoá khỏi `assets/bg/` để H22 không còn ảnh thừa ⇒ **chờ duyệt xoá** (L4).
2. 2 dòng sổ tên cũ trong `provenance.json` chưa dọn (giữ làm lịch sử).
3. `.work/_staging_bg_jobs/bg_jobs_tap40.json` là **bản cũ** — không chạy `_sync_bg_jobs.py` nếu chưa cập nhật.

### VII.6. Tổng số ảnh cần sinh (cập nhật)
- **Trước 25/11:** T26 (9) + T40 (10) + 33 tập có prompt sẵn (4.928) + T49 (190) = **5.137 ảnh**.
- **Sau lượt sinh này:** **T26 và T40 đã xong (0 ảnh)** ⇒ còn **5.118 ảnh** thuộc 34 tập (31, 32, 33, 34, 35, 36, 37, 38, 39, 41–48, 49, 50–63, 65, 67). Tập 64, 66, 68 chưa có `bg_jobs` (chờ kịch bản mở rộng — H23).
- **[27/11/2026 — cập nhật lại]:** T41 đã sinh đủ 157 ảnh bằng Cloudflare (mục IX.1); **T42 có 210 file nhưng là bộ mẫu chung ⇒ phải viết lại & sinh lại (tính như chưa có)** ⇒ **còn 4.463 ảnh** thuộc **29 tập** (31, 32, 33, 34, 35, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 65, 67). Tập 64, 66, 68, 69 chưa tính.
- *Số liệu toàn cục này chụp tại 25/11/2026 ~10:45; dự án đang có nhiều phiên làm song song nên số ảnh còn lại của các tập khác có thể đã thay đổi — quy ước đếm vẫn là: **job trong `bg_jobs_tapXX.json` chưa có file `assets/bg/<tên>.png` = cần sinh**.*

### VII.7. KIỂM TRA ĐỘC LẬP 19 ẢNH MỚI & MAPPING LẠI TẬP 26, 40 (25/11/2026)
- **Mapping lại:** chạy lại `map_shot_anh.py 26 40` sau khi có đủ ảnh ⇒ `Bang_Shot_Anh_Tap26.md` (176 shot) và `Bang_Shot_Anh_Tap40.md` (154 shot) cột "Có file" **✅ 176/176 và 154/154**; `--check 26` và `--check 40` **ĐẠT** (lỗi mapping 0 · bảng không cũ · ảnh thiếu 0); 0 ảnh lặp.
- **Soi lại độc lập** (montage 3×4 ô 512 px + zoom full-res + đo độ sáng mép/trong; không dựa vào báo cáo sinh ảnh): kích thước 19/19 đúng 2112×1188; **16/19 sạch**; **3 ảnh còn lỗi** mà lượt QC trước chưa bắt được:

| Ảnh | Lỗi | Mức |
|---|---|---|
| `t40_a5_10b_open_car_door_headlights_run_to_lit_houses` | viền giấy kem 4 mép (mép sáng gấp 2,6 lần phần trong) + chữ/logo giả góc dưới trái | H2 + H26 trượt |
| `t26_a1_13b_police_hq_corridor_urgent_arrest_order` | viền giấy kem 4 mép (gấp 2,3 lần) + tờ giấy dán có chữ giả trên tường trái | H2 + H26 trượt |
| `t40_a5_02_crowd_gathered_outside_prison_gates` | biển nhỏ có nét giống chữ ở góc dưới phải (mờ) | nghi, H26 |

- **Quyết định người dùng 25/11/2026: KHÔNG sinh lại 3 ảnh này, giữ nguyên.** Đã ghi vào cột "Mô tả cảnh" và dòng cảnh báo của hai bảng mapping (cơ chế `KNOWN` trong `map_shot_anh.py`, giữ qua các lần sinh lại bảng). Rủi ro còn lại: viền giấy kem có thể lộ trong video ở shot dùng ảnh `a5_10b`, `a1_13b` (trừ khi camera `push` phóng to che mép) — **khi dựng/ảnh tĩnh phải soi 3 shot này**; nếu viền hoặc chữ lộ thì cắt mép ảnh hoặc sinh lại cùng tên.
- **Việc còn treo (không đổi):** ảnh thừa `t40_a5_27_final_amber_eyes_insignia_seal.png` trong `assets/bg/` (chờ duyệt xoá — L4); mục VII.5 mục 2–3. Sao lưu báo cáo trước khi ghi mục này: `.work/_cu/BaoCao_ThongKe_68_truoc_VII7_20261125.md`.
- **25/11/2026 (theo yêu cầu người dùng): ĐÃ xoá ảnh thừa** `assets/bg/t40_a5_27_final_amber_eyes_insignia_seal.png` (chuyển vào Thùng rác; bản sao giữ ở `.work/_cu/bg_old_20261125/t40_replaced/`). Kiểm lại: Tập 40 có 154/154 file = 154 job, **0 ảnh thừa, 0 ảnh thiếu**; `--check 40` ĐẠT. Mục VII.5 điểm 1 đã xong; còn lại 2 dòng sổ tên cũ trong `provenance.json` và `_staging_bg_jobs`.

### VII.8. Vì sao Tập 31–39 "có ảnh" nhưng đo ra 0, và dọn ảnh cũ (25/11/2026)
- Ảnh cũ (sinh trước xáo tập 24/11) đã dời vào `.work/_cu/bg_old_20261124/` và `bg_jobs` viết lại với tên mới ⇒ 0 tên khớp. `provenance.json` và mục V cũ vẫn ghi "có ảnh".
- **Người dùng quyết: sinh lại toàn bộ, xoá ảnh cũ.** Đã xoá (Thùng rác): 7 thư mục `bg_old_20261124/t31,t32,t34,t35,t37,t38,t39` (1.061 ảnh), `_backup_before_shuffle/assets_bg/` (851 ảnh), `kaggle_flux/out_t37_k1|k2`. Giữ `assets/bg/`, các `*_replaced`, `bg_jobs_*` cũ.
- Chi tiết: `90_LUU_TRU/BaoCao_Mapping_Shot_Anh_Tap26-68_20261125.md` mục 8. Đính chính mục V: **hiện chỉ có ảnh dùng được cho Tập 10–30, 36, 40**.


### Soi lại ảnh lần cuối (25/11/2026)

Phạm vi: 7 tập đã có đủ ảnh (26, 27, 28, 29, 30, 36, 40).

**Cổng máy**
- `map_shot_anh.py --check` ĐẠT cả 7 tập: 0 lỗi mapping, bảng không cũ, 0 ảnh thiếu file.
- `qc_bg_mapping.py` ĐẠT cả 7 tập: M1 0 mã sai, M5 0 câu chưa phủ, M4 mọi prompt riêng.
- Số ảnh trên đĩa khớp số shot: 26 = 176, 27 = 152, 28 = 152, 29 = 152, 30 = 204, 36 = 157, 40 = 154.
- `qc_bg_usage.py` không chạy được cho tập 26+: nó đọc `shots_tXX.json`, file này chỉ có sau khi có audio (H28).

**Soi mắt**
- Máy dò chữ `_detect_text_bg.py` xếp hạng các ảnh nghi chữ nhất của tập 26, 36, 40; tôi ghép 28 ảnh vào 3 tờ montage và mở zoom hai ảnh nghi nhất.
- Tập 27, 28, 29, 30 chưa soi mắt lần này.
- Tập 36 sạch: 12 ảnh nghi nhất không có chữ.

| Ảnh | Lỗi | Xử lý |
|---|---|---|
| `t26_a4_23_public_outcry_tokyo_streets` | Chữ AI "RELAEL PASSEN" trên đầu tàu điện, thêm biển phản đối (H26) | **MỚI, chờ quyết định sinh lại** |
| `t40_a1_18_fleeing_taillights_in_the_rain` | Biển số xe có chữ AI "T9Y 110" (H2/H26) | **MỚI, chờ quyết định sinh lại** |
| `t26_a1_13b_…`, `t40_a5_10b_…`, `t40_a5_02_…` | Đã biết từ trước | Giữ nguyên theo quyết định 25/11 |

Hai ảnh MỚI đã ghi cảnh báo ⚠ vào `Bang_Shot_Anh_Tap26.md` và `Bang_Shot_Anh_Tap40.md` (khai ở `KNOWN` của `map_shot_anh.py`). Nếu sinh lại thì giữ nguyên tên file, thêm mệnh đề "no tram destination text, no placards" và "blank unreadable plate".

---

## VIII. ĐỢT SINH ẢNH NỀN TẬP 37 / 38 / 39 BẰNG CLOUDFLARE FLUX (25–26/11/2026)

> Báo cáo chi tiết: **`90_LUU_TRU/Trang_Thai_SinhAnh_Tap37-39_20261125.md`**

### VIII.1. Phạm vi & kết quả

| Tập | Shot = job | Ảnh cuối cùng | Cổng `map_shot_anh --check` | `qc_bg_mapping` |
|---|---:|---:|---|---|
| 37 — Nguyễn Đức Anh (Việt Nam) | 122 | **122** | **ĐẠT** | **ĐẠT** (M1 0/122 · M5 0/221 · M4 122/122) |
| 38 — Aileen Wuornos (Mỹ) | 188 | **188** | **ĐẠT** | **ĐẠT** (M1 0/188 · M5 0/218 · M4 188/188) |
| 39 — Lao Vinh Chi & Pháp Tử Anh (Trung Quốc) | 135 | **135** | **ĐẠT** | **ĐẠT** (M1 0/135 · M5 0/240 · M4 135/135) |
| **Tổng** | **445** | **445** | **3/3 ĐẠT** | **3/3 ĐẠT** |

- 445 ảnh đều hợp lệ (`PIL.verify()`), đúng **2112×1188**, **đúng tên job** ⇒ tự khớp shot (H25/H28); 0 thiếu, 0 thừa.
- `provenance.json`: gộp đủ **445 dòng** t37–39, tổng **6.709 dòng**.

### VIII.2. Nguồn sinh ảnh — CHỈ CLOUDFLARE (không Kaggle)

- **Nguồn duy nhất:** Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell` · 4 steps · hậu kỳ Deep Noir 4 tầng (H21) · crop 16:9 + LANCZOS 2112×1188.
- **User chốt 25/11/2026: chỉ dùng Cloudflare, KHÔNG dùng Kaggle.** 2 kernel Kaggle đã push (`amber-eyes-flux2-t37-r1`, `-t38-r1`) đã **xoá**; **0 ảnh Kaggle lọt vào `assets/bg/`** — toàn bộ 445 ảnh do Cloudflare sinh.
- **Quota:** 10.000 neurons/tài khoản/ngày (6 tài khoản trong `.work/.cloudflare_accounts`), ≈ 166 neurons/ảnh ⇒ **~60 ảnh/tài khoản/ngày**. Hạn mức cuộn 24h từ lần dùng đầu, **không** reset 00:00 UTC như tài liệu Cloudflare ghi.

### VIII.3. Diễn biến

| Thời điểm | Việc | Kết quả |
|---|---|---|
| 25/11 13:57 | Sinh lô đầu | **362 ảnh** (T37 113 · T38 114 · T39 135) — hết quota cả 6 account |
| 26/11 07:41–08:40 | Chờ quota | 6/6 account vẫn **HTTP 429** (hạn mức cuộn 24h) |
| 26/11 13:34 | Quota mở lại | Sinh nốt **130 ảnh** (T37 19 · T38 91 · T39 20) → **đủ 445** |
| 26/11 ~09:00 | Soi mắt 100 % 362 ảnh | **47 ảnh lỗi** (AI vẽ chữ: MOTEL, PAWN SHOP, COURT, AMBULANCE, biển số, bảng hồ sơ, chữ Hán tự) |
| 26/11 ~10:00 | **Vòng 1** — gỡ chữ khỏi prompt + thêm negative | 47 → **37 ảnh còn chữ** |
| 26/11 13:40 | **Vòng 2** — đổi bối cảnh / crop sát | **~37 ảnh vẫn còn chữ** (cải thiện rất ít) |
| 26/11 14:12–14:20 | **Vòng 3** — bỏ hẳn negation + gỡ mọi từ kích hoạt chữ | **37/37 sinh lại thành công** (T37 7 · T38 11 · T39 19) — **user tự soi mắt** |

### VIII.4. Bài học (áp dụng cho mọi đợt sinh ảnh sau)

1. **Negation không hiệu quả với FLUX.1-schnell.** Thêm *"no text, no lettering, no characters, no signage…"* **không ngăn được** AI vẽ chữ; ngược lại, chữ *"signage / no signage"* còn **kích hoạt đúng vật thể cần biển** (ảnh T39 đầy biển Hán tự).
2. **Cách hiệu quả:** **loại bỏ khỏi khung hình mọi bề mặt có thể mang chữ** (biển, bảng, biển số, giấy tờ, màn hình, tiền, nhãn, mặt tiển tòa) và mô tả vật thể **trơn**: *blank / unmarked / plain / bare / featureless*; crop sát vào vật thể, nền xa làm mờ.
3. **Bối cảnh Trung Quốc 1990s là ổ đẩy chữ Hán tự** — cần cân nhắc đổi bối cảnh, không chỉ crop.
4. **Vòng 2 (crop sát, giữ câu negative) gần như vô dụng** ⇒ bỏ negation là bước then chốt, không phải viết lại prompt tinh vi hơn.
5. **Ghi provenance theo shard** (`.work/_prov_shard_tXX.json`) rồi merge 1 lần bằng `merge_prov_shards.py` (ghi atomic) — tránh nhiều tiến trình ghi đục file 6.709 dòng.
6. **Lưu PNG với `optimize=False, compress_level=3`** — `optimize=True` tốn 15–20 s/ảnh **nằm ngoài** block đo thời gian ⇒ dễ tưởng chậm do network. Tốc độ: ~2,5 → **~37 ảnh/phút**.

### VIII.5. Công cụ dùng cho đợt này

| Việc | Đường dẫn |
|---|---|
| Sinh ảnh Cloudflare (lô đầu) | `.work/gen_images_cf_tap3739.py` |
| Sinh nốt + sinh lại ảnh lỗi | `.work/gen_images_cf_resume.py` |
| Client Cloudflare (pool 6 account, auto-failover 429) | `.work/flux_client.py` |
| Viết lại prompt vòng 1 / 2 / 3 | `.work/_rewrite_prompts_flags.py` · `_rewrite_prompts_r2.py` · `_rewrite_prompts_r3.py` |
| Danh sách ảnh lỗi QC (37 ảnh vòng 2) | `.work/_qc_flags_t37_39.json` |
| Gộp sổ xuất xứ | `.work/merge_prov_shards.py` |
| Tờ soi mắt 37 ảnh vòng 3 | `.work/qc_montage/regen_00.jpg` · `regen_01.jpg` · `regen_02.jpg` |
| Backup job json | `.work/_cu/bg_jobs_tapXX_20261126_0845.json` · `_1358_r2.json` · `_1412_r3.json` |

### VIII.6. Việc còn treo

1. **User soi mắt 37 ảnh vòng 3** (tờ `regen_00/01/02.jpg`); ảnh nào còn chữ thì sinh lại **cùng tên** theo hướng VIII.4.
2. **`provenance.json` còn ~446 dòng cũ trỏ file đã xoá** (T37: 148 · T38: 146 · T39: 152) — giữ làm lịch sử theo quyết định 25/11, **chưa dọn**.
3. **Cron Cloudflare** `35724854-772e-449e-af6d-6cf6727415ac` đang **paused** (chưa xoá) — không chạy nền, tránh sinh trùng tên file.

---

## IX. CẬP NHẬT 27/11/2026 — SINH ẢNH TẬP 41/42/43 · SẢN XUẤT TẬP 24–25 · SERIES 140 TẬP · TẬP 69

> **Cách đo:** quét từng file `assets/bg/` (không tin báo cáo cũ), đối chiếu `bg_jobs_tapXX.json` · chạy lại cổng `map_shot_anh.py --check` và `qc_bg_mapping.py` cho các tập liên quan · đếm câu/từ bằng chính parser của dự án (`.work/parse_kichban.py`) · đọc log dựng trong `.work/`.
> **Sao lưu bản gốc trước khi sửa:** `.work/_cu/BaoCao_ThongKe_68_truoc_cap_nhat_IX_20261127.md`

### IX.1. Sinh ảnh nền Tập 41 / 42 / 43 (26/11/2026 chiều, Cloudflare Workers AI FLUX)

**Đo được trên đĩa:** **369 ảnh** mới sinh trong `assets/bg/` (130 file lúc 15h · 239 file lúc 16h ngày 26/11). `provenance.json` tăng từ **6.709 → 7.078 bản ghi**; mẫu bản ghi mới ghi rõ `cong_cu: "Cloudflare Workers AI (@cf/black-forest-labs/flux-1-schnell)"`, `ngay: "2026-11-26"`, `kich_thuoc_goc: [2112, 1188]`, `kiem_tra_thuong_mai: "đạt"` ⇒ **đúng quy trình Cloudflare, 0 ảnh Kaggle lọt vào kho**.

| Tập | Job | File ảnh | `map_shot_anh --check` | `qc_bg_mapping` (H27) | Kết luận |
|---|---:|---:|---|---|---|
| **41** — Dr. Harold Shipman (Anh) | 157 | **157** | **ĐẠT** · 157 shot · lỗi mapping 0 · bảng không cũ · ảnh thiếu 0 | **ĐẠT** (M1 0/157 · M5 0/227 · M4 157/157) | ✔ **Dùng được** (còn thiếu QC soi mắt) |
| **42** — Tsutomu Miyazaki (Nhật Bản) | 210 | **210** | **TRƯỢT** · 8 shot · **216 lỗi mapping** | **TRƯỢT** (M1 **130/210** mã sai · M5 **208/215** câu chưa phủ · M4 **114/210 MẪU CHUNG**) | ✖ **KHÔNG dùng được** — phải sinh lại |
| **43** — Suzane von Richthofen (Brazil) | 159 | **2** | **TRƯỢT** · 159 shot · lỗi mapping 0 · **ảnh thiếu 157** | **ĐẠT** (M1 0/159 · M5 0/240 · M4 159/159) | ⚠ **Prompt tốt, chỉ cần sinh nốt 157 ảnh** |

**Nguyên nhân Tập 42 hỏng (đo trực tiếp trên `bg_jobs_tap42.json`, tạo 26/11 14:38):**
1. **Tên file sai quy ước:** `t42_a1_1_01`, `t42_a2_2_04`… (thêm một đoạn `_hồi_`) trong khi Tập 41/43 dùng `tNN_aX_NN` ⇒ `map_shot_anh.py` không tách được mã câu từ tên → 216 lỗi mapping.
2. **Mã câu là placeholder:** cả 210 job chỉ có **20 giá trị `sentences` phân biệt** (`1.01#1`…`5.01#1`), không khớp câu nào trong kịch bản.
3. **Prompt là bộ mẫu chung:** **181/210 prompt** đều là khuôn *"moody psychological crime documentary background scene (shot N-XX), atmospheric fog, dramatic contrast…"*, chỉ khác số thứ tự ⇒ M4 báo "MẪU CHUNG".
4. **29 prompt còn nhắc bối cảnh không liên quan:** đề tài Hy Lạp cổ đại (đền Artemis/Ephesus, thành phố Athena, v.v.) trong khi Tập 42 là vụ Tsutomu Miyazaki (Nhật Bản, 1988–1989).

⇒ **210 ảnh Tập 42 không dùng cho dựng.** Cần viết lại `bg_jobs_tap42.json` theo đúng mẫu Tập 49 (mục VI.7: mỗi câu một prompt riêng, mã câu thật, tên đúng quy ước `t42_aX_NN_…`) rồi sinh lại toàn bộ.

**Hai rủi ro còn lại:**
- **Chưa có QC soi mắt** cho 369 ảnh này — trong `.work/qc_montage/` không có tờ montage nào cho t41/t42/t43 (tờ mới nhất là `regen_00/01/02.jpg` của Tập 37–39 lúc 26/11 14:20). Bắt buộc soi 100 % trước khi dựng Tập 41.
- **Prompt Tập 41 vẫn dùng mệnh đề cấm chữ kiểu cũ** (`"no text, no watermark"`) — theo bài học mục VIII.4, FLUX bỏ qua mệnh đề này và còn vẽ chữ ⇒ rủi ro chữ AI cao hơn bình thường.

### IX.2. Trạng thái cổng H27 (`qc_bg_mapping.py`) — đo lại toàn bộ Tập 26–67 ngày 27/11

| Kết quả | Số tập | Danh sách |
|---|---:|---|
| **ĐẠT** | 36 | 26–41, 43, 46–63, 65, 67 |
| **TRƯỢT** | 3 | **42** (M1 130/210 · M5 208/215 · M4 114/210 mẫu chung) · **44** (M1 178/175 · M5 205/240) · **45** (M1 81/174 · M5 147/240) |
| **Chưa có `bg_jobs`** | 3 | 64, 66, 68 (chờ mở rộng kịch bản H23) — **Tập 69 mới cũng chưa lập** |

- Đối chiếu với báo cáo 26/11: **Tập 42 là mới trượt** (do `bg_jobs` tạo mới trong ngày 26/11, chưa qua cổng); **Tập 44 và 45 trượt** vì `bg_jobs_tap44/45.json` được viết lại lúc 26/11 15:00–15:03 nhưng mã câu chưa khớp kịch bản.
- Tập 43 **ĐẠT** cổng H27 ⇒ chỉ cần sinh nốt 157 ảnh, không cần viết lại prompt.

### IX.3. Sản xuất Tập 24 và Tập 25 (26/11 → 27/11)

**Tập 24 (Lee Choon-jae) — hoàn tất 3 ngôn ngữ:**
| Ngôn ngữ | File | Dung lượng | Thời điểm |
|---|---|---:|---|
| VI | `Tap24/xuat_ban/Tap24_master.mp4` | 831,2 MB | 26/11 11:21 |
| EN | `Tap24_EN/xuat_ban/Tap24_EN_master.mp4` | 806,1 MB | 26/11 13:32 |
| JA | `Tap24_JA/xuat_ban/Tap24_JA_master.mp4` | 923,4 MB | 26/11 15:29 |
| Thumbnail | `Tap24/xuat_ban/thumbnail.png` | 1,3 MB | 26/11 11:21 |

**Tập 25 (Yoo Young-chul):**
| Việc | Kết quả |
|---|---|
| Mapping | Bỏ job `a5_24` (thẻ kết) khỏi `bg_jobs_tap25.json` (140→139 job), giữ file làm `--endcard` (H12) → `--check 25` **ĐẠT**: 139 shot · lỗi mapping 0 · ảnh thiếu 0; `qc_bg_mapping 25` ĐẠT (M5 230/230 câu phủ) |
| Timeline | File TTS từng câu/acting/stems đã mất ⇒ dựng timeline từ SRT (`.work/_timeline_from_srt_t25.py`), kiểm ASR (faster-whisper base) lệch **≤ 0,3 s**: VI 2039,64 s · JA 2323,28 s · EN 2050,38 s — khớp thời lượng master (T20) |
| Stems | `make_pseudo_stems.py` (VI, JA) + cổng H24 `qc_wave_gate.py` **ĐẠT** 5 vai × VI/JA (chạm trần 1,5–3,0 %, lệch chuẩn 0,25–0,28, p95 0,90) — *stems giả lập ⇒ chưa thay được cổng A14 tầng 1* |
| Dựng VI | `picture.mp4` 2039,63 s → mux `Tap25_master.mp4` **769,9 MB** (26/11 20:20) · LUFS **−16,0** · true peak **−1,9 dBFS** · giải mã 0 lỗi |
| Dựng JA | `picture.mp4` 2323,27 s → mux `Tap25_JA_master.mp4` **875,9 MB** (26/11 21:15) · LUFS **−16,0** · true peak **−3,7 dBFS** · giải mã 0 lỗi |
| Dựng EN | **ĐANG CHẠY** — master âm thanh đã sinh lại 26/11 20:03 sau khi phát hiện mất giọng ~60 s (1112→1174 s, quanh câu `3.06#4`); timeline EN 27/11 07:57 · `shots_EN_t25.json` 07:57 · ảnh tĩnh 140/140 lúc 07:59:59 · **dựng 4 worker từ 08:00** (khoảng 24 % lúc 08:27) |
| Thẻ kết | Vá `.work/_patch_endcard_t25.py` — `map_shot_anh.py --shots` **không sinh `template`/`segments` cho shot cuối** nên thẻ kết bị trống. **LƯU Ý: script dùng chung chưa được vá ⇒ Tập 26+ cũng sẽ bị trống thẻ kết nếu không vá tương tự** |
| Đóng gói | Không chạy `package.py` nguyên script (cần `audio_master_t25.wav` đã bị dọn; sẽ ghi đè `mo_ta.txt`/thumbnail T10/T15) ⇒ chỉ mux tương đương bằng ffmpeg + `package.thumbnail()`. `mo_ta.txt` và `.srt` giữ nguyên |
| Thumbnail | `edition.py` Tập 25 thiếu `thumb_bg` ⇒ khai `thumb_bg = t25_a1_25_yellow_raincoat_figure_approaching` + nhãn JA; thumbnail VI/JA đã sinh tại `xuat_ban/thumbnail.png` (26/11 20:23) |

**Cảnh báo chất lượng còn treo ở Tập 25:** shot dài (VI **58 shot > 15 s**, 4 shot > 30 s; JA 64 > 15 s, 18 > 30 s) · chữ AI trong ảnh nền (`shot_2-046` băng vàng chữ giả, `shot_5-121` biển POLICE; chưa soi full-res `a1_28`, `a1_18`, `a2_08`) · ảnh gần đen (`a1_32`, `a1_22`, `a3_14`, `a2_16`) · stems giả lập nên A14 tầng 1 chưa kiểm được · timeline dựng từ SRT · chưa nghe duyệt cuối.

### IX.4. Series mới: **"BẢY TÂM LÝ VÀ HÀNH VI" — 140 tập / 14 chuyên đề**

- **Vị trí:** `01_KICH_BAN/BayTamLyVaHanhVi/` — **140/140 tập** đều có `kichban_tapXX.md` + `REVIEW_kichban_tapXX.md`.
- **Đo bằng chính parser dự án** (`.work/parse_kichban.py`, chạy lại 27/11): **3.897 phần tử thoại · 26.912 câu · 765.276 từ** — trung bình **192 câu · 5.466 từ/tập**; không tập nào vượt 280 câu.
- **14 chuyên đề (10 tập mỗi chuyên đề):** ChuyenDe00 Bảy Hào Quang & Ảo Tưởng Thuộc Ác · ChuyenDe01 Tự Bảo Vệ Cắt Đứt Đạo Đức · ChuyenDe02 Bỏ Ba Bong Tối & Thái Nhân Cách · ChuyenDe03 Quỹ Đạo Leo Thang & Điểm Gãy Tâm Lý · ChuyenDe04 Thao Túng & Kiểm Soát Tâm Lý · ChuyenDe05 Đấu Trí & Phỏng Vấn · ChuyenDe06 Tâm Lý Học Hiện Trường & Hành Vi Pháp Y · ChuyenDe07 Tâm Lý Học Đám Đông & Điểm Mù Xã Hội · ChuyenDe08 Nạn Nhân Học & Cẩm Nang Sinh Tồn · ChuyenDe09 Trí Nhớ & Nhân Chứng Án Oan · ChuyenDe10 Tâm Thần Học & Pháp Y · ChuyenDe11 Sinh Học Thần Kinh & Tâm Lý Học Phát Triển · ChuyenDe12 Tâm Lý Đồng Phạm · ChuyenDe13 Kỹ Nghệ Xã Hội & Tâm Lý Tội Phạm Kỹ Nguyên Số.
- **Chưa làm:** chưa lập `bg_jobs`, chưa có `Bang_Shot_Anh`, chưa vào `02_SAN_XUAT`, chưa dựng video.

### IX.5. Cập nhật series 45 tập "Tâm Lý Học Tội Phạm" (đo lại từ `index_45_tap.json`)

| Chỉ số | Số đo mới 27/11 | So với báo cáo 26/11 |
|---|---:|---|
| Số tập | **45** | không đổi |
| Câu thoại | **10.545 câu** | thay cho "681 lượt thoại" (đo cũ, chỉ tính mẫu chung) |
| Từ | **229.559 từ** | thay cho 125.132 từ |
| Job ảnh nền | **4.295 job** | + "sẵn sàng khởi tạo theo prompt chuyên đề" |
| Tập đạt ngưỡng H25/H27 | **14/45** (01–07, 29, 30, 35–38, 40) | có danh sách cụ thể |
| Tập trùng prompt (M4) | **8 tập**: 29 (171/175), 30 (161/175), 31 (148/175), 32 (141/175), 33 (135/175), 34 (129/175), 39 (10/175), 43 (12/175) | mới đo được |
| Tập chưa có `bg_jobs` | **4 tập**: 41, 42, 44, 45 | mới đo được |
| JSON đã tách | **45/45** tại `.work/tlhtp/script_tlhtp_tapXX.json` + `index_45_tap.json` | — |
| Thư mục sản xuất | `02_SAN_XUAT/TamLyHocToiPham/` = **135 thư mục** (Tap01–45 × VI/EN/JA) + 3 thư mục chuyên đề "Công Tắc Tắt Lương Tâm" (VI/EN/JA) | — |
| Bảng tổng hợp | `02_SAN_XUAT/TamLyHocToiPham/BANG_TONG_HOP_SAN_XUAT_45_TAP.md` (26/11 15:35) | — |

### IX.6. Tập 69 — hồ sơ vụ án mới (27/11/2026)

- **Tên:** *Hồ Sơ Đoàn Văn Sáng — VỎ BỌC CÔNG QUYỀN, HỘI NHÓM KÍN VÀ MƯỜI THÁNG SỐNG HAI MẶT TẠI LẠNG SƠN* (Việt Nam — huyện Hữu Lũng, tỉnh Lạng Sơn).
- **File:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap69/kichban_tap69.md` (52.806 byte · 376 dòng · tạo 27/11 08:05).
- **Đo:** **5 Hồi** · **40 lượt thoại** (HOST 16 · ĐIỀU TRA VIÊN 12 · CHUYÊN GIA TÂM LÝ 10 · NGƯỜI BÌNH THƯỜNG 2) · **234 câu** trong dấu nháy · thời lượng dự kiến **26–29 phút (~1.650 s)**.
- **Chủ đề tâm lý:** Hiệu ứng Hào quang (Halo Effect) · Cơ chế chia ngăn nhận thức (Compartmentalization) · Quỹ đạo leo thang ảo tưởng qua không gian mạng (Fantasy Escalation) · Sự phi nhân hóa (Dehumanization) · Nạn nhân học trong môi trường cô lập xã hội.
- **Chưa có:** `bg_jobs`, `Bang_Shot_Anh`, thư mục `02_SAN_XUAT/Ho_So_Toi_Pham/Tap69` (số thư mục 02_SAN_XUAT vẫn là 245, 01_KICH_BAN đã lên 246).

### IX.7. Việc cần quyết / ưu tiên tiếp theo (thứ tự đề xuất)

1. **Tập 42 — viết lại `bg_jobs_tap42.json`** theo mẫu Tập 49 (mục VI.7): mỗi câu một prompt riêng + mã câu thật + tên đúng quy ước `t42_aX_NN_…`; rồi **xoá 210 ảnh bộ mẫu chung** và sinh lại.  *(L4 — cần duyệt trước khi tốn credit)*
2. **Tập 44, 45 — sửa cổng H27:** M1 (mã câu sai) và M5 (câu chưa phủ) đều phải về 0 trước khi sinh ảnh.
3. **Tập 41 — soi mắt 100 % 157 ảnh** (chưa có QC) rồi mới dựng; cần soi kỹ các ảnh có biển/bảng/giấy.
4. **Tập 43 — sinh nốt 157 ảnh** bằng Cloudflare (prompt đã ĐẠT cổng H27).
5. **Vá `map_shot_anh.py`** để thẻ kết luôn có `template`/`segments` — hiện Tập 26+ sẽ bị trống thẻ kết (vá riêng cho Tập 25 đã ở `.work/_patch_endcard_t25.py`).
6. **Tập 25 EN** — theo dõi dựng xong, mux, đo LUFS/true peak, soi thẻ kết.
7. **Tập 64, 68** — mở rộng kịch bản (K1–K10, H23) rồi mới lập `bg_jobs`. *(Tập 66 đã hoàn tất 241 câu & 169 shot ngày 03/12/2026.)*
8. **Tập 69** — lập `bg_jobs` + `Bang_Shot_Anh` để vào dây chuyền.
9. **8 shot dài 30–34 s** ở Tập 27/29/36/37/47 — chờ có `timeline_s` đo thật rồi mới tách (mục VI.4).

### IX.8. Bảng tổng hợp kho ảnh sau đợt 26–27/11 (đo lại toàn bộ)

| Vùng | Số lượng | Ghi chú |
|---|---:|---|
| `assets/bg/` gốc — **theo tiền tố tập** | **4.389** | 27 tập đủ ảnh + Tập 43 (2) |
| `assets/bg/` gốc — **tên cũ không theo tập** | **233** | `bedroom_door.png`, `cage.png`, `deedee_room.png`… |
| **Tổng file ở gốc `assets/bg/`** | **4.622** | +369 so với 26/11 |
| `assets/bg/_raw/` | 590 file (280 PNG) | ảnh gốc Tập 01–09 chưa đổi tên |
| `assets/bg/outputs/` | 150 PNG | toàn `t15_*` |
| `assets/bg/_gemini_backup/` | 3 PNG | — |
| **Tổng toàn kho** | **5.365 file** | +369 so với 26/11 (4.996) |
| `provenance.json` | **7.078 bản ghi** | +369 so với 26/11 (6.709) |
| **Cần sinh thêm** | ~~4.463 ảnh / 29 tập~~ ⚠ số cũ 27/11 → **3.871 ảnh / 24 tập (đo 01/12, mục XIV)** | 42–63, 65, 67, 69 (31–41 đã đủ) |

---

## X. CẬP NHẬT 30/11/2026 — SINH ẢNH NỀN TẬP 33 & TẬP 34 (CLOUDFLARE FLUX)

### X.1. Kết quả

| Tập | Hồ sơ (theo kịch bản trên đĩa) | Câu | Shot = ảnh | Ảnh sinh | Cổng `map_shot_anh.py --check` | Shot dài nhất (ước) |
|---|---|---:|---:|---:|---|---:|
| 33 | Natascha Kampusch & Wolfgang Priklopil | 240 | 136 | **136/136**, 0 lỗi (13,7 phút) | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 25 s |
| 34 | Ted Kaczynski (Unabomber) | 210 | 148 | **148/148**, 0 lỗi (13,9 phút) | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 23 s |
| **Tổng** | | 450 | **284** | **284** | **ĐẠT** | — |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 33 34` · `@cf/black-forest-labs/flux-1-schnell`, steps=4, 2112×1188 PNG, hậu kỳ Deep Noir (H21). Log: `.work/_gen_cf_t3334.log`. Pool Cloudflare: 2 tài khoản hết quota (HTTP 429) giữa chừng, tự chuyển tài khoản, không ảnh nào lỗi.
- Trước khi sinh: `qc_bg_mapping.py 33` và `34` **ĐẠT** (M1 mã sai 0 · M5 câu chưa phủ 0 · M4 prompt riêng 100%). `scan_bg_content.py`: không từ V9 / không từ gợi chữ nghiêm trọng; 1 job nhắc "child/chain" (T34 `a2_03_child_silhouette_playground_fence`) là bóng người không mặt — giữ.
- H22 (≤ 30 s/shot): 0 vi phạm. Số shot > 15 s (ước): T33 = 77, T34 = 39 — **thời lượng thật phải kiểm lại khi có `timeline_s` (H14).**
- Provenance: gộp 284 dòng vào `provenance.json` → **7.711 dòng**. Lưu ý: shard T34 còn **145 dòng cũ** của bộ ảnh trước khi xáo tập (file không còn trên đĩa) cần dọn riêng.
- Kho ảnh sau lượt này: `assets/bg/` = **5.219 PNG** (4.986 file theo tiền tố tập).

### X.2. Đính chính (30/11/2026)
- **Lần sửa đầu trong ngày bị NHẦM BẢNG:** hai dòng "Andrea Yates / Heysel" ở mục III là của **Series 2 (45 tập chuyên đề, `TamLyHocToiPham`)** và **đúng** — đã **hoàn tác**. Tập 33/34 của **Series 1 (vụ án, `Ho_So_Toi_Pham`)** = Kampusch / Kaczynski, cũng đúng. Hai series trùng số tập nên dễ lẫn.
- Đã sửa ở bảng Series 1: Tập 33 ảnh 0→136, shot 245→136; Tập 34 câu 240→**210**, ảnh 0→148, shot 245→148.
- Đối chiếu toàn bộ 69 + 45 tập: xem `90_LUU_TRU/BaoCao_DoiChieu_DanhSachTap_20261130.md`.
- Bản sao trước khi sửa: `.work/_cu/BaoCao_ThongKe_68_truoc_t3334_20261130.md`.

### X.3. Việc còn lại
1. **QC hình ảnh 284 ảnh** (người dùng): chữ AI vẽ, mặt lộ nét, khớp lời. Ưu tiên ảnh có màn hình/giấy/biển/bảng tên: T33 `blank_craft_paper_school_desk`, `closed_case_folder_dark_desk`; T34 nhóm bưu kiện, bàn làm việc, văn bản. Ảnh hỏng ⇒ sinh lại **cùng tên**.
2. Xác nhận kịch bản chốt T33/T34 (X.2).

---

## XI. CẬP NHẬT 30/11/2026 (đợt 2) — ĐỐI CHIẾU DANH SÁCH TẬP & VIẾT LẠI `bg_jobs` TẬP 42 / 44 / 45

Chi tiết đối chiếu: `90_LUU_TRU/BaoCao_DoiChieu_DanhSachTap_20261130.md`. Nguồn danh sách tập: `01_KICH_BAN/Ho_So_Toi_Pham` (69 thư mục, đủ).

### XI.1. Bảng Series 1 (mục II) đã cập nhật hàng loạt
- **Cột Số câu** = đếm bằng `parse_kichban.py` trên bản kịch bản chuẩn của từng tập (file không hậu tố `_cu/_ban_goc/_truoc_review/_backup`, ngày mới nhất): sửa **21 tập** (31, 36, 38, 41, 42, 46, 48, 49, 51, 52, 55, 56, 57, 59, 60, 62, 63, 64, 65, 67, 68; Tập 34 đã sửa trước).
- **Cột Số shot** Tập 26–67 = số ảnh trong `shot_map` (bảng mapping H28) thay cho con số công thức 245. **Tập 64, 68** chưa có `shot_map` ⇒ giữ công thức *câu + 5* (57, 54).
- **Cột Số ảnh** = số job có file trong `assets/bg/`. Tập 31 (170/170), 32 (143/143), 33 (136/136), 34 (148/148) đủ; Tập 42 ghi 0: 210 file cũ (bộ mẫu chung) **đã xoá 30/11/2026 theo yêu cầu người dùng** (xem XI.3).
- Bản sao báo cáo trước khi sửa: `.work/_cu/BaoCao_ThongKe_68_truoc_capnhat_hangloat_20261130.md`.

### XI.2. `bg_jobs` viết lại đúng kịch bản (bản cũ lưu `.work/_cu/bg_jobs_old_20261130/`)

| Tập | Hồ sơ | Câu | Job = shot = ảnh cần sinh | Câu/job | Shot dài nhất (ước) | Cổng `qc_bg_mapping` | `map_shot_anh --check` (trừ "thiếu file") | `scan_bg_content` |
|---|---|---:|---:|---:|---:|---|---|---|
| 42 | Tsutomu Miyazaki | 215 | **151** | 1,42 | 22 s | **ĐẠT** (M1 0 · M5 0 · M4 151/151) | lỗi mapping 0 · lặp ảnh 0 · >30 s: 0 | 0 / 0 / 0 |
| 44 | Kipland Kinkel | 240 | **231** | 1,04 | 19 s | **ĐẠT** (M1 0 · M5 0 · M4 231/231) | lỗi mapping 0 · lặp ảnh 0 · >30 s: 0 | 0 / 0 / 0 |
| 45 | Lâm Quá Vân | 240 | **162** | 1,48 | 22 s | **ĐẠT** (M1 0 · M5 0 · M4 162/162) | lỗi mapping 0 · lặp ảnh 0 · >30 s: 0 | 0 / 0 / 0 |
| **Tổng** | | 695 | **544** ảnh cần sinh | | | | | |

- Mỗi câu thuộc đúng 1 job, các câu trong job liên tiếp (H27e). Câu thẻ `[NGHI]` (`T44 2.11#4`) gộp vào job liền trước.
- **Cảnh nhạy cảm đã dời ẩn dụ (H4/K4):** T42 (án mạng trẻ em: tro cốt/thi thể → hộp trơn, căn phòng trống, nến; cái chết người cha → dòng sông đêm, đèn lồng giấy); T44 (xả súng, giết cha mẹ, bom, dao → hành lang/căn tin vắng, kính vỡ, đồ vật trơn; không hình súng); T45 (giết người, bình formol, cưa, dây điện, treo cổ → taxi đỏ nhìn xa trong mưa, phòng trống, đồ vật trơn; không biển neon/chữ Hán).
- **Lưu ý Tập 44:** 231 ảnh (≈ 1 câu/ảnh) cao hơn mặt bằng 1,4–1,6 câu/ảnh của các tập khác — chọn mỗi câu một cảnh riêng để ảnh khớp lời; có thể gộp bớt nếu muốn giảm số ảnh.
- **Chưa kiểm bằng mắt** nội dung từng prompt ngoài tự rà của người viết (H27 yêu cầu rà tay: `py -3 .work/review_bg_ep.py XX`).

### XI.3. Việc còn lại
1. **Tập 42 — ĐÃ XOÁ 210 ảnh cũ (30/11/2026, theo yêu cầu người dùng):** 210 file `assets/bg/t42_a?_?_xx.png` thuộc bộ prompt mẫu chung (cảnh đền Artemis, phòng tin tức, hành lang trường… — **sai nội dung**, không liên quan Miyazaki) đã chuyển vào Thùng rác (khôi phục được nếu chưa dọn). Kiểm sau xoá: `assets/bg/t42_*` = **0 file**; `map_shot_anh --check 42`: 151 shot · 0 có file · lỗi mapping 0 (chỉ "ảnh thiếu file 151"). **Tập 42 = 0 có ảnh, người dùng sẽ tạo lại.** Provenance còn ~210 dòng của ảnh cũ chưa dọn (giữ làm hồ sơ).
2. Người dùng đánh giá prompt 3 tập theo **`90_LUU_TRU/BaoCao_DanhGia_Prompt_Tap42_44_45_20261130.md`** (544 mục: mã câu · lời đọc · cảnh · prompt; ghi quyết định theo mã ảnh) rồi quyết định **sinh ảnh** (544 ảnh Cloudflare ≈ 60 phút; tốn quota — L4).
3. Tập 02–04 và các tập có kịch bản nhiều bản: số câu đã theo bản chuẩn; cần người dùng xác nhận bản chốt nếu khác.
4. Các số tổng toàn cục "cần sinh 4.463 ảnh" ở mục V/VII/IX chưa tính lại — dùng số từ bảng mục II cột Số ảnh/Số shot.

### XI.4. Tập 37 — rà soát 122 ảnh & mở rộng lên 165 ảnh (30/11/2026, chưa sinh ảnh)
- Kết quả: **giữ 107 ảnh, loại 15 ảnh** (chuyển vào `.work/_cu/bg_old_20261130/t37_rejected/`), **thêm 43 job** ⇒ **165 job**; còn **58 ảnh cần sinh** (43 mới + 15 sinh lại cùng tên với prompt đã viết lại).
- Cổng: `qc_bg_mapping 37` ĐẠT (165/165, phủ 221/221 câu); `map_shot_anh --check 37`: lỗi mapping 0, ảnh lặp 0, chỉ thiếu 58 file; 0 shot > 30 s (trước đây 2); `scan_bg_content` 0/0/0.
- Chi tiết từng ảnh loại (lý do), 43 prompt mới, 15 prompt viết lại kèm lời đọc: `90_LUU_TRU/BaoCao_Tap37_RaSoatAnh_165_20261130.md`.

---

## XII. CẬP NHẬT 30/11/2026 (đợt 3) — SINH ẢNH NỀN TẬP 31 & TẬP 32 (CLOUDFLARE FLUX)

### XII.1. Kết quả

| Tập | Hồ sơ | Câu | Shot = ảnh | Ảnh sinh | Cổng `map_shot_anh.py --check` | Shot dài nhất (ước) |
|---|---|---:|---:|---:|---|---:|
| 31 | Đoàn Văn Sáng (Lạng Sơn) | **242** | **170** | **170/170**, 0 lỗi | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 26 s |
| 32 | Trương Tử Cường (Hồng Kông) | 240 | **143** | **143/143**, 0 lỗi | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 28 s |
| **Tổng** | | 482 | **313** | **313** | **ĐẠT (exit 0)** | — |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 31 32` · `@cf/black-forest-labs/flux-1-schnell`, steps=4, 2112×1188 PNG, hậu kỳ Deep Noir (H21/H25/H26).
- Pool Cloudflare 7 tài khoản, tự failover khi 429. Ngày 27/11 cả 7 tài khoản cạn quota giữa chừng (HTTP 429 code 4006 *"used up your daily free allocation of 10,000 neurons"*) ⇒ **dừng và báo người dùng, không chuyển sang Kaggle** (quy tắc 25/11: chỉ Cloudflare). Reset 00:00 UTC = **07:00 VN**.
- **27/11:** sinh được 159/165 ảnh T31 trước khi cạn quota. **28/11 (lịch 07:05):** +9 ảnh T31 (đủ 168/168) + 19 ảnh T32, tiến trình bị hệ thống ngắt. **30/11:** sinh nốt hết.
- H22 (≤ 30 s/shot): **0 vi phạm**. Số shot > 15 s (ước): T31 = 66, T32 = 90 — **thời lượng thật phải kiểm lại khi có `timeline_s` (H14).**
- Provenance: gộp 313 dòng (T31: 170 · T32: 143) ⇒ `provenance.json` **7.427 dòng** (sau đó cộng thêm từ T33/T34 của phiên khác ⇒ **7.711 dòng** lúc 10:30).

### XII.2. Tập 31 — kịch bản thay đổi, đã bổ sung ảnh cho 8 câu thoại mới

Kịch bản chốt `01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026.md` (cập nhật 27/11 22:22) có **242 câu**; element `2.05` dài **16 câu** thay vì 8. 8 câu mới nằm trong chuỗi "bốn tầng cơ chế" của đoạn nạn nhân học:

| Câu | Nội dung | Ảnh đã gán |
|---|---|---|
| #9–#10 | Hiệu ứng buồng vang của hội nhóm ẩn danh; ý nghĩ lệch lạc được cổ súy và bình thường hóa | `t31_a2_09_echo_chamber_dark_room` (đổi vai trò) |
| #11 | Hiện tượng khớp khóa bệnh lý giữa hai tâm trí lệch lạc | `t31_a2_10c_pathological_lock_and_key` |
| #12–#13 | Đa số dừng lại vì ranh giới đạo đức; chỉ một người đồng ý | `t31_a2_07b_rejected_messages_dark_screen` |
| #14 | Tự huyễn rằng mình chỉ đáp ứng yêu cầu có sẵn để triệt tiêu tội lỗi | **`t31_a2_10d_moral_neutralization_self_deception` (ảnh MỚI)** |
| #15–#16 | Sinh mạng bất khả xâm phạm, không thể thỏa thuận | **`t31_a2_10e_inviolable_life_no_bargain` (ảnh MỚI)** |

**Ba lỗi tìm được khi đọc kỹ và sửa ngay:**

1. **3 ảnh phiên trước thêm vào thiếu metadata** (`act`/`sentences`/`desc`): `a2_07b`, `a2_08b`, `a2_10c` chỉ có `name` + `prompt` ⇒ mapping không gắn được câu nào ⇒ báo "3 ảnh không shot nào dùng" và **8 câu mới bị dồn vào ảnh trước thành một shot dài 95 s**. Đã gán lại mã câu + mô tả.
2. **LẶP ẢNH (vi phạm H28):** `a2_10c` bị gán cho 2 shot rời nhau (2-049, 2-051) ⇒ đã gán lại theo đoạn câu liên tiếp: `a2_10c` = #11, `a2_07b` = #12–#13.
3. **Trùng tiền tố tên ảnh:** 2 job mới tạo tên `a2_11`/`a2_12` trùng với nhóm element 2.07 (`a2_11_calendar_pages…`, `a2_12_escalation_spiral_staircase`) ⇒ đổi thành `a2_10d` / `a2_10e` (tiếp nối `a2_10b`, `a2_10c` của cùng nhóm element 2.05) và đổi tên file + sửa shard provenance.

**Ngoài ra:** viết lại prompt `a2_07b` — bỏ "smartphone screens" (màn hình là cơ hội vẽ chữ, bài học T37–39) → hàng bóng người giơ tay từ chối, một bóng tách ra phía trước; **xoá file cũ và sinh lại cùng tên**. 2 ảnh mới viết prompt theo đúng chuẩn chống chữ (bề mặt trơn, không vật mang chữ).

**Rà phủ câu sau khi vá:** `242/242 câu có ảnh` · 0 job thiếu metadata · 0 câu bị nhiều ảnh · 0 job không gắc được câu nào.

### XII.3. Kho ảnh sau đợt này (đo lại 30/11/2026 10:30)

| Vùng | Số lượng | Ghi chú |
|---|---:|---|
| `assets/bg/` gốc | **4.995 file** | +373 so với đo 27/11 (4.622) |
| `assets/bg/_raw/` | 590 file | ảnh gốc Tập 01–09 chưa đổi tên |
| `assets/bg/outputs/` | 150 PNG | toàn `t15_*` |
| `assets/bg/_gemini_backup/` | 3 PNG | — |
| **Tổng toàn kho** | **5.738 file** | +373 so với 27/11 (5.365) |
| `provenance.json` | **7.711 dòng** | +633 so với 27/11 (7.078) |
| **Tập đủ ảnh (tên chuẩn)** | ⚠ *số cũ 30/11* — **30/69 tập** | T10–T34, T36, T38–T41. **Đo 01/12: Tập 31–41 đủ (11/11); xem XIV** |
| **Còn thiếu (tên chuẩn)** | ⚠ *số cũ 30/11* — **4.479 ảnh / 34 tập** | trong đó 400 ảnh của T02–T06/T08/T09 là ảnh cũ tên không chuẩn ⇒ ~~thực cần sinh mới 4.079 ảnh / 27 tập~~. **Đo 01/12 cho Tập 31–69: 3.871 ảnh / 24 tập (mục XIV)** |

### XII.4. Ghi chú vận hành

- **Backup trong `.work/_cu/` bị dọn mất** trong đêm 27/11 (chỉ còn 2 file) ⇒ 2 file backup `bg_jobs_tap31/32_*_before_rewrite.json` không còn. Bản sao còn nằm trong script `.work/_rewrite_prompts_t31_32.py` (99 prompt đã viết lại) và `.work/_cu_20261130/` cho các lần vá 30/11. **Nên sao lưu ra thư mục riêng, không dồn tất cả vào `_cu/`.**
- **Đổi tên ảnh = phải sửa cả shard provenance** (`.work/_prov_shard_tXX.json`), nếu không sẽ còn dòng trỏ tới file không tồn tại.
- Media ảnh nền **không commit** git (L10).

## XIII. CẬP NHẬT 30/11/2026 (đợt 4) — TẬP 27 & TẬP 28 TĂNG LÊN 176 ẢNH (CLOUDFLARE FLUX)

### XIII.1. Kết quả

| Tập | Hồ sơ | Câu | Trước | Sau | Ảnh sinh mới | Cổng kiểm |
|---|---|---:|---:|---:|---:|---|
| **27** | Nguyễn Hải Dương — Thảm án Bình Phước | 240 | 152 job / 152 ảnh | **176 job / 176 ảnh** | **24** | `qc_bg_mapping 27` ĐẠT (M5 240/240) · `map_shot_anh --check 27` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file |
| **28** | Lê Văn Luyện — Thảm án tiệm vàng Ngọc Bích | 240 | 152 job / 152 ảnh | **176 job / 176 ảnh** | **24** | `qc_bg_mapping 28` ĐẠT (M5 240/240) · `map_shot_anh --check 28` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file |

- **Cách làm:** tách 24 shot dài có nội dung đổi ý giữa chừng; ảnh cũ giữ cho nửa hợp nhất, nửa còn lại có prompt mới (hậu tố `a`/`b`/`c` sau số thứ tự cũ, vd `t27_a1_06b_…`). Không đổi/xoá ảnh cũ nào. Cảnh mới dùng hình ẩn dụ đúng chỗ lời nói về bạo lực (H1/V9).
- **Shot dài nhất (ước):** 23 s ở cả hai tập; 0 shot > 30 s (H22). Tập 27: 52 shot > 15 s; Tập 28: 45 shot > 15 s.
- **Sinh ảnh:** Cloudflare Workers AI FLUX.1 schnell, 2112×1188, Deep Noir (H21); 24/24 + 24/24 thành công, 0 lỗi (2,0 phút và 2,5 phút). Pool tự chuyển từ account 7 → 1 → 2 → 3 → 4; cả 48 ảnh do account 4 sinh.
- **Backup:** `.work/_cu/bg_jobs_tap27_truoc_176_20261130.json`, `.work/_cu/bg_jobs_tap28_truoc_176_20261130.json`, `.work/_cu/provenance_truoc_t27_20261130.json`, `.work/_cu/provenance_truoc_t28_20261130.json`, `.work/_cu/BaoCao_ThongKe_68_truoc_t2728_20261130.md`. Nhật ký: `.work/_t27_patch_log.json`, `.work/_t28_patch_log.json`.
- **Provenance:** chỉ ghi 24 dòng/tập cho ảnh mới (script sinh ảnh còn tạo lại dòng cho ảnh có sẵn, đã lọc bỏ để không ghi đè hồ sơ gốc).
- **Chưa làm:** QC bằng mắt 24 ảnh mới mỗi tập (H2/H19/H26 — chữ AI vẽ, mặt lộ); chưa commit.
- **Lỗi có từ trước, chưa sửa:** một số mô tả ảnh cũ không khớp lời (T27: `a2_17`, `a3_12`, `a3_21`; T28: `a3_09`, `a3_12`).

### XIII.2. Kho ảnh sau đợt này (đo 30/11/2026)

| Vùng | Số lượng | Ghi chú |
|---|---:|---|
| `assets/bg/` gốc | **5.043 file** | +48 so với XII.3 (4.995) |
| `assets/bg/_raw/` + `outputs/` + `_gemini_backup/` | 590 + 150 + 3 | không đổi |
| **Tổng toàn kho** | **5.786 file** | +48 |
| `provenance.json` | **7.760 dòng** | +49 so với XII.3 (7.711): +48 ảnh mới, còn lại do các đợt sinh khác |
| **Tập đủ ảnh (tên chuẩn)** | ⚠ *số cũ* — **30/69 tập** | không đổi — T27, T28 vốn đã đủ, nay đủ ở mức 176 (xem XIV) |
| **Còn thiếu (tên chuẩn)** | ⚠ *số cũ* — **4.479 ảnh / 34 tập** | không đổi (đo lại bằng `bg_jobs` ↔ file: 8.739 job, 4.260 có file); thực cần sinh mới 4.079 ảnh / 27 tập |

### XIII.3. Việc còn lại

1. Người dùng QC mắt 24 ảnh mới của T27 và 24 ảnh của T28 (đưa mã ảnh hỏng để sinh lại cùng tên).
2. Sinh ảnh còn thiếu: T37 (58), T42 (151), T44 (231), T45 (162), T35 (150), T43 (157) và các tập 46–69 — tốn quota Cloudflare, cần lệnh người dùng (L4). Account 1, 2, 3, 7 hết quota, reset 07:00 giờ Việt Nam.
3. Hồ sơ T27/T28 sau khi tăng ảnh: dựng bảng shot bằng `map_shot_anh.py --shots XX` khi có timeline thật (H28).

### XIII.4. Bổ sung — Tập 33 tăng 136 → 152 ảnh (30/11/2026)

| Tập | Hồ sơ | Câu | Trước | Sau | Ảnh sinh mới | Cổng kiểm |
|---|---|---:|---:|---:|---:|---|
| **33** | Natascha Kampusch — 3.096 ngày dưới lòng đất | 240 | 136 job / 136 ảnh | **152 job / 152 ảnh** | **16** | `qc_bg_mapping 33` ĐẠT (M5 240/240) · `map_shot_anh --check 33` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file |

- Tách 16 shot dài (2–3 câu, ước 18–25 s); shot dài nhất sau tách ước 18 s, 0 shot > 30 s. Không vẽ nạn nhân hay trẻ em (H1/V9): cảnh mới dùng đồ vật và ánh sáng ẩn dụ.
- Sinh 16/16 thành công, 0 lỗi, 5,9 phút. Backup: `.work/_cu/bg_jobs_tap33_truoc_152_20261130.json`, `.work/_cu/provenance_truoc_t33_152_20261130.json`; nhật ký `.work/_t33_patch_log.json`. Provenance +16 dòng (tổng 7.776).
- Kho: `assets/bg/` gốc **5.059 file** (+16), tổng toàn kho **5.802 file**. Chưa QC mắt 16 ảnh mới; chưa commit.

### XIII.5. Bổ sung — Tập 35 sinh đủ 150 ảnh (30/11/2026)

| Tập | Hồ sơ | Câu | Trước | Sau | Ảnh sinh mới | Cổng kiểm |
|---|---|---:|---:|---:|---:|---|
| **35** | Vụ án Hello Kitty — Hồng Kông | 238 | 150 job / 0 ảnh | **150 job / 150 ảnh** | **150** | `qc_bg_mapping 35` ĐẠT (M5 238/238) · `map_shot_anh --check 35` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file |

- Bộ `bg_jobs_tap35.json` (150 job) đã đúng kịch bản, giữ nguyên; chỉ sửa 2 prompt bị `scan_bg_content` cờ: `a2_22` (bỏ "wound" → "a bruised ego", V9) và `a1_02` (bỏ "free of lettering" → "plain smooth glass and blank unmarked window frames", H26). Backup: `.work/_cu/bg_jobs_tap35_truoc_sinh_20261130.json`.
- Shot dài nhất ước 26 s, 0 shot > 30 s; 70 shot > 15 s. 8 job > 75 từ lời (≤ 26 s, trong ngưỡng H22).
- Sinh 150/150, 0 lỗi, 12,3 phút. **Quota:** account 4 và 5 hết giữa chừng (script tự chuyển); sau đợt này các account 1–5 và 7 đã hết, chỉ còn account 6 (chưa xác nhận), reset 07:00 giờ Việt Nam.
- Provenance +150 dòng (tổng 7.926); backup `.work/_cu/provenance_truoc_t35_20261130.json`. Chưa QC mắt 150 ảnh; chưa commit.
- Kho: `assets/bg/` gốc **5.209 file**, toàn kho **5.952 file**. Tập đủ ảnh **31/69**; còn thiếu **4.329 ảnh / 33 tập** (thực cần sinh mới 3.929 ảnh / 26 tập).

### XIII.6. Bổ sung — Tập 37 sinh đủ 165 ảnh (01/12/2026)

| Tập | Hồ sơ | Câu | Trước | Sau | Ảnh sinh | Cổng kiểm |
|---|---|---:|---:|---:|---:|---|
| **37** | Nguyễn Đức Anh — thảm án Bùi Chu, Đồng Nai | 221 | 165 job / 107 ảnh | **165 job / 165 ảnh** | **58** (43 mới + 15 sinh lại cùng tên) | `qc_bg_mapping 37` ĐẠT · `map_shot_anh --check 37` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file |

- Sinh 58/58 thành công, 0 lỗi, 4,5 phút (tổng 165/165 file hợp lệ). Pool tự chuyển qua account 7→1→2→3→4→5, phần còn lại do account 6 sinh; sau đợt này coi như pool gần cạn.
- Provenance: +43 dòng mới, ~15 cập nhật (ảnh sinh lại) ⇒ tổng 7.981; backup `.work/_cu/provenance_truoc_t37_sinh_20261201.json`.
- Kho: `assets/bg/` gốc **5.279 file** (+70 so với XIII.5: 58 của T37 và 12 file khác chưa xác định nguồn — có thể phiên khác sinh song song, chưa kiểm). Tập đủ ảnh **32/69**; còn thiếu **4.271 ảnh / 32 tập** (thực cần sinh mới 3.871 ảnh / 25 tập).
- Chưa QC mắt 58 ảnh mới (đặc biệt 15 ảnh sinh lại: chữ, mặt lộ, vật giống thòng lọng); chưa commit.

### XIII.7. Bổ sung — Tập 39 tăng 135 → 152 ảnh (01/12/2026)

| Tập | Hồ sơ | Câu | Trước | Sau | Ảnh sinh mới | Cổng kiểm |
|---|---|---:|---:|---:|---:|---|
| **39** | Lao Vinh Chi & Pháp Tử Anh — Trung Quốc | 240 | 135 job / 135 ảnh | **152 job / 152 ảnh** | **17** | `qc_bg_mapping 39` ĐẠT (M5 240/240) · `map_shot_anh --check 39` ĐẠT: 0 lỗi mapping, 0 ảnh lặp, 0 thiếu file · `scan_bg_content` 0/0/0 |

- Tách 17 shot dài nhất (đều 2 câu, ước 20–28 s); shot dài nhất sau tách ước 20 s, 0 shot > 30 s, 0 job > 75 từ lời. Không vẽ nạn nhân; cảnh mới dùng đồ vật và ánh sáng ẩn dụ.
- Sinh 17/17 thành công, 0 lỗi, 1,3 phút. Provenance +17 dòng (tổng 7.998); backup `.work/_cu/bg_jobs_tap39_truoc_152_20261201.json`, `.work/_cu/provenance_truoc_t39_152_20261201.json`; nhật ký `.work/_t39_patch_log.json`.
- Kho: `assets/bg/` gốc **5.296 file** (+17), toàn kho **6.039 file**. Số tập đủ ảnh và số ảnh thiếu toàn cục không đổi (T39 vốn đã đủ). Chưa QC mắt 17 ảnh mới; chưa commit.


---

## XIV. ĐO LẠI TOÀN BỘ TẬP 31–69 (01/12/2026; bảng & tổng cập nhật 02/12/2026) — SỐ HIỆN HÀNH

Phương pháp: đếm file `assets/bg/tNN_*.png` ↔ job `bg_jobs_tapNN.json` ↔ `shot_map_tapNN.json` ↔ số câu kịch bản (`parse_kichban`); chạy lại `qc_bg_mapping.py` (H27) và `map_shot_anh.py --check` (H28) cho 31–63, 65, 67, 69.

- **Ảnh cũ / không dùng nữa trên đĩa: 0.** Mọi ảnh `t31–t69` ở `assets/bg/` đều khớp 1 job hiện tại (0 ảnh thừa, 0 ảnh ở thư mục con). Ảnh T37 bị loại (15) nằm ở `.work/_cu/bg_old_20261130/`, không tính vào tập.
- **Cổng:** H27 ĐẠT 36/36 tập có job; H28 `--check` ĐẠT 31–41, các tập 42–69 chỉ trượt vì "thiếu file ảnh" (0 lỗi mapping).
- **Tổng (đo lại 04/12/2026 13:24):** 5.791 job · **5.045 ảnh có** · **746 ảnh cần sinh / 5 tập** (59, 60, 61, 67, 69) · **32/37 tập có job đã đủ ảnh** · Tập 66 có `bg_jobs` bản nháp (169 job, định dạng khác, chưa qua cổng, không tính vào số đo), Tập 68 chưa có `bg_jobs`.
- **Kho (đo 04/12 13:24):** `assets/bg/` gốc **5.555 file PNG** · `provenance.json` **8.219 dòng** (shard T42–49, T62–65 chưa gộp).
- **`provenance.json`: 7.998 → 6.722 dòng.** Đã tách **1.276 dòng "chết"** (file không còn trên đĩa, của ảnh cũ trước xáo/đã thay) của Tập 31, 32, 34, 35, 37, 38, 39, 40, 42 sang `.work/_cu/provenance_dong_chet_t31-42_20261201.json`; bản gốc nguyên vẹn: `.work/_cu/provenance_truoc_don_20261201.json`. Kiểm sau dọn: 0 dòng chết ở T31–42; 0 dòng bị nhân đôi CR (T19).
- **Bảng mapping:** sinh lại `Bang_Shot_Anh` + `shot_map` cho **Tập 33** (152/152), **37** (165/165), **39** (152/152) — tiêu đề cũ ghi 136/152, 107/165, 135/152. Bản cũ: `.work/_cu/bang_shot_truoc_20261201/`. `--check` cả ba ĐẠT.
- **Bảng cũ ở VI.6, IX.8, XII.3, XIII đã được đánh dấu "số cũ"**; bản sao báo cáo trước khi sửa: `.work/_cu/BaoCao_ThongKe_68_truoc_do_lai_20261201.md`.
- **Chưa kiểm:** nghĩa ảnh ↔ lời bằng mắt (cổng không đo). Rủi ro đã ghi: Tập 36 (prompt phủ định dài, 9 job có từ vũ khí/đạn), Tập 41 (bình tro, nghĩa địa), job >75 từ ở Tập 40/47/51/61.

| Tập | Câu | Job (= shot = ảnh cần) | Ảnh có | Còn thiếu | Trạng thái |
|:---:|---:|---:|---:|---:|:---|
| 31 | 242 | 170 | 170 | 0 | ✔ đủ ảnh |
| 32 | 240 | 143 | 143 | 0 | ✔ đủ ảnh |
| 33 | 240 | 152 | 152 | 0 | ✔ đủ ảnh |
| 34 | 210 | 148 | 148 | 0 | ✔ đủ ảnh |
| 35 | 238 | 150 | 150 | 0 | ✔ đủ ảnh |
| 36 | 237 | 157 | 157 | 0 | ✔ đủ ảnh |
| 37 | 221 | 165 | 165 | 0 | ✔ đủ ảnh |
| 38 | 218 | 188 | 188 | 0 | ✔ đủ ảnh |
| 39 | 240 | 152 | 152 | 0 | ✔ đủ ảnh |
| 40 | 238 | 154 | 154 | 0 | ✔ đủ ảnh |
| 41 | 227 | 157 | 157 | 0 | ✔ đủ ảnh |
| 42 | 215 | 151 | 151 | 0 | ✔ đủ ảnh |
| 43 | 240 | 159 | 159 | 0 | ✔ đủ ảnh |
| 44 | 240 | 231 | 231 | 0 | ✔ đủ ảnh |
| 45 | 240 | 162 | 162 | 0 | ✔ đủ ảnh |
| 46 | 241 | 151 | 151 | 0 | ✔ đủ ảnh |
| 47 | 240 | 152 | 152 | 0 | ✔ đủ ảnh |
| 48 | 240 | 135 | 135 | 0 | ✔ đủ ảnh |
| 49 | 243 | 190 | 190 | 0 | ✔ đủ ảnh |
| 50 | 240 | 190 | 190 | 0 | ✔ đủ ảnh |
| 51 | 240 | 133 | 133 | 0 | ✔ đủ ảnh |
| 52 | 221 | 153 | 153 | 0 | ✔ đủ ảnh |
| 53 | 242 | 145 | 145 | 0 | ✔ đủ ảnh |
| 54 | 240 | 158 | 158 | 0 | ✔ đủ ảnh |
| 55 | 242 | 193 | 193 | 0 | ✔ đủ ảnh |
| 56 | 221 | 116 | 116 | 0 | ✔ đủ ảnh |
| 57 | 227 | 150 | 150 | 0 | ✔ đủ ảnh |
| 58 | 240 | 150 | 150 | 0 | ✔ đủ ảnh |
| 59 | 216 | 138 | 0 | 138 | chưa sinh |
| 60 | 240 | 169 | 0 | 169 | chưa sinh |
| 61 | 240 | 149 | 0 | 149 | chưa sinh |
| 62 | 241 | 148 | 148 | 0 | ✔ đủ ảnh |
| 63 | 231 | 144 | 144 | 0 | ✔ đủ ảnh |
| 64 | 238 | 164 | 164 | 0 | ✔ đủ ảnh |
| 65 | 211 | 134 | 134 | 0 | ✔ đủ ảnh |
| 66 | 241 | 169 | 0 | 169 | chưa sinh (đã có `bg_jobs`, 03/12/2026) |
| 67 | 220 | 127 | 0 | 127 | chưa sinh |
| 68 | 49 | — | 0 | — | chưa có `bg_jobs` (chờ kịch bản mở rộng) |
| 69 | 240 | 163 | 0 | 163 | chưa sinh |

---

## XV. CẬP NHẬT 01–02/12/2026 — SINH ẢNH NỀN TẬP 42–46 (CLOUDFLARE FLUX)

### XV.1. Kết quả (hoàn tất 02/12/2026 ~10:00)

| Tập | Hồ sơ | Câu | Job = shot | Ảnh có file | Cổng `qc_bg_mapping` (trước sinh) | `map_shot_anh --check` (sau sinh) |
|---|---|---:|---:|---:|---|---|
| 42 | Tsutomu Miyazaki | 215 | 151 | **151/151** (0 lỗi, 11,5 phút · 01/12) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 43 | Suzane von Richthofen | 240 | 159 | **159/159** (0 lỗi, 12,3 phút · 01/12; 2 ảnh có sẵn) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 44 | Kip Kinkel | 240 | 231 | **231/231** (0 lỗi; 122 ảnh 01/12 + 109 ảnh 02/12) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 45 | Lâm Quá Vân | 240 | 162 | **162/162** (0 lỗi, 13,0 phút · 02/12) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 46 | Marc Dutroux | 241 | 151 | **151/151** (0 lỗi, 11,5 phút · 02/12) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| **Tổng** | | | **854** | **854/854** (852 mới sinh + 2 có sẵn) | | **5/5 ĐẠT** |

- Lệnh: lần 1 (01/12) `py -3 .work/gen_images_cf_tap3739.py 42 43 44 45 46` — dừng giữa Tập 44 vì cả 7 tài khoản 429; lần 2 (02/12) `py -3 .work/gen_images_cf_tap3739.py 44 45 46` — bỏ qua 122 ảnh có sẵn, sinh 422 ảnh (34,7 phút, **0 lỗi**, không hết quota). `flux-1-schnell`, steps=4, 2112×1188 PNG, Deep Noir (H21). Log: `.work/_gen_cf_t42_46.log` (bản lưu `.work/_cu/_gen_cf_t42_46_lan1_20261201.log`) và `.work/_gen_cf_t44_46.log`.
- **Quota:** sáng 02/12 chỉ còn tài khoản 4, 5, 6 dùng được (1, 2, 3, 7 vẫn 429); vẫn đủ cho 422 ảnh. Tiến trình TikTok Tập 09 (`_tk_gen_bg_t09_loop.py`) của phiên khác dùng chung pool — không can thiệp (T16).
- Trước khi sinh: `qc_bg_mapping.py 42–46` đều ĐẠT (M1 0 · M5 0 · M4 100 %). Chưa có kết quả `scan_bg_content` riêng cho Tập 43/46 trong phiên này.
- Provenance: shard `.work/_prov_shard_t42..46.json` đã ghi; **chưa gộp** vào `provenance.json`.
- **Chưa làm:** QC bằng mắt (H2/H19/H26) cho **854 ảnh** (chữ AI vẽ, mặt lộ nét, khớp lời); chưa commit (media không commit, L10). Chưa có audio/`timeline_s` nên chưa chạy `map_shot_anh.py --shots` (H28f).

### XV.2. Việc còn lại
1. Người dùng soi ảnh T42–46 (nên bằng montage `qc_montage.py --kind bg`); ảnh hỏng ⇒ báo mã, sinh lại **cùng tên**.
2. Gộp shard provenance vào `provenance.json`.
3. ~~Cập nhật tổng toàn cục~~ — **đã cập nhật mục XIV (02/12)**; mục V/VII/IX/VI.6/XII.3/XIII vẫn là số cũ, dùng mục XIV.

---

## XVI. CẬP NHẬT 02–03/12/2026 — SINH ẢNH NỀN TẬP 47, 48, 49 (CLOUDFLARE FLUX)

| Tập | Hồ sơ | Câu | Job = shot | Ảnh có file | Cổng `qc_bg_mapping` (trước sinh) | `map_shot_anh --check` |
|---|---|---:|---:|---:|---|---|
| 47 | Thùng Xi Măng Tân Trang | 240 | 152 | **152/152** (0 lỗi, 9,6 phút) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 48 | David Bain | 240 | 135 | **135/135** (0 lỗi, 10,0 phút) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |
| 49 | Charles Sobhraj | 243 | 190 | **190/190** (92 ảnh 02/12 + 98 ảnh 03/12, 0 lỗi) | ĐẠT | **ĐẠT** — lỗi mapping 0 · ảnh thiếu 0 |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 47 48 49` · `flux-1-schnell`, steps=4, 2112×1188, Deep Noir (H21). Log: `.work/_gen_cf_t47_49.log`. Tổng 26,9 phút, 1 lỗi = **dừng do hết quota** (cả pool HTTP 429); không chuyển sang Kaggle (quy tắc 25/11).
- Trước đó (10:35) chỉ tài khoản 1, 2, 3 còn quota. Pool dùng chung với tiến trình TikTok Tập 09 của phiên khác. Quota reset 07:00 giờ Việt Nam ngày 03/12.
- **03/12 10:25:** quota reset (tài khoản 4–7 dùng được) ⇒ chạy `py -3 .work/gen_images_cf_tap3739.py 49` theo lệnh người dùng: sinh 98 ảnh còn thiếu trong 6,5 phút, **0 lỗi** ⇒ **Tập 49 đủ 190/190, cổng ĐẠT**. Log: `.work/_gen_cf_t49b.log`.
- Provenance: shard `.work/_prov_shard_t47..49.json` ghi, **chưa gộp**. **Chưa làm:** QC mắt (H2/H19/H26) cho 379 ảnh; chưa commit (L10).
- **Việc còn lại:** soi ảnh T47–49 (H2/H19/H26); gộp shard provenance; chưa commit (L10).

## XVII. CẬP NHẬT 02/12/2026 (đợt 6) — SINH ẢNH NỀN TẬP 50–58 (KAGGLE FLUX)

> Người dùng yêu cầu dùng **Kaggle FLUX** (khác đợt Cloudflare). **QC ảnh do người dùng tự làm**; ảnh chỉ nhập `assets/bg/` sau khi người dùng xác nhận đạt.

### XVII.1. Kết quả
| Tập | Số job (= ảnh) | `qc_bg_mapping` trước sinh | Ảnh đã nhập | `map_shot_anh --check` | Prompt sửa tay |
|---|---:|---|---:|---|---|
| 50 | 190 | ĐẠT | **190** | ĐẠT | `a4_40` (bỏ "victims") |
| 51 | 133 | ĐẠT | **133** | ĐẠT | `a1_24` (bỏ "banner") |
| 52 | 153 | ĐẠT | **153** | ĐẠT | — |
| 53 | 145 | ĐẠT | **145** | ĐẠT | — |
| 54 | 158 | ĐẠT | **158** | ĐẠT | — |
| 55 | 193 | ĐẠT | **193** | ĐẠT | `a5_17` (bỏ "grave") |
| 56 | 116 | ĐẠT | **116** | ĐẠT | — |
| 57 | 150 | ĐẠT | **150** | ĐẠT | — |
| 58 | 150 | ĐẠT | **150** | ĐẠT | — |
| **Tổng** | **1.388** | | **1.388** | | 3 job |

- Ảnh đúng 2112×1188, 0 lỗi, 0 thiếu; `provenance.json` +1.388 dòng (tổng **8.170**). Backup job trước khi sửa: `.work/_cu/bg_jobs_tap{50,51,55}_*_pre_kaggle.json`.
- Rà nội dung: `scan_bg_content.py` — cờ còn lại là dương tính giả ("gravel/grave quiet/no victims"). Rà mẫu Hồi 3 mỗi tập bằng `review_bg_ep.py`; **chưa rà tay toàn bộ job**.

### XVII.2. Cách sinh
- `black-forest-labs/FLUX.2-klein-4B`, 5 steps, guidance 2.2, bfloat16, `enable_model_cpu_offload()`; 1056×592 → LANCZOS 2112×1188, dìm màu 35 %, tương phản +15 %, vignette, hạt phim (`QUY_TAC_TAO_ANH_KAGGLE_FLUX.md`). Prompt 4 tầng, mỗi ảnh bọc `try/except`.
- **9 kernel, mỗi tập 1 kernel** `chiduong2026/amber-eyes-flux2-t{50..58}-r1`, tối đa 2 kernel cùng lúc (tránh OOM -9, mục 5.1). Seed riêng `tập×10000+idx`.
- Công cụ: `.work/make_kaggle_flux_t50_55.py` (dựng notebook, nhận số tập) · `.work/watch_kaggle_flux_t50_55.py` · `.work/import_kaggle_flux.py` (nhập + provenance, không ghi đè).
- ⚠️ Notebook chứa HF token ⇒ `.work/_kaggle_push/` trong `.gitignore`, **CẤM commit**.

### XVII.3. Bài học vận hành
- **Watcher treo ~3,5 giờ (02/12 09:45→13:16)** vì lệnh `kaggle kernels output` không có timeout ⇒ Tập 58 push muộn, không ai phát hiện do không giám sát 30 phút/lần (**vi phạm L11**). Cách sửa: kiểm tay mỗi 30 phút, so kích thước `.zip.kaggle-partial`; watcher vẫn chưa có timeout cho từng lệnh.
- **Tải output Kaggle rất chậm:** ~150–170 kB/s, zip 557–759 MB/tập ⇒ ~1 giờ/tập. Tải bị cắt khi lệnh có timeout cứng ⇒ zip hỏng (`File is not a zip file`) ⇒ phải tải lại từ đầu; chạy nền không timeout, `zipfile.testzip()` trước khi giải nén.
- Tổng GPU ~20 giờ cho 1.388 ảnh (~75 s/ảnh, hạn mức tuần Kaggle ~30 giờ).

### XVII.4. Việc còn lại
Thumbnail 3 ngôn ngữ Tập 50–58 (chưa làm); dựng audio/video theo quy trình.

## XVIII. CẬP NHẬT 03/12/2026 (đợt 7) — SINH ẢNH NỀN TẬP 59–61 (KAGGLE FLUX)

> Cùng quy trình mục XVII. **QC ảnh do người dùng tự làm**; ảnh chỉ nhập `assets/bg/` sau khi người dùng xác nhận đạt.

| Tập | Job (= ảnh) | `qc_bg_mapping` trước sinh | Ảnh sinh xong | Vị trí | Trạng thái |
|---|---:|---|---:|---|---|
| 59 | 138 | ĐẠT | **138/138** (2112×1188) | `assets/bg/t59_*.png` | **QC đạt · ĐÃ NHẬP 05/12** · `--check` ĐẠT |
| 60 | 169 | ĐẠT | **169/169** (2112×1188) | `assets/bg/t60_*.png` | **QC đạt · ĐÃ NHẬP 05/12** · `--check` ĐẠT |
| 61 | 149 | ĐẠT | **149/149** (2112×1188) | `assets/bg/t61_*.png` | **QC đạt · ĐÃ NHẬP 05/12** · `--check` ĐẠT |

- Kernel `chiduong2026/amber-eyes-flux2-t{59,60}-r1`, push 10:25 03/12; Tập 59 xong 13:32, Tập 60 xong 13:42 (~3 giờ/kernel). Seed `tập×10000+idx` (590001…, 600001…).
- **Tập 61:** push lúc 13:32 và thử lại 13:59 đều báo `Maximum weekly GPU quota of 30.00 hours reached` (Tập 50–60 ≈ 30 giờ GPU/tuần). Chưa biết ngày reset (xem trang cài đặt Kaggle). Phương án: chờ reset rồi push `.work/_kaggle_push/t61` hoặc sinh bằng Cloudflare FLUX (khác model) — **chờ người dùng chọn**.
- Quét nội dung prompt Tập 59–61: cờ còn lại là ẩn dụ/tĩnh vật (wounded statue, body language, service pistols trên vải) — không sửa. Chưa rà tay toàn bộ job.
- **Watcher mới** (`.work/watch_kaggle_flux_t50_55.py`): mọi lệnh `kaggle` có timeout, tải output chạy nền, tự `testzip()` rồi giải nén — tránh lỗi treo 3,5 giờ ngày 02/12. Giám sát định kỳ ≤ 40 phút; không có lần treo nào lần này. Tải zip nhanh hơn trước (699–854 MB trong ~15 phút).
- **05/12/2026 — nhập Tập 59–60 (người dùng QC đạt):** `import_kaggle_flux.py 59` ⇒ nhập **138**, lỗi 0, thiếu 0/138; `… 60` ⇒ nhập **169**, lỗi 0, thiếu 0/169 (tổng **307 ảnh**, không ghi đè). `merge_prov_shards.py 59 60` ⇒ +307 dòng, `provenance.json` **9.336 dòng**. Cổng: `map_shot_anh --check` T59 **ĐẠT** (138 shot, lỗi mapping 0) · T60 **ĐẠT** (169 shot, 0) · `qc_bg_mapping` T59 **ĐẠT** (M5 0/216, prompt riêng 138/138) · T60 **ĐẠT** (M5 0/240, prompt riêng 169/169; M3 cảnh báo tên nhân vật có trong job — không phải lỗi). Kho `assets/bg/` hiện **6.676 file** ở gốc.
- **Tập 61 (05/12):** push `amber-eyes-flux2-t61-r1` 11:15, tải + `testzip` OK 14:52 (không treo). Người dùng QC đạt ⇒ `import_kaggle_flux.py 61` nhập **149**, lỗi 0, thiếu 0/149; `merge_prov_shards.py 61` +149 dòng, `provenance.json` **9.629 dòng**. Cổng: `map_shot_anh --check 61` **ĐẠT** (149 shot, lỗi mapping 0) · `qc_bg_mapping 61` **ĐẠT** (M5 0/240, prompt riêng 149/149; M3 chỉ cảnh báo tên riêng). Kho `assets/bg/` hiện **6.969 file** ở gốc. Tổng đợt Kaggle FLUX: Tập 50–61 = **1.388 + 307 + 149 = 1.844 ảnh**.
- **Việc còn lại (cập nhật):** thumbnail 3 ngôn ngữ Tập 50–58 (chưa làm, chờ người dùng); Tập 62–65 đã sinh bằng Cloudflare (mục XIX), Tập 67–69 mục XX. *Các số tổng ở mục I/V (7.120 ảnh, 48 tập đủ, 1.252 còn thiếu) chưa đo lại sau đợt 8–10 — cần đo lại bằng script.*

---

## XIX. CẬP NHẬT 04/12/2026 — SỬA `bg_jobs` TẬP 62 & 64, SINH ẢNH NỀN TẬP 62–65 (CLOUDFLARE FLUX)

### XIX.1. Kết quả (hoàn tất 13:24 ngày 04/12 — Tập 62–65 đủ ảnh, 4/4 cổng ĐẠT)

| Tập | Hồ sơ | Câu | Job = shot | Ảnh có file | Cổng `qc_bg_mapping` | Ghi chú |
|---|---|---:|---:|---:|---|---|
| 62 | Adrian Lim (Toa Payoh) | 241 | 148 | **148/148** | ĐẠT sau khi sửa (trước: TRƯỢT M1 31 mã sai · M5 34 câu chưa phủ) | `bg_jobs` viết lại phần lệch |
| 63 | Moses Sithole | 231 | 144 | **144/144** (0 lỗi, 6,9 phút) | ĐẠT | không sửa |
| 64 | Chu Khắc Hoa | 238 | 164 | **164/164** (117 ảnh lượt 1 + 47 ảnh lượt 2, 0 lỗi) | ĐẠT sau khi sửa (trước: TRƯỢT M1 160/160 mã sai · M5 238/238 chưa phủ) | `bg_jobs` viết lại toàn bộ cách gán câu · `map_shot_anh --check` ĐẠT |
| 65 | Juana Barraza | 211 | 134 | **134/134** (0 lỗi, 6,5 phút) | ĐẠT | không sửa |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 63 65` (log `.work/_gen_cf_t63_65.log`, 13,4 phút) và `py -3 .work/gen_images_cf_tap3739.py 62 64` (log `.work/_gen_cf_t62_64.log`). `flux-1-schnell`, steps=4, 2112×1188, Deep Noir (H21).
- **Hết quota rồi sinh nốt (04/12):** lượt 1 (`62 64`, 08:40) dừng ở Tập 64 ảnh 117/164 vì cả pool Cloudflare hết hạn mức. Lúc 13:14 chỉ còn **tài khoản 7** reset ⇒ lượt 2 `py -3 .work/gen_images_cf_tap3739.py 64` (theo lệnh người dùng) sinh nốt **47 ảnh trong 4,8 phút, 0 lỗi** ⇒ **Tập 64 đủ 164/164**, `map_shot_anh --check` ĐẠT. Log: `.work/_gen_cf_t64b.log` (lượt 1 lưu `.work/_cu/_gen_cf_t62_64_lan1_20261204.log`).

### XIX.2. Nguyên nhân hỏng và cách sửa (H27/H28)

- **Tập 62 — kịch bản chèn thêm câu.** Các đoạn lời kể N2/N1 (1.07#8–13, 1.08#6–12, 3.06#8–13, 4.02#9–15…) được chèn vào kịch bản sau khi viết `bg_jobs`, nên mã câu của các job phía sau trượt: 28 job trỏ mã không còn tồn tại (1.09#4–12, 1.10, 3.08#3–7, 3.09, 4.06, 4.07) và 34 câu không job nào phủ. **Mã còn tồn tại nhưng gắn nhầm nghĩa** (vd job "cánh cửa bật mở, ba bóng ngồi" gắn câu về sổ tay vật chứng) mà cổng M1 không bắt được ⇒ phải gióng lại theo nội dung. Kết quả: 152 → **148 job** (xoá 5 job thừa chưa có ảnh, thêm 1 job `a4_27_late_awakening_two_cells_contrast`, gióng lại mã cho 52 job ở Hồi 1, 3, 4). Công cụ: `.work/_fix_bg_t62.py`.
- **Tập 64 — job gán theo Hồi, không theo câu.** 160 job chỉ ghi `1.01`…`5.01` (32 job/Hồi, cặp "toàn cảnh/cận cảnh") trong khi kịch bản đã mở rộng lên 238 câu. Chia lại từng câu cho từng job theo nội dung: giữ **143** job cũ, xoá **17** job dư (chưa có ảnh), thêm **21** job mới cho các đoạn phân tích tâm lý/kết luận mà bộ cũ không có cảnh (vd `a1_34…a1_40` cho Hồi 1 phần kiêu ngạo, `a2_33…a2_40`, `a3_33…a3_35`, `a4_33`, `a4_34`) ⇒ **164 job**. Công cụ: `.work/_fix_bg_t64.py`.
- **Sao lưu:** `.work/_cu/bg_jobs_old_20261204/` (bản cũ T62, T64 và bản trước khi sửa V9).
- **Sửa nội dung prompt (V9/H26):** bỏ cụm "no gore" khỏi mọi prompt T62/T64 (đang nhắc từ khoá nhạy cảm) · 2 job vẽ súng `pistol_on_cobbles` ⇒ đổi thành `glove_on_cobbles` (chiếc găng tay da bị bỏ lại) · 2 job `muzzle_flash_alley` ⇒ luồng sáng hổ phách trên tường gạch · 2 job `wanted_poster_pillar` ⇒ vài tờ giấy trắng trơn dán trên cột. `scan_bg_content.py`: V9 = 0, gợi chữ = 0 cho cả hai tập.

### XIX.3. Hạn chế / chưa làm
- **Chưa rà tay từng prompt mới** (H27 yêu cầu `review_bg_ep.py`) và **chưa soi ảnh bằng mắt** (H2/H19/H26). Cổng không đo nghĩa ảnh ↔ lời.
- Một số job T64 được ghép "gần nghĩa" từ bộ cảnh cũ (vd Hồi 5: cảnh ngân hàng/camera cho từng ý nguyên tắc) — nếu lệch lời thì đổi prompt, giữ tên, sinh lại cùng tên.
- Job > 75 từ lời: T62 = 8, T64 = 12 (shot dài nhất ước 29 s, 0 shot > 30 s).
- Provenance: shard `.work/_prov_shard_t62..65.json` chưa gộp vào `provenance.json`; chưa commit (L10).
- Tập 66, 68 vẫn chưa có `bg_jobs`; Tập 69 chưa sinh.

---

## XX. CẬP NHẬT 05/12/2026 — SINH ẢNH NỀN TẬP 66, 67, 68, 69 (CLOUDFLARE FLUX)

### XX.1. Kết quả (đủ ảnh, 4/4 cổng `map_shot_anh --check` ĐẠT)

| Tập | Hồ sơ | Câu | Job = shot | Ảnh có file | Lỗi sinh | Cổng H28 | Ghi chú |
|---|---|---:|---:|---:|---:|---|---|
| 66 | Mona Fandey | 241 | 172 | **172/172** | 0 | ĐẠT | `bg_jobs` viết lại (nháp cũ hỏng) |
| 67 | Cedric Maake | 220 | 127 | **127/127** | 0 | ĐẠT | `bg_jobs` có sẵn, đã ĐẠT M1–M5 từ trước |
| 68 | Chu Khải Lượng | 243 mã (parser) | 170 | **170/170** | 0 | ĐẠT | `bg_jobs` tạo mới |
| 69 | Chris Watts | 240 | 163 | **163/163** | 0 | ĐẠT | `bg_jobs` có sẵn, đã ĐẠT M1–M5 từ trước |

- **Tổng 632 ảnh**, cả 632 file PNG mở được (0 file hỏng). `flux-1-schnell`, steps=4, 2112×1188, Deep Noir (H21), lệnh `py -3 .work/gen_images_cf_tap3739.py XX` (ghim tài khoản bằng `AE_CF_SLOT`). Log: `.work/_gen_cf_t66.log`, `_t66b.log`, `_t67.log`, `_t68.log`, `_t68b.log`, `_t69.log`.
- **Quota:** lượt đầu T66 dừng ở 90/172 và T68 ở 123/170 vì các tài khoản ghim (6,0,1,2) hết hạn mức; chạy nốt bằng tài khoản 3,4,5 (T68: 47 ảnh/2,9 phút · T66: 82 ảnh/5,0 phút, 0 lỗi).
- **Provenance:** gộp 632 dòng (`merge_prov_shards.py 66 67 68 69` — script mặc định chỉ gộp 37–39, phải truyền số tập) ⇒ `provenance.json` 8.397 → **9.029 dòng**. Sao lưu: `.work/_cu/provenance_truoc_gop_t66-69_20261205.json`.

### XX.2. Việc đã làm cho T66 và T68 (H27/H28)

- **T66:** bản nháp `bg_jobs` định dạng khác (`shot/image/sentence_ids`), prompt là câu tiếng Việt cắt cụt + mẫu chung, tên ảnh sai (`t66_a1_01_m_i_g`) ⇒ viết lại **172 job phủ 241/241 câu** (69 job 2 câu, 103 job 1 câu). Cổng: `qc_bg_mapping` ĐẠT (M4 172/172) · `scan_bg_content` 0 job >75 từ, 0 V9, 0 từ gợi chữ. Sao lưu nháp: `.work/_cu/bg_jobs_tap66_nhap_truoc_viet_lai_20261205.json`.
- **T68:** chưa có `bg_jobs`; `Bang_Shot_Anh_Tap68.md` cũ (160 shot) đánh số câu 1..241 lệch parser (243 mã) và chỉ lặp một cảnh với hậu tố "angle 1/2/3/4" ⇒ tạo **170 job phủ 243/243 câu**. Cổng: `qc_bg_mapping` ĐẠT (M4 170/170) · `scan_bg_content` sạch. Sao lưu bảng cũ: `.work/_cu/Bang_Shot_Anh_Tap68_cu_20261205.md`.
- Cả hai: bảng mới `Bang_Shot_Anh_Tap66/68.md` + `.work/shot_map_tap66/68.json` do `map_shot_anh.py` sinh.

### XX.3. Hạn chế / việc còn lại
- **Chưa soi mắt ảnh (H2/H19/H26)** cho cả 4 tập và **chưa chạy `review_bg_ep.py`** cho T66, T68. Cổng không đo nghĩa ảnh ↔ lời.
- **T66, T68: prompt do gộp câu** — job gộp chỉ giữ cảnh của câu đầu ⇒ có thể lệch lời (vd T66 `a1_06` dùng bậc thềm tòa án cho câu về Pahang 7/1993). Nhiều prompt ngắn được nối cụm không khí xoay vòng 8 mẫu (T68: 115 prompt) — phần cảnh chính vẫn khác nhau nhưng gần "mẫu chung" (H27).
- **H10 (shot 3–15 s):** ước T68 có 57/170 shot >15 s, T66 63/172 shot >15 s (0 shot >30 s). Đo lại trên timeline thật sau khi có audio.
- Chưa chạy `qc_bg_usage.py`; chưa gán ảnh thẻ kết riêng (`--endcard`, H22) cho 4 tập.
- Chưa commit (L10: ảnh bị `.gitignore` loại; chỉ commit tài liệu + code + config).
- Ảnh lỗi/lệch phát hiện khi soi: đổi prompt giữ nguyên tên rồi sinh lại cùng tên (dời ảnh cũ vào `.work/_cu/`).

