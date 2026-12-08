# BÁO CÁO THỐNG KÊ CHI TIẾT SERIES “BẢY TÂM LÝ VÀ HÀNH VI”

> **Thời điểm đo:** 06/07/2026  
> **Phạm vi:** `01_KICH_BAN/BayTamLyVaHanhVi/` — 14 chuyên đề chính, Tap01–Tap140.  
> **Phương pháp:** chạy parser chuẩn `.work/parse_kichban.py`; chỉ tính phần tử `LOI`, không tính cue `BGM`/`SFX`.  
> **Ngoài phạm vi:** `TinNong_JensenHuang` nằm cùng cấp nhưng không thuộc chuỗi 140 tập.

---

## I. TỔNG QUAN HỆ THỐNG

| Chỉ số | Số đo hiện hành | Ghi chú |
|---|---:|---|
| Số chuyên đề chính | **14** | ChuyenDe00–ChuyenDe13 |
| Số tập kịch bản | **140/140** | Tap01–Tap140, không thiếu tập |
| File kịch bản | **140/140** | Mỗi tập có `kichban_tapXX.md` |
| File review | **140/140** | Mỗi tập có `REVIEW_kichban_tapXX.md` |
| Phần tử thoại `LOI` | **4.160** | Một phần tử có thể chứa nhiều câu |
| Tổng câu thoại parse được | **34.090 câu** | Nguồn đo chính của báo cáo |
| Tổng số từ trong lời thoại | **923.455 từ** | Theo bộ đếm `words` của parser |
| Trung bình mỗi tập | **243,5 câu · 6.596 từ** | Trung bình toàn series |
| Tập ngắn nhất | **Tập 15 — 220 câu** | PHỦ NHẬN NẠN NHÂN (DENIAL OF THE VICTIM) — "HỌ ĐÁNG BỊ NHƯ VẬY" |
| Tập dài nhất | **Tập 54 — 293 câu** | NGHỆ THUẬT ĐIỀU TRA NGẦM VÀ CHIẾN DỊCH "MR. BIG" (THE "MR. BIG" STING O… |
| Tập đạt/vượt 240 câu | **96/140 (68,6%)** | Ngưỡng mục tiêu biên tập ~240 câu |
| Tập từ 220–239 câu | **44/140 (31,4%)** | Đạt ngưỡng tối thiểu cứng 220 câu |
| Tập dưới 220 câu | **0/140 (0,0%)** | Không có |
| Tập vượt 280 câu | **2/140** | Tập 54 (293), Tập 83 (290) |

**Kết luận nhanh:** 140/140 kịch bản đều parse được; không thiếu file kịch bản hay file review. **140/140 tập hiện đạt tối thiểu 220 câu** sau đợt nâng cấp Tập 04, 14, 18 và 19 ngày 06/07/2026; trong đó **96/140 tập đạt hoặc vượt 240 câu**. Trung bình toàn series là 243,5 câu/tập.

### I.1. Cập nhật đợt bổ sung internet ngày 06/07/2026

| Tập | Trước nâng cấp | Sau nâng cấp | Nội dung bổ sung chính |
|---:|---:|---:|---|
| Tập 04 | 208 câu | **240 câu** | Shipman Inquiry, sai sót điều tra 1998, di chúc Kathleen Grundy, hồ sơ chuyển vùng Michael Swango |
| Tập 14 | 217 câu | **240 câu** | Bản án Breitwieser, thiệt hại văn hóa, hồ sơ Albert Gonzalez và thiệt hại dữ liệu thẻ |
| Tập 18 | 216 câu | **240 câu** | Nguyên tắc Nuremberg, giới hạn biện hộ mệnh lệnh cấp trên, hồ sơ Eichmann/Calley |
| Tập 19 | 211 câu | **242 câu** | Carl Panzram Papers, giới hạn lời tự thuật, hồ sơ pháp lý Charles Sobhraj |

Các nguồn đối chiếu và ghi chú chỉnh sửa dữ kiện đã được ghi trong phụ lục cập nhật của bốn file `REVIEW_kichban_tap04/14/18/19.md`. Bản sao lưu trước khi sửa nằm tại `.work/_cu/btlhvh_tap04_14_18_19_20260706/`.

---

## II. TRẠNG THÁI CẤU TRÚC VÀ SẢN XUẤT

| Hạng mục | Trạng thái đo được | Đánh giá |
|---|---|---|
| Cây thư mục kịch bản | 14 chuyên đề × 10 tập | **Đạt cấu trúc** |
| Định dạng parse | 140/140 parse thành công | **Đạt kỹ thuật** |
| File review | 140/140 có file | **Đủ file**, nhưng mức cập nhật nguồn chưa đồng đều |
| Sản xuất video Tap01–Tap140 | Chưa thấy `02_SAN_XUAT/BayTamLyVaHanhVi/TapXX` cho 140 tập | **Chưa vào sản xuất** |
| Bảng shot / `bg_jobs` / ảnh nền | Chưa thấy job ảnh nền hoặc bảng shot chuẩn cho series 140 tập | **Chưa khởi tạo** |
| Thư mục sản xuất cùng tên | `02_SAN_XUAT/BayTamLyVaHanhVi/` hiện chỉ có TikTok/TinNong_JensenHuang | Không liên quan 140 tập chính |
| Chuyên đề 13 | Tập 131–140 đã nâng cấp ngày 06/07/2026; review có nguồn đối chiếu | **Mới nhất/chất lượng tốt hơn** |

**Lưu ý:** báo cáo này là thống kê và trạng thái kỹ thuật, không thay thế nghiệm thu nội dung. Trước khi sản xuất video, từng tập vẫn phải qua cổng duyệt dữ kiện K1/K2, V9, K10/A2c và người dùng duyệt theo quy trình dự án.

---

## III. THỐNG KÊ THEO CHUYÊN ĐỀ

| Chuyên đề | Tập | Câu thoại | Từ | TB câu/tập | Min–Max | ≥240 | <220 |
|---|:---:|---:|---:|---:|---:|---:|---:|
| Chuyên đề 00 — Bẫy Hào Quang & Ảo Tưởng Thủ Ác | 01–10 | **2.391** | 72.831 | 239,1 | 227–251 | 7/10 | 0/10 |
| Chuyên đề 01 — Tự Bào Chữa & Cắt Đứt Đạo Đức | 11–20 | **2.347** | 81.604 | 234,7 | 220–242 | 6/10 | 0/10 |
| Chuyên đề 02 — Bộ Ba Bóng Tối & Phổ Thái Nhân Cách | 21–30 | **2.446** | 74.694 | 244,6 | 235–252 | 8/10 | 0/10 |
| Chuyên đề 03 — Quỹ Đạo Leo Thang & Điểm Gãy Tâm Lý | 31–40 | **2.492** | 69.513 | 249,2 | 243–258 | 10/10 | 0/10 |
| Chuyên đề 04 — Thao Túng & Kiểm Soát Tâm Lý | 41–50 | **2.389** | 74.623 | 238,9 | 229–253 | 3/10 | 0/10 |
| Chuyên đề 05 — Đấu Trí & Phòng Thẩm Vấn | 51–60 | **2.511** | 72.722 | 251,1 | 231–293 | 8/10 | 0/10 |
| Chuyên đề 06 — Tâm Lý Học Hiện Trường & Hành Vi Pháp Y | 61–70 | **2.513** | 71.349 | 251,3 | 241–270 | 10/10 | 0/10 |
| Chuyên đề 07 — Tâm Lý Học Đám Đông & Điểm Mù Xã Hội | 71–80 | **2.386** | 68.318 | 238,6 | 233–249 | 4/10 | 0/10 |
| Chuyên đề 08 — Nạn Nhân Học & Cẩm Nang Sinh Tồn | 81–90 | **2.632** | 62.744 | 263,2 | 250–290 | 10/10 | 0/10 |
| Chuyên đề 09 — Trí Nhớ, Nhân Chứng & Án Oan | 91–100 | **2.391** | 56.864 | 239,1 | 226–249 | 4/10 | 0/10 |
| Chuyên đề 10 — Tâm Thần Học Pháp Y & Ranh Giới Bệnh Lý | 101–110 | **2.459** | 64.053 | 245,9 | 232–256 | 9/10 | 0/10 |
| Chuyên đề 11 — Sinh Học Thần Kinh & Tâm Lý Học Phát Triển | 111–120 | **2.401** | 60.352 | 240,1 | 235–244 | 6/10 | 0/10 |
| Chuyên đề 12 — Tâm Lý Đồng Phạm, Cộng Hưởng Điên Loạn & Nhà Tù | 121–130 | **2.428** | 45.970 | 242,8 | 240–247 | 10/10 | 0/10 |
| Chuyên đề 13 — Kỹ Nghệ Xã Hội & Tâm Lý Tội Phạm Kỷ Nguyên Số | 131–140 | **2.304** | 47.818 | 230,4 | 225–244 | 1/10 | 0/10 |
| **TOÀN SERIES** | **01–140** | **34.090** | **923.455** | **243,5** | **220–293** | **96/140** | **0/140** |

### III.1. Phân bố vai toàn series

| Vai | Số câu | Tỷ trọng |
|---|---:|---:|
| Host (Cú) | **9.194** | 27,0% |
| Điều tra viên (Sói) | **9.162** | 26,9% |
| Chuyên gia tâm lý (Cáo) | **9.738** | 28,6% |
| Người bình thường N1/N2 | **5.996** | 17,6% |

Nhận xét: chuyên gia tâm lý chiếm tỷ trọng lớn nhất, phù hợp định vị phân tích khoa học của series. Host ít hơn vì chủ yếu mở/dẫn/kết. N1/N2 được gộp trong vai `N` vì cả hai đều dùng nhãn `NGƯỜI BÌNH THƯỜNG`.

### III.2. Điểm mất cân bằng cần lưu ý

- **Tập dưới 220 câu:** không có.
- **Tập vượt 280 câu:** Tập 54 (293 câu), Tập 83 (290 câu).
- **Hồi có dưới 20 câu:** 15 vị trí hồi — Tập 114/Hồi 4: 16 câu; Tập 115/Hồi 4: 17 câu; Tập 116/Hồi 3: 19 câu; Tập 116/Hồi 4: 19 câu; Tập 117/Hồi 3: 17 câu; Tập 117/Hồi 4: 16 câu; Tập 118/Hồi 3: 18 câu; Tập 118/Hồi 4: 11 câu; Tập 119/Hồi 3: 19 câu; Tập 120/Hồi 3: 13 câu; Tập 126/Hồi 3: 17 câu; Tập 128/Hồi 3: 18 câu; Tập 128/Hồi 4: 13 câu; Tập 130/Hồi 4: 17 câu; Tập 135/Hồi 2: 16 câu.
- Mất cân bằng hồi là vấn đề **nhịp biên tập**, không phải lỗi parse; không nên chỉ nhìn tổng câu để kết luận kịch bản đã tối ưu.

---

## IV. BẢNG CHI TIẾT 140 TẬP

> Cột **5 hồi** là số câu parse được ở Hồi 1/2/3/4/5. Trạng thái: **≥240** = đạt mục tiêu ~240; **220–239** = đạt tối thiểu cứng; **<220** = cần bổ sung nếu áp dụng chuẩn mới.

### Chuyên đề 00 — Bẫy Hào Quang & Ảo Tưởng Thủ Ác

> Tổng chuyên đề: **2.391 câu · 72.831 từ**; trung bình **239,1 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **01** | MẶT NẠ CÔNG SỞ — KHI KẺ SĂN MỒI MANG ÁO SƠ MI TRẮNG | Đại án gian lận tài chính HealthSouth và cựu Tổng giám đốc Richard Scrushy (thổi phồng hai phẩy bảy tỷ đô la lợi nhuận khống,… | **242** | 6.392 | 46/48/54/41/53 | Đạt mục tiêu |
| **02** | BẪY TÌNH TRÍ THỨC — ẢO ẢNH HOÀN HẢO TRÊN MẠNG HẸN HÒ | Đại án lừa đảo tình ái xuyên quốc gia của Shimon Hayut (bí danh Simon Leviev, tức "Kẻ lừa đảo Tinder" - The Tinder Swindler)… | **251** | 6.939 | 51/52/53/41/54 | Đạt mục tiêu |
| **03** | NGƯỜI HÀNG XÓM TỬ TẾ — BÓNG TỐI SAU HÀNG RÀO TRẮNG | Hồ sơ tội phạm John Wayne Gacy tại Norwood Park, ngoại ô Chicago, bang Illinois (đội lốt nhà thầu xây dựng PDM Contractors, đ… | **227** | 6.303 | 49/49/45/34/50 | Đạt tối thiểu |
| **04** | CHIẾC ÁO BLOUSE ĐEN — HÀO QUANG THỂ CHẾ VÀ QUYỀN LỰC CỦA SỰ TÔN KÍNH | Bác sĩ gia đình Harold Shipman tại thị trấn Hyde, Greater Manchester, nước Anh (bác sĩ uy tín bậc nhất vùng, kẻ đã lạm dụng c… | **240** | 6.816 | 46/50/37/61/46 | Đạt mục tiêu |
| **05** | VŨ KHÍ LÒNG TRẮC ẨN — CẠM BẪY CỦA SỰ YẾU THẾ GIẢ LẬP | Thủ đoạn của Ted Bundy tại Công viên Tiểu bang Lake Sammamish, Washington (chiến thuật giả gãy tay đeo đai vải, chống nạng tậ… | **243** | 6.590 | 46/49/55/37/56 | Đạt mục tiêu |
| **06** | BẪY "NGƯỜI NHÀ" — ẢO TƯỞNG AN TOÀN DƯỚI MÁI ẤM GIA ĐÌNH | Đại án Josef Fritzl tại Amstetten, nước Áo (người cha gia trưởng mẫu mực giam cầm con gái ruột Elisabeth suốt hai mươi tư năm… | **227** | 5.965 | 48/54/44/30/51 | Đạt tối thiểu |
| **07** | THẦN TƯỢNG TỰ TÂM — CHIẾC ÁO TU VÀ VỎ BỌC TỪ THIỆN XÃ HỘI | Đại án Jimmy Savile tại Vương quốc Anh (ngôi sao truyền hình BBC, nhà từ thiện gây quỹ hơn bốn mươi triệu bảng Anh, hiệp sĩ H… | **232** | 7.326 | 42/55/50/32/53 | Đạt tối thiểu |
| **08** | CHUYÊN GIA TÀI CHÍNH "TRIỆU ĐÔ" — ẢO ẢNH CỦA SỰ THỊNH VƯỢNG VÀ MÔ HÌNH LỪA ĐẢO TƯ BẢN | Đại án mô hình Ponzi thế kỷ của Bernard "Bernie" Madoff tại Phố Wall (Cựu Chủ tịch sàn giao dịch chứng khoán NASDAQ, nhà tài… | **244** | 8.896 | 44/55/50/45/50 | Đạt mục tiêu |
| **09** | HUẤN LUYỆN VIÊN TẬN TỤY — QUYỀN LỰC ĐẰNG SAU ÁNH HÀO QUANG THỂ THAO VÀ SỰ BẢO KÊ CỦA THỂ CHẾ | Đại án bác sĩ thể thao Larry Nassar tại Đội tuyển Thể dục dụng cụ Quốc gia Hoa Kỳ và Đại học Bang Michigan (người thầy y tế t… | **242** | 8.685 | 55/50/50/34/53 | Đạt mục tiêu |
| **10** | VỎ BỌC CỦA NGƯỜI BẢO VỆ — ẢO TƯỞNG AN TOÀN MẶC ĐỊNH THEO CHỨC TRÁCH VÀ KẺ THỦ ÁC MANG PHÙ HIỆU… | Đại án Wayne Couzens tại London, Vương quốc Anh (Sĩ quan cảnh sát phục vụ thuộc Bộ Tư lệnh Bảo vệ Nghị viện và Ngoại giao PaD… | **243** | 8.919 | 46/57/50/32/58 | Đạt mục tiêu |

### Chuyên đề 01 — Tự Bào Chữa & Cắt Đứt Đạo Đức

> Tổng chuyên đề: **2.347 câu · 81.604 từ**; trung bình **234,7 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **11** | SỰ CHIA NGĂN TÂM LÝ (COMPARTMENTALIZATION) — HAI CON NGƯỜI DƯỚI MỘT MÁI NHÀ | Đại án Dennis Lynn Rader — "Sát nhân BTK" (Bind, Torture, Kill) tại Wichita, Kansas, Hoa Kỳ (Chủ tịch Hội đồng Nhà thờ Christ… | **241** | 8.513 | 48/51/52/38/52 | Đạt mục tiêu |
| **12** | PHI NHÂN HÓA NẠN NHÂN (DEHUMANIZATION) — KHI CON NGƯỜI BỊ BIẾN THÀNH ĐỒ VẬT | Đại án Jeffrey Dahmer — "Kẻ ăn thịt người vùng Milwaukee" (The Milwaukee Cannibal) tại Wisconsin, Hoa Kỳ (kẻ sát nhân hàng lo… | **240** | 8.983 | 53/50/49/31/57 | Đạt mục tiêu |
| **13** | ĐỔ LỖI CHO NẠN NHÂN (ATTRIBUTION OF BLAME) — CHIẾC MẶT NẠ CỦA KẺ PHÁN XÉT TỰ PHONG | Đại án Peter William Sutcliffe — "Kẻ đồ tể vùng Yorkshire" (The Yorkshire Ripper) tại Anh (sát hại mười ba phụ nữ và tấn công… | **240** | 9.207 | 56/47/55/29/53 | Đạt mục tiêu |
| **14** | PHỦ NHẬN THIỆT HẠI (DENIAL OF INJURY) — "CÓ AI CHẾT ĐÂU MÀ LO" | Đại án siêu trộm tranh Stephane Breitwieser tại châu Âu (kẻ đã đột nhập gần hai trăm bảo tàng và phòng trưng bày nghệ thuật k… | **240** | 8.831 | 48/45/45/52/50 | Đạt mục tiêu |
| **15** | PHỦ NHẬN NẠN NHÂN (DENIAL OF THE VICTIM) — "HỌ ĐÁNG BỊ NHƯ VẬY" | Đại án thảm sát tại Đảo Utøya và Tòa nhà chính phủ Oslo của Anders Behring Breivik (Na Uy, ngày 22 tháng 7 năm 2011). Kẻ thủ… | **220** | 7.797 | 36/44/45/36/59 | Đạt tối thiểu |
| **16** | LÊN ÁN NGƯỜI LÊN ÁN (CONDEMNATION OF THE CONDEMNERS) — "CHÍNH CÁC NGƯỜI MỚI LÀ KẺ ĐẠO ĐỨC GIẢ" | Đại án Unabomber của Theodore "Ted" Kaczynski (Hoa Kỳ, giai đoạn 1978–1995). Cựu giáo sư toán học thiên tài tốt nghiệp Đại họ… | **225** | 7.612 | 42/41/45/35/62 | Đạt tối thiểu |
| **17** | KÊU GỌI LÒNG TRUNG THÀNH CAO CẢ (APPEAL TO HIGHER LOYALTIES) — "TÔI LÀM VÌ TỔ CHỨC" | Đại án Cuồng giáo Manson Family của Charles Manson (Hoa Kỳ, tháng 8 năm 1969). Những người trẻ tuổi có học thức, xuất thân gi… | **236** | 8.101 | 43/47/52/33/61 | Đạt tối thiểu |
| **18** | DỊCH CHUYỂN TRÁCH NHIỆM (DISPLACEMENT OF RESPONSIBILITY) — "TÔI CHỈ LÀM THEO MỆNH LỆNH" | Đại án Adolf Eichmann — Trung tá SS Đức Quốc Xã, kiến trúc sư trưởng phụ trách hậu cần cho "Giải pháp Cuối cùng" (The Final S… | **240** | 7.744 | 42/42/47/54/55 | Đạt mục tiêu |
| **19** | SO SÁNH CÓ LỢI (ADVANTAGEOUS COMPARISON) — "NGOÀI KIA CÒN ĐẦY KẺ TỒN TẠI TỆ HƠN TÔI" | Đại án Carl Panzram (Hoa Kỳ, giai đoạn 1915–1929). Một trong những kẻ giết người hàng loạt tàn bạo, thù ghét đồng loại nhất l… | **242** | 7.807 | 38/42/41/55/66 | Đạt mục tiêu |
| **20** | XÓA BỎ DẤU VẾT NGÔN TỪ (EUPHEMISTIC LABELING) | Chiến dịch Action T4 (Đức Quốc Xã) & Vụ bê bối thẩm vấn nâng cao tại Nhà tù Abu Ghraib (Mỹ/Iraq) | **223** | 7.009 | 29/37/39/46/72 | Đạt tối thiểu |

### Chuyên đề 02 — Bộ Ba Bóng Tối & Phổ Thái Nhân Cách

> Tổng chuyên đề: **2.446 câu · 74.694 từ**; trung bình **244,6 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **21** | THÁI NHÂN CÁCH NGUYÊN PHÁT VS. THỨ PHÁT (PRIMARY VS. SECONDARY PSYCHOPATHY) | Ted Bundy (Thái nhân cách nguyên phát / Primary Psychopath) & Aileen Wuornos (Thái nhân cách thứ phát / Secondary Psychopath) | **251** | 7.712 | 34/58/49/52/58 | Đạt mục tiêu |
| **22** | ÁI KỶ ÁC TÍNH (MALIGNANT NARCISSISM) | John Dupont (Tỷ phú sát hại đô vật Olympic Dave Schultz) & Diane Downs (Kẻ bắn con ruột vì người tình) | **245** | 7.752 | 32/51/52/47/63 | Đạt mục tiêu |
| **23** | ÁI KỶ DẠNG ẨN (COVERT / VULNERABLE NARCISSISM) | Jodi Arias (Án mạng Travis Alexander 2008) & George Sodini (Xả súng phòng tập gym Collier 2009) | **248** | 7.617 | 34/62/45/44/63 | Đạt mục tiêu |
| **24** | THUẬT THAO TÚNG MACHIAVELLI (MACHIAVELLIANISM) | Lou Pearlman (Đại án Ponzi ban nhạc Boyband nước Mỹ) & Pam Hupp (Bậc thầy thao túng vụ án Betsy Faria) | **245** | 7.780 | 34/54/53/44/60 | Đạt mục tiêu |
| **25** | KẺ ÁC DÂM ĐỜI THƯỜNG (EVERYDAY SADISM) | Shanda Sharer (Vụ án bạo lực học đường kinh hoàng Indiana 1992 - Melinda Loveless & Laurie Tackett) & Kenneth Law (Kẻ gieo rắ… | **243** | 7.053 | 58/57/52/38/38 | Đạt mục tiêu |
| **26** | ÁM ẢNH SỞ HỮU & GẮN BÓ LO ÂU CỰC ĐOAN (ANXIOUS-PREOCCUPIED ATTACHMENT) | Travis Alexander & Jodi Arias (Án mạng tình ái Arizona 2008) & Jennifer San Marco (Vụ xả súng bưu điện Goleta California 2006) | **252** | 7.430 | 47/47/67/47/44 | Đạt mục tiêu |
| **27** | THƯỚC ĐO PCL-R CỦA ROBERT HARE (HARE PSYCHOPATHY CHECKLIST) | Gary Ridgway (Sát nhân sông Green - Green River Killer) & Paul Bernardo (Kẻ hiếp dâm Scarborough & Sát nhân Ken and Barbie Ca… | **247** | 7.298 | 49/66/52/38/42 | Đạt mục tiêu |
| **28** | KẺ THÁI NHÂN CÁCH THÀNH ĐẠT (SUCCESSFUL PSYCHOPATH) | Jeffrey Skilling (Đại án sụp đổ tập đoàn năng lượng Enron) & Bernie Madoff (Đại án lừa đảo Ponzi 65 tỷ đô la Phố Wall) | **243** | 7.802 | 45/49/56/47/46 | Đạt mục tiêu |
| **29** | TRẺ EM CÓ ĐẶC ĐIỂM LẠNH LÙNG VÔ CẢM (CALLOUS-UNEMOTIONAL TRAITS) | James Bulger (Vụ án chấn động nước Anh 1993 - Jon Venables & Robert Thompson) & Mary Bell (Sát thủ nhí 11 tuổi nước Anh 1968) | **237** | 7.313 | 63/46/42/41/45 | Đạt tối thiểu |
| **30** | RỐI LOẠN NHÂN CÁCH HOANG TƯỞNG (PARANOID PERSONALITY DISORDER - PPD) | Richard Trenton Chase (Ác quỷ vùng Sacramento - The Vampire of Sacramento) & Howard Unruh (Cuộc tàn sát đầu tiên của nước Mỹ… | **235** | 6.937 | 43/43/62/43/44 | Đạt tối thiểu |

### Chuyên đề 03 — Quỹ Đạo Leo Thang & Điểm Gãy Tâm Lý

> Tổng chuyên đề: **2.492 câu · 69.513 từ**; trung bình **249,2 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **31** | ẢO TƯỞNG THỐNG TRỊ BAN ĐẦU (FANTASY ESCALATION) | Dennis Rader (Sát nhân BTK - Bind, Torture, Kill) & Robert Berdella (Kẻ đồ tể thành phố Kansas) | **254** | 7.573 | 57/74/43/44/36 | Đạt mục tiêu |
| **32** | NGƯỠNG DUNG NẠP KÍCH THÍCH (TOLERANCE THRESHOLD) | Jeffrey Dahmer (Kẻ ăn thịt người vùng Milwaukee) & Andrei Chikatilo (Đồ tể vùng Rostov) | **251** | 6.807 | 57/63/44/43/44 | Đạt mục tiêu |
| **33** | KHOẢNG LẶNG NGUỘI (COOLING-OFF PERIOD) — NHỊP THỞ CỦA QUÁI VẬT VÀ KHOẢNG TRỐNG SAU CƠN KHOÁI LẠC | HỒ SƠ RANDY KRAFT — BẢNG ĐIỂM TỬ THẦN VÀ CUỘC SỐNG HAI MẶT HOÀN HẢO | **243** | 6.772 | 52/75/49/31/36 | Đạt mục tiêu |
| **34** | ĐIỂM GÃY TÂM LÝ (PSYCHOLOGICAL BREAKING POINT / STRESSOR) — GIỌT NƯỚC TRÀN LY KÍCH HOẠT CƠN CUỒ… | HỒ SƠ GEORGE HENNARD — THẢM KỊCH NHÀ HÀNG LUBY'S VÀ CƠN CUỒNG PHỘNG CỦA KẺ BẤT MÃN | **250** | 6.722 | 60/76/40/33/41 | Đạt mục tiêu |
| **35** | HIỆU ỨNG TUYẾT LỞ TÂM LÝ (AVALANCHE EFFECT) — KHI SỰ HOẢNG LOẠN PHÁ VỠ MỌI TOAN TÍNH | HỒ SƠ ARTHUR SHAWCROSS — CƠN CUỐNG CUỒNG CỦA SÁT NHÂN SÔNG GENESEE | **247** | 6.793 | 57/64/57/32/37 | Đạt mục tiêu |
| **36** | NHU CẦU TỰ THÚ NGẦM & TÍN HIỆU KÊU CỨU VÔ THỨC (UNCONSCIOUS CRY FOR HELP) — NỖI ÁM ẢNH BỊ BẮT V… | HỒ SƠ WILLIAM HEIRENS — LỜI CẦU CỨU BẰNG SON MÔI TRÊN TƯỜNG PHÒNG TỬ THẦN | **258** | 6.888 | 68/57/56/30/47 | Đạt mục tiêu |
| **37** | SỰ SUY THOÁI HÀNH VI (BEHAVIORAL DETERIORATION) — KHI CỖ MÁY SĂN MỒI BẮT ĐẦU RỆU RÃ | HỒ SƠ TED BUNDY — SỰ SỤP ĐỔ CỦA "KẺ SĂN MỒI HOÀN HẢO" TẠI KÝ TÚC XÁ CHI OMEGA | **247** | 6.664 | 62/62/50/27/46 | Đạt mục tiêu |
| **38** | CƠN SAY QUYỀN LỰC & SỰ THAO TÚNG TRUYỀN THÔNG (MEGALOMANIA & MEDIA PLAYING) — TRÒ CHƠI BÓNG MA… | HỒ SƠ ZODIAC KILLER — BÓNG MA MẬT MÃ VÀ TRÒ CHƠI THỐNG TRỊ BÁO CHÍ VÙNG VỊNH | **250** | 7.106 | 60/65/39/36/50 | Đạt mục tiêu |
| **39** | ẢO TƯỞNG BẤT KHẢ CHIẾN BẠI (INVINCIBILITY ILLUSION) — CẠM BẪY KIÊU NGẠO CỦA KẺ SÁT NHÂN | HỒ SƠ RODNEY ALCALA — "KẺ SÁT NHÂN GAMESHOW HẸN HÒ" VÀ NỤ CƯỜI TRƠ TRẼN TRÊN TRUYỀN HÌNH QUỐC GIA | **247** | 7.302 | 60/58/42/45/42 | Đạt mục tiêu |
| **40** | ĐIỂM TẬN CÙNG CỦA SỰ HỦY DIỆT (THE ENDGAME) | *Vụ án 1:* Edmund Kemper (The Co-ed Killer) — Kẻ sát nhân cao 2m06 với chỉ số IQ 145, kẻ đã tự tay kết thúc chuỗi tội ác bằng… | **245** | 6.886 | 44/72/51/32/46 | Đạt mục tiêu |

### Chuyên đề 04 — Thao Túng & Kiểm Soát Tâm Lý

> Tổng chuyên đề: **2.389 câu · 74.623 từ**; trung bình **238,9 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **41** | BẢN ĐỒ KIỂM SOÁT CƯỠNG CHẾ (COERCIVE CONTROL) | *Vụ án 1:* Hồ sơ Alex Skeel & Jordan Worth (Vương quốc Anh, 2018) — Vụ án mang tính bước ngoặt lịch sử tư pháp Anh Quốc về bạ… | **250** | 7.711 | 43/45/47/74/41 | Đạt mục tiêu |
| **42** | KHÍ ĐỘC THAO TÚNG (GASLIGHTING CẤP ĐỘ HÌNH SỰ) | *Vụ án 1:* Hồ sơ Robert Durst & Kathleen McCormack Durst (New York, 1982) — Người thừa kế tập đoàn bất động sản hàng tỷ đô la… | **253** | 7.352 | 40/50/52/71/40 | Đạt mục tiêu |
| **43** | PHÂN ĐỊNH HỘI CHỨNG STOCKHOLM & LIÊN KẾT TỔN THƯƠNG (TRAUMA BONDING) | *Vụ án 1:* Vụ cướp Ngân hàng Kreditbanken tại Quảng trường Norrmalmstorg, Stockholm, Thụy Điển (1973) — Nguồn gốc lịch sử của… | **246** | 7.409 | 38/54/49/64/41 | Đạt mục tiêu |
| **44** | CHU KỲ LẠM DỤNG (IDEALIZE – DEVALUE – DISCARD) | *Vụ án 1:* Hồ sơ Scott Peterson & Laci Peterson (Modesto, California, 2002) — Chu kỳ kinh điển của một kẻ ái kỷ hoàn hảo: Từ… | **237** | 7.091 | 45/38/51/58/45 | Đạt tối thiểu |
| **45** | TÂM LÝ HỌC TÀ ĐẠO & GIÁO CHỦ ĐỘC ĐOÁN (CULT PSYCHOLOGY) | *Vụ án 1:* Jim Jones & Giáo phái Đền thờ Dân tộc (Peoples Temple - Jonestown, Guyana, 1978) — Thảm kịch kinh hoàng cướp đi si… | **237** | 7.858 | 33/52/40/67/45 | Đạt tối thiểu |
| **46** | BẪY TỐNG TIỀN CẢM XÚC (EMOTIONAL BLACKMAIL - F.O.G: FEAR, OBLIGATION, GUILT) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Gypsy Rose Blanchard & Dee Dee Blanchard (Munchausen syndrome by proxy dẫn đến sát… | **236** | 7.475 | 31/55/49/58/43 | Đạt tối thiểu |
| **47** | KỸ THUẬT "NÉM ĐÁ GIẤU TAY" (DARVO: DENY, ATTACK, REVERSE VICTIM AND OFFENDER) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Jodi Arias sát hại Travis Alexander (2008 tại Arizona - Điển hình DARVO trước tòa… | **236** | 7.250 | 35/49/45/65/42 | Đạt tối thiểu |
| **48** | CHIẾN LƯỢC CÔ LẬP NẠN NHÂN (SOCIAL ISOLATION TACTICS) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Gia đình Turpin (Giam cầm và xích 13 đứa con ruột tại Perris, California năm 2018… | **235** | 7.316 | 39/56/48/51/41 | Đạt tối thiểu |
| **49** | BẠO HÀNH KINH TẾ & KIỂM SOÁT VI MÔ (ECONOMIC ABUSE & FINANCIAL COERCION) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án John List (Sát hại cả gia đình 5 người tại New Jersey năm 1971 vì khủng hoảng tài… | **229** | 7.437 | 37/49/46/55/42 | Đạt tối thiểu |
| **50** | THAO TÚNG TRẺ EM LÀM VŨ KHÍ CHỐNG BẠN ĐỜI (PARENTAL ALIENATION SYNDROME) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Josh Powell & Susan Powell (Sự biến mất của Susan năm 2009 tại Utah và vụ thảm sát… | **230** | 7.724 | 34/52/43/56/45 | Đạt tối thiểu |

### Chuyên đề 05 — Đấu Trí & Phòng Thẩm Vấn

> Tổng chuyên đề: **2.511 câu · 72.722 từ**; trung bình **251,1 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **51** | KỸ THUẬT THẨM VẤN REID VS. PEACE (THE REID TECHNIQUE VS. PEACE MODEL) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Central Park Five (Năm thiếu niên vô tội bị ép cung nhận tội oan năm 1989 tại New… | **259** | 7.996 | 39/48/67/60/45 | Đạt mục tiêu |
| **52** | NGÔN NGỮ CƠ THỂ & KỸ THUẬT SỬ DỤNG BẰNG CHỨNG CHIẾN LƯỢC (DECEPTION DETECTION & SUE TECHNIQUE) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Chris Watts sát hại vợ con năm 2018 tại Colorado (Hành vi rò rỉ vi mô và màn diễn… | **251** | 7.796 | 34/49/61/69/38 | Đạt mục tiêu |
| **53** | CẠM BẪY LỜI THÚ TỘI GIẢ (THE PSYCHOLOGY OF FALSE CONFESSIONS) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Henry Lee Lucas (Sát nhân hàng loạt tự nhận gây ra hơn 600 vụ giết người trên khắp… | **249** | 7.680 | 45/45/61/60/38 | Đạt mục tiêu |
| **54** | NGHỆ THUẬT ĐIỀU TRA NGẦM VÀ CHIẾN DỊCH "MR. BIG" (THE "MR. BIG" STING OPERATION) | *Hồ sơ vụ án thực tế đối chiếu (K1): Chiến dịch trinh sát hoàng gia Canada RCMP phá vụ án mạng gia đình Atif Rafay & Sebastia… | **293** | 7.337 | 53/37/66/101/36 | Đạt mục tiêu |
| **55** | TRÒ CHƠI CỦA SỰ IM LẶNG & QUYỀN BẤT KHẢ XÂM PHẠM (THE GAME OF SILENCE & THE MIRANDA DOCTRINE) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án lịch sử Ernesto Miranda năm 1966 (Sự ra đời của Lời Cảnh Báo Miranda - Miranda War… | **242** | 6.809 | 47/37/59/60/39 | Đạt mục tiêu |
| **56** | ĐỌC VỊ LỜI KHAI BẰNG PHÂN TÍCH NỘI DUNG TIÊU CHUẨN (STATEMENT VALIDITY ANALYSIS & CBCA) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Casey Anthony năm 2008 tại Florida (Cái chết của bé Caylee Anthony và mạng lưới dố… | **257** | 7.589 | 44/40/52/83/38 | Đạt mục tiêu |
| **57** | KỸ THUẬT KỂ NGƯỢC DÒNG THỜI GIAN (REVERSE-ORDER RECALL & COGNITIVE INTERVIEWING) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Jodi Arias năm 2008 tại Arizona (Sát hại Travis Alexander; kịch bản tự vệ và hai k… | **243** | 6.862 | 43/39/51/72/38 | Đạt mục tiêu |
| **58** | CHIẾN THUẬT "GIẢM NHẸ TÍNH ĐẠO ĐỨC" TRONG THẨM VẤN (THE ART OF MORAL MINIMIZATION & THE RUSSELL… | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Đại tá Không quân Hoàng gia Canada Russell Williams năm 2010 (Viên chỉ huy căn cứ… | **231** | 6.526 | 51/54/39/50/37 | Đạt tối thiểu |
| **59** | THẨM VẤN VỊ THÀNH NIÊN & ĐỐI TƯỢNG DỄ TỔN THƯƠNG (INTERROGATING JUVENILES & VULNERABLE SUSPECTS) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Brendan Dassey năm 2006 tại Wisconsin (Bộ phim tài liệu "Making a Murderer" chấn đ… | **239** | 7.001 | 48/49/45/61/36 | Đạt tối thiểu |
| **60** | PHÁ VỠ BẰNG CHỨNG NGOẠI PHẠM HOÀN HẢO (ALIBI ASSESSMENT & THE WOODCHIPPER CASE) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án phi công Richard Crafts năm 1986 tại Newtown, Connecticut ("Vụ án máy băm gỗ" - Th… | **247** | 7.126 | 42/45/49/74/37 | Đạt mục tiêu |

### Chuyên đề 06 — Tâm Lý Học Hiện Trường & Hành Vi Pháp Y

> Tổng chuyên đề: **2.513 câu · 71.349 từ**; trung bình **251,3 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **61** | HIỆN TRƯỜNG CÓ TỔ CHỨC VS. VÔ TỔ CHỨC (ORGANIZED VS. DISORGANIZED CRIME SCENES) | *Hồ sơ vụ án thực tế đối chiếu (K1): Vụ án Ted Bundy thập niên 1970 (Điển hình của hiện trường có tổ chức - Organized: Tiếp c… | **267** | 7.579 | 61/47/46/76/37 | Đạt mục tiêu |
| **62** | DẤU ẤN TÂM LÝ (SIGNATURE) VS. THỦ ĐOẠN GÂY ÁN (MODUS OPERANDI) | Jack the Ripper (London 1888) & Gary Ridgway "Green River Killer" (Washington State, 1980s–1990s) | **270** | 7.298 | 48/44/55/60/63 | Đạt mục tiêu |
| **63** | KỸ THUẬT DÀN DỰNG HIỆN TRƯỜNG GIẢ (CRIME SCENE STAGING) | Scott Peterson (Modesto, California 2002) & Diane Downs (Springfield, Oregon 1983) | **255** | 7.135 | 46/47/44/52/66 | Đạt mục tiêu |
| **64** | ĐỊNH VỊ KHÔNG GIAN TỘI PHẠM (GEOGRAPHIC PROFILING) | Peter Sutcliffe "Yorkshire Ripper" (Anh Quốc 1975–1980) & Derrick Todd Lee "Baton Rouge Serial Killer" (Louisiana, Mỹ 1998–20… | **253** | 7.046 | 51/44/48/45/65 | Đạt mục tiêu |
| **65** | NGÂN HÀNG DỮ LIỆU HÀNH VI VI-CAP & PHÂN TÍCH MỐI LIÊN HỆ CHUỖI (VI-CAP & LINKAGE ANALYSIS) | Samuel Little (Kẻ sát nhân liên hoàn nguy hiểm nhất lịch sử Mỹ) & Arthur Shawcross "The Genesee River Killer" | **249** | 7.090 | 45/48/40/44/72 | Đạt mục tiêu |
| **66** | TÂM LÝ HỌC VẬT LƯU NIỆM & CHIẾN TÍCH TỘI ÁC (SOUVENIRS & TROPHIES) | Jeffrey Dahmer (Milwaukee, Wisconsin 1978–1991) & Dennis Rader "BTK" (Wichita, Kansas 1974–1991) | **243** | 7.017 | 49/45/40/45/64 | Đạt mục tiêu |
| **67** | HIỆN TRƯỜNG BẠO LỰC THỪA THÃI (OVERKILL & DEPERSONALIZATION) | Edmund Kemper "Co-ed Killer" (Santa Cruz, California 1972–1973) & Vụ Án Mạng Gia Đình Borden (Fall River, Massachusetts 1892) | **242** | 6.781 | 50/43/44/45/60 | Đạt mục tiêu |
| **68** | TÂM LÝ KẺ PHÓNG HỎA CÓ HỆ THỐNG (SERIAL ARSON PROFILING) | John Leonard Orr "The Pillowcase Pyro" (Đội trưởng cứu hỏa Glendale, California 1984–1991) & Peter Dinsdale "Bruce George Pet… | **245** | 7.064 | 47/41/38/51/68 | Đạt mục tiêu |
| **69** | PHÂN TÍCH DẤU VẾT NGÔN NGỮ HÌNH SỰ (FORENSIC LINGUISTICS) | Đại án Unabomber Ted Kaczynski & Tuyên ngôn "Industrial Society and Its Future" (1978–1995); Chuyên gia ngôn ngữ pháp y FBI J… | **241** | 6.989 | 49/48/40/45/59 | Đạt mục tiêu |
| **70** | SỰ TIẾN HÓA CỦA HỒ SƠ TÂM LÝ HỌC HIỆN ĐẠI (EVOLUTION OF BEHAVIORAL PROFILING) | John E. Douglas, Robert K. Ressler & Tiến sĩ Ann Wolbert Burgess; Hành trình hình thành Đơn vị Khoa học Hành vi FBI (BSU Quan… | **248** | 7.350 | 50/46/45/36/71 | Đạt mục tiêu |

### Chuyên đề 07 — Tâm Lý Học Đám Đông & Điểm Mù Xã Hội

> Tổng chuyên đề: **2.386 câu · 68.318 từ**; trung bình **238,6 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **71** | HIỆU ỨNG NGƯỜI ĐỨNG XEM & SỰ THẬT VỤ KITTY GENOVESE | Vụ án Kitty Genovese (Queens, New York, 13/03/1964); Thủ phạm Winston Moseley; Nghiên cứu kinh điển của John Darley & Bibb La… | **241** | 6.511 | 45/41/40/72/43 | Đạt mục tiêu |
| **72** | TÒA ÁN MẠNG & PHI CÁ NHÂN HÓA (ONLINE DEINDIVIDUATION) | Đại án Bạo lực Mạng Megan Meier (Missouri, 2006) & Vụ án Truy lùng Đánh bom Boston Marathon trên Reddit (2013); Thí nghiệm Ph… | **241** | 6.997 | 51/38/32/74/46 | Đạt mục tiêu |
| **73** | ÁM ẢNH HOẢNG LOẠN ĐẠO ĐỨC (MORAL PANIC) | Đại án Oan sai Trường Mầm non McMartin (Manhattan Beach, California 1983–1990) & Vụ án Ba thiếu niên West Memphis Three (Arka… | **238** | 7.393 | 44/38/38/75/43 | Đạt tối thiểu |
| **74** | HIỆU ỨNG BẮT CHƯỚC TỘI ÁC (COPYCAT CRIME) VÀ HIỆU ỨNG WERTHER — TỪ THẢM HỌA TYLENOL ĐẾN BÓNG MA… | THẢM HỌA TYLENOL CHICAGO 1982 — KHI VIÊN THUỐC CỨU NGƯỜI BIẾN THÀNH ÁC MỘNG BẮT CHƯỚC | **233** | 7.138 | 46/43/32/70/42 | Đạt tối thiểu |
| **75** | SỰ TẦM THƯỜNG CỦA CÁI ÁC (BANALITY OF EVIL) VÀ NGHỊCH LÝ PHỤC TÙNG QUYỀN LỰC — TỪ PHIÊN TÒA ADO… | PHIÊN TÒA ADOLF EICHMANN 1961 — VIÊN CHỨC MẪN CÁN TRONG LỒNG KÍNH CHỐNG ĐẠN | **234** | 6.664 | 38/40/42/73/41 | Đạt tối thiểu |
| **76** | TÂM LÝ BẦY ĐÀN (MOB MENTALITY) VÀ BẠO LỰC ĐƯỜNG PHỐ — TỪ BẠO LOẠN LOS ANGELES 1992 ĐẾN HỌC THUY… | ĐẠI BẠO LOẠN LOS ANGELES 1992 — KHI THÀNH PHỐ THIÊN THẦN CHÌM TRONG BIỂN LỬA | **249** | 6.943 | 49/38/38/82/42 | Đạt mục tiêu |
| **77** | TƯ DUY BỘ LẠC (TRIBALISM) VÀ ĐỊNH KIẾN NHÓM TRONG - NHÓM NGOÀI — TỪ THÍ NGHIỆM HANG TÊN CƯỚP ĐẾ… | THÍ NGHIỆM HANG TÊN CƯỚP 1954 — TỪ TRÒ CHƠI TRẠI HÈ ĐẾN CHIẾN TRANH BỘ LẠC TRONG 2 TUẦN | **239** | 6.672 | 52/45/38/72/32 | Đạt tối thiểu |
| **78** | ẢO TƯỞNG ĐỒNG THUẬN (PLURALISTIC IGNORANCE) VÀ BẪY TÂM LÝ SỰ PHÙ HỢP — TỪ THÍ NGHIỆM ĐỘ DÀI ĐOẠ… | ĐẠI BÊ BỐI ĐỘI BÓNG ĐẠI HỌC PENN STATE — BỨC TƯỜNG DANH TIẾNG CHE GIẤU TỘI ÁC 15 NĂM | **243** | 6.543 | 52/46/41/70/34 | Đạt mục tiêu |
| **79** | VĂN HÓA IM LẶNG ĐỒNG LÕA (OMERTÀ & BLUE WALL OF SILENCE) — TỪ BỐ GIÀ MAFIA JOE VALACHI ĐẾN ĐẠI… | PHÁ VỠ OMERTÀ — BẢN TƯỜNG TRÌNH LỊCH SỬ CỦA JOE VALACHI NĂM 1963 | **234** | 6.826 | 49/39/37/70/39 | Đạt tối thiểu |
| **80** | THAO TÚNG NỖI SỢ HÃI TRONG TRUYỀN THÔNG TỘI PHẠM (FEAR-MONGERING & CULTIVATION THEORY) — TỪ THU… | CHIẾN DỊCH QUẢNG CÁO WILLIE HORTON 1988 — VŨ KHÍ HÓA NỖI SỢ HÃI TRONG CHÍNH TRỊ | **234** | 6.631 | 49/38/42/66/39 | Đạt tối thiểu |

### Chuyên đề 08 — Nạn Nhân Học & Cẩm Nang Sinh Tồn

> Tổng chuyên đề: **2.632 câu · 62.744 từ**; trung bình **263,2 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **81** | TRỰC GIÁC NGUY HIỂM (THE GIFT OF FEAR) — KHOA HỌC SINH HỌC VỀ GIÁC QUAN THỨ SÁU VÀ HỒ SƠ THOÁT… | HỒ SƠ THOÁT HIỂM NGOẠN MỤC — KHI LINH TÍNH ĐÁNH BẠI CON QUỶ TED BUNDY | **263** | 6.740 | 56/53/44/70/40 | Đạt mục tiêu |
| **82** | CẠM BẪY CỦA SỰ LỊCH THIỆP (THE POLITENESS TRAP) — NỖI SỢ "BỊ COI LÀ THÔ LỖ" VÀ BI KỊCH SỐNG SÓT… | HỒ SƠ MARY VINCENT 1978 — Ý CHÍ SINH TỒN PHI THƯỜNG BƯỚC RA TỪ CÕI CHẾT | **254** | 6.205 | 49/40/33/91/41 | Đạt mục tiêu |
| **83** | CÁCH KẺ SĂN MỒI CHỌN CON MỒI (PREDATOR'S EYE) | GIẢI MÃ "CHỈ SỐ DỄ BỊ TỔN THƯƠNG" QUA DÁNG ĐI VÀ HỒ SƠ TED BUNDY | **290** | 6.657 | 39/46/46/112/47 | Đạt mục tiêu |
| **84** | PHẢN ỨNG ĐÓNG BĂNG & CHIỀU LÒNG (FREEZE & FAWN RESPONSE) | THUYẾT ĐA DÂY THẦN KINH PHẾ VỊ (POLYVAGAL THEORY) VÀ SINH HỌC CỦA SỰ LIỆT CƠ | **271** | 6.551 | 40/51/31/106/43 | Đạt mục tiêu |
| **85** | RANH GIỚI CÁ NHÂN & KỸ NĂNG THOÁT HIỂM TÂM LÝ (BOUNDARY SETTING & PSYCHOLOGICAL ESCAPE) | TẨY NÃO TÂM LÝ VÀ HIỆN TƯỢNG "BẮT CÓC LINH HỒN" CỦA BRIAN DAVID MITCHELL | **256** | 6.140 | 42/41/48/84/41 | Đạt mục tiêu |
| **86** | BẪY "SỰ TỬ TẾ CƯỠNG ÉP" (FORCED TEAMING & LOAN SHARKING OF FAVORS) | TRỰC GIÁC CỨU MẠNG CỦA CHERYL BRADSHAW VÀ CHIÊU THỨC "ÉP BUỘC CÙNG HỘI CÙNG THUYỀN" (FORCED TEAMING) | **267** | 6.326 | 50/39/42/96/40 | Đạt mục tiêu |
| **87** | LỜI HỨA CHƯA TỪNG ĐƯỢC YÊU CẦU (THE UNSOLICITED PROMISE) | GIẢI PHÃU TÂM LÝ KENNETH BIANCHI VÀ CHIẾC BẪY "CẢNH SÁT GIẢ" | **255** | 5.644 | 43/39/38/92/43 | Đạt mục tiêu |
| **88** | ĐÁNH GIÁ HỒ SƠ RỦI RO NẠN NHÂN (VICTIM RISK ASSESSMENT) | BƯỚC NGOẶT CỦA CINDY PAULSON VÀ SỰ SỤP ĐỔ CỦA "GÃ THỢ BÁNH ĐỒ TỂ" | **250** | 5.826 | 47/38/46/78/41 | Đạt mục tiêu |
| **89** | TÂM LÝ SINH TỒN KHI BỊ BẮT LÀM CON TIN (HOSTAGE SURVIVAL PSYCHOLOGY) | KHỦNG HOẢNG KHÔNG TẶC TWA 847 (1985) VÀ NGHỆ THUẬT "TỒN TẠI BẰNG SỰ VÔ HÌNH" | **267** | 6.306 | 49/32/50/96/40 | Đạt mục tiêu |
| **90** | TÁI THIẾT TÂM LÝ SAU SANG CHẤN TỘI PHẠM (POST-CRIME TRAUMA & HEALING) | HÀNH TRÌNH TÁI SINH PHI THƯỜNG CỦA NHỮNG NGƯỜI SỐNG SÓT VĨ ĐẠI | **259** | 6.349 | 49/41/35/86/48 | Đạt mục tiêu |

### Chuyên đề 09 — Trí Nhớ, Nhân Chứng & Án Oan

> Tổng chuyên đề: **2.391 câu · 56.864 từ**; trung bình **239,1 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **91** | KÝ ỨC GIẢ & SỰ THAO TÚNG LỜI KHAI (FALSE MEMORIES & WITNESS CONTAMINATION) | THÍ NGHIỆM KINH ĐIỂN CỦA ELIZABETH LOFTUS (1974) — HIỆU ỨNG THÔNG TIN SAI LỆCH (MISINFORMATION EFFECT) | **234** | 5.571 | 79/36/35/38/46 | Đạt tối thiểu |
| **92** | HIỆU ỨNG TẬP TRUNG VÀO VŨ KHÍ (WEAPON FOCUS EFFECT) & VỤ ÁN OAN RONALD COTTON | ĐÊM KINH HOÀNG NĂM 1984 VÀ BI KỊCH CỦA SỰ TỰ TIN TUYỆT ĐỐI | **232** | 5.258 | 48/47/40/61/36 | Đạt tối thiểu |
| **93** | TẦM NHÌN ĐƯỜNG HẦM CỦA ĐIỀU TRA VIÊN (INVESTIGATIVE TUNNEL VISION) & VỤ ÁN GUY PAUL MORIN - RIC… | HAI BI KỊCH LỊCH SỬ — GUY PAUL MORIN VÀ RICHARD JEWELL | **237** | 5.611 | 48/46/29/70/44 | Đạt tối thiểu |
| **94** | NHẬN DIỆN NGHI PHẠM & CẠM BẪY HÀNG NHẬN MẶT (LINEUP BIASES) — VỤ ÁN GARY GRAHAM (SHAKA SANKOFA) | ĐÊM ĐỊNH MỆNH NĂM 1981 VÀ ÁN TỬ HÌNH CỦA GARY GRAHAM | **238** | 5.643 | 42/48/34/71/43 | Đạt tối thiểu |
| **95** | TÂM LÝ HỌC PHÁP ĐÌNH (COURTROOM PSYCHOLOGY) & THIÊN KIẾN VÔ THỨC CỦA THẨM PHÁN VÀ BỒI THẨM ĐOÀN | CHIÊU TRÒ TRANG PHỤC VÀ NGHIÊN CỨU "CƠN ĐÓI CỦA THẨM PHÁN" | **245** | 6.015 | 47/34/39/33/92 | Đạt mục tiêu |
| **96** | HIỆU ỨNG CSI (THE CSI EFFECT) & ẢO TƯỞNG CỦA BỒI THẨM ĐOÀN VỀ CÔNG NGHỆ PHÁP Y | HAI BẢN ÁN THA BỔNG KINH HOÀNG — ROBERT DURST VÀ CASEY ANTHONY | **244** | 5.768 | 41/38/43/80/42 | Đạt mục tiêu |
| **97** | KÝ ỨC ĐÈN FLASH (FLASHBULB MEMORY) & NGHỊCH LÝ SỰ KIỆN CHẤN ĐỘNG (11/9 & JFK) | VỤ ÁM SÁT JFK 1963 VÀ NGHIÊN CỨU 10 NĂM CỦA WILLIAM HIRST | **238** | 5.593 | 53/37/40/64/44 | Đạt tối thiểu |
| **98** | HIỆU ỨNG NHẬN DẠNG KHÁC CHỦNG TỘC (CROSS-RACE IDENTIFICATION BIAS) & VỤ ÁN OAN TỬ HÌNH ANTHONY… | BA MƯƠI NĂM TRÊN HÀNG CHỜ TỬ HÌNH — BI KỊCH CỦA ANTHONY RAY HINTON | **226** | 5.518 | 55/38/33/26/74 | Đạt tối thiểu |
| **99** | SỰ LÂY NHIỄM LỜI KHAI GIỮA CÁC NHÂN CHỨNG (CO-WITNESS CONTAMINATION) & HIỆN TƯỢNG ĐỒNG BỘ KÝ ỨC | HAI THẢM HỌA LÂY NHIỄM KÝ ỨC — RẠP PHIM AURORA VÀ BOSTON MARATHON | **249** | 5.298 | 53/41/29/30/96 | Đạt mục tiêu |
| **100** | DỰ ÁN GIẢI OAN (THE INNOCENCE PROJECT) — BÀI HỌC TỪ HÀNG TRĂM VỤ ÁN OAN LỊCH SỬ | THE INNOCENCE PROJECT (BARRY SCHECK & PETER NEUFELD, 1992), THỐNG KÊ HƠN 70% ÁN OAN TỪ NHÂN CHỨNG NHẬN DIỆN SAI, CẢI CÁCH TƯ… | **248** | 6.589 | 40/42/39/34/93 | Đạt mục tiêu |

### Chuyên đề 10 — Tâm Thần Học Pháp Y & Ranh Giới Bệnh Lý

> Tổng chuyên đề: **2.459 câu · 64.053 từ**; trung bình **245,9 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **101** | GIẢ ĐIÊN TRỐN TỘI (MALINGERING) & NGHỆ THUẬT VẠCH TRẦN | KENNETH BIANCHI (THE HILLSIDE STRANGLER, 1979) — TIẾN SĨ MARTIN ORNE VẠCH TRẦN GIẢ BỆNH BẰNG THÔI MIÊN & CÁC BÀI TEST TÂM THẦ… | **245** | 6.245 | 39/65/37/56/48 | Đạt mục tiêu |
| **102** | HOANG TƯỞNG HỆ THỐNG & ÁN MẠNG TRONG TRẠNG THÁI LOẠN THẦN | DANIEL M'NAGHTEN (1843) & ANDREA YATES (2001) — NGUYÊN TẮC PHÁP LÝ M'NAGHTEN RULE & PHÁN QUYẾT "NOT GUILTY BY REASON OF INSAN… | **248** | 6.526 | 45/50/34/66/53 | Đạt mục tiêu |
| **103** | HỘI CHỨNG MUNCHAUSEN ỦY NHIỆM (FACTITIOUS DISORDER IMPOSED ON ANOTHER) | DEE DEE & GYPSY ROSE BLANCHARD (2015) — BÁC SĨ BERNARDO FLASTERSTEIN & CUỘC CHIẾN TÂM BỆNH BẢO VỆ CON CÁI BIẾN CHẤT | **246** | 6.595 | 44/56/34/65/47 | Đạt mục tiêu |
| **104** | GHEN TUÔNG BỆNH LÝ & HỘI CHỨNG OTHELLO (MORBID JEALOUSY & OTHELLO SYNDROME) | JOHN ENOCH POWELL / ANDREW COONEY (2000) & CA LÂM SÀNG ENOCH & TRETHOWAN (1979) — CƠ CHẾ HOANG TƯỞNG NGOẠI TÌNH KHÔNG THỂ LAY… | **250** | 6.217 | 46/61/32/59/52 | Đạt mục tiêu |
| **105** | HỘI CHỨNG ĐA NHÂN CÁCH (DID) TRONG PHÒNG XỬ ÁN — HUYỀN THOẠI ĐIỆN ẢNH VS. THỰC TẾ LÂM SÀNG | BILLY MILLIGAN (OHIO, 1977) — TIẾN SĨ DAVID CAUL & ÁN LỆ LỊCH SỬ ĐẦU TIÊN ĐƯỢC MIỄN TRÁCH NHIỆM HÌNH SỰ VÌ RỐI LOẠN PHÂN LY B… | **247** | 6.497 | 46/49/32/68/52 | Đạt mục tiêu |
| **106** | BỆNH CUỒNG DÂM & ẢO TƯỞNG TÌNH YÊU (EROTOMANIA / DE CLÉRAMBAULT'S SYNDROME) | JOHN HINCKLEY JR. (1981) — VỤ ÁM SÁT HỤT TỔNG THỐNG RONALD REAGAN VÌ NỮ DIỄN VIÊN JODIE FOSTER & ĐẠO LUẬT CẢI CÁCH BÀO CHỮA T… | **256** | 6.387 | 45/44/33/74/60 | Đạt mục tiêu |
| **107** | TRẦM CẢM SAU SINH & THẢM KỊCH SÁT HẠI CON CÁI (FILICIDE & POSTPARTUM PSYCHOSIS) | CAROL CARRICO / LINDSAY CLANCY (2023) & PHÂN LOẠI 5 ĐỘNG CƠ FILICIDE CỦA BÁC SĨ PHILLIP RESNICK — PHÂN ĐỊNH LOẠN THẦN SAU SIN… | **232** | 5.941 | 41/56/22/52/61 | Đạt tối thiểu |
| **108** | HỘI CHỨNG CAPGRAS — NỖI SỢ "KẺ MẠO DANH" | CƠ CHẾ SINH HỌC THẦN KINH VÀ SỰ ĐỨT GÃY NHẬN THỨC | **242** | 6.388 | 30/49/37/66/60 | Đạt mục tiêu |
| **109** | TRẠNG THÁI MỘNG DU GIẾT NGƯỜI — VỤ ÁN KENNETH PARKS (1987) | KHOA HỌC GIẤC NGỦ NON-REM VÀ HIỆN TƯỢNG DỊ TẬP GIẤC NGỦ (PARASOMNIA) | **246** | 6.592 | 36/50/27/67/66 | Đạt mục tiêu |
| **110** | RANH GIỚI GIỮA BỆNH VIỆN TÂM THẦN PHÁP Y & NHÀ TÙ | ĐỜI SỐNG ĐIỀU TRỊ VÀ CƠ CHẾ ĐÁNH GIÁ RỦI RO PHÁP Y | **247** | 6.665 | 29/47/28/63/80 | Đạt mục tiêu |

### Chuyên đề 11 — Sinh Học Thần Kinh & Tâm Lý Học Phát Triển

> Tổng chuyên đề: **2.401 câu · 60.352 từ**; trung bình **240,1 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **111** | VẾT SẸO THÙY TRÁN (FRONTAL LOBE DAMAGE & THE BRAIN OF A KILLER) | CA KINH ĐIỂN PHINEAS GAGE (1848) & CHARLES WHITMAN — KẺ BẮN TỈA THÁP TEXAS (1966) | **239** | 6.859 | 66/46/40/24/63 | Đạt tối thiểu |
| **112** | TRẢI NGHIỆM BẤT LỢI THỜI THƠ ẤU (ACEs) & VẾT THƯƠNG SANG CHẤN | NGHIÊN CỨU ACEs CỦA CDC-KAISER PERMANENTE (1998) & TÁC ĐỘNG CỦA SANG CHẤN 5 NĂM ĐẦU ĐỜI LÊN CẤU TRÚC HẠCH HẠNH NHÂN | **235** | 6.664 | 51/61/31/23/69 | Đạt tối thiểu |
| **113** | THUYẾT GẮN BÓ (ATTACHMENT THEORY) & MẦM MỐNG TỘI PHẠM | THUYẾT GẮN BÓ JOHN BOWLBY & MARY AINSWORTH (STRANGE SITUATION) — HỒ SƠ ED KEMPER & AILEEN WUORNOS | **235** | 6.600 | 39/66/31/27/72 | Đạt tối thiểu |
| **114** | GEN CHIẾN BINH (MAOA GENE) & TƯƠNG TÁC MÔI TRƯỜNG | NGHIÊN CỨU DUNEDIN (CASPI & MOFFITT, 2002) & VỤ ÁN BRADLEY WALDROUP (TENNESSEE, 2006) | **241** | 6.405 | 39/71/27/16/88 | Đạt mục tiêu |
| **115** | NÃO BỘ TUỔI VỊ THÀNH NIÊN & TÂM LÝ TỘI PHẠM VỊ THÀNH NIÊN | SỰ LỆCH PHA HỆ VIỀN - VỎ NÃO TRƯỚC TRÁN & PHÁN QUYẾT ROPER V. SIMMONS (2005), MILLER V. ALABAMA (2012) | **238** | 6.245 | 40/62/25/17/94 | Đạt tối thiểu |
| **116** | NHIỄM ĐỘC KIM LOẠI NẶNG & LÀN SÓNG TỘI PHẠM (LEAD-CRIME HYPOTHESIS) | GIẢ THUYẾT CHÌ-TỘI PHẠM CỦA RICK NEVIN (2000) & JESSICA WOLPAW REYES (2007) — LÀN SÓNG TỘI PHẠM ĐÔ THỊ THẾ KỶ 20 | **242** | 5.993 | 42/66/19/19/96 | Đạt mục tiêu |
| **117** | HỆ VI SINH VẬT ĐƯỜNG RUỘT & TRỤC NÃO - RUỘT TRONG HÀNH VI XUNG ĐỘNG | THỬ NGHIỆM DINH DƯỠNG NHÀ TÙ AYLESBURY (BERNARD GESCH, 2002) & KHOA HỌC TRỤC NÃO - RUỘT (GUT-BRAIN AXIS) | **240** | 5.555 | 40/59/17/16/108 | Đạt mục tiêu |
| **118** | RỐI LOẠN TĂNG ĐỘNG GIẢM CHÚ Ý (ADHD) & NGUY CƠ PHẠM TỘI KHI KHÔNG ĐƯỢC ĐIỀU TRỊ | NGHIÊN CỨU TOÀN DÂN THỤY ĐIỂN (LICHTENSTEIN ET AL., NEJM 2012) & CON ĐƯỜNG TỪ BỐC ĐỒNG HỌC ĐƯỜNG ĐẾN XUNG ĐỘT PHÁP LUẬT | **244** | 5.313 | 28/70/18/11/117 | Đạt mục tiêu |
| **119** | TRẺ EM SINH RA TRONG KHÓI LỬA CHIẾN TRANH & SANG CHẤN LIÊN THẾ HỆ (INTERGENERATIONAL TRAUMA) | DI TRUYỀN BIỂU SINH (EPIGENETICS - GS. RACHEL YEHUDA) & VÒNG XOÁY BẠO LỰC QUA CÁC THẾ HỆ | **243** | 5.332 | 27/68/19/28/101 | Đạt mục tiêu |
| **120** | TRANH BIỆN TỰ DO Ý CHÍ (FREE WILL) TRONG PHÒNG XỬ ÁN (TẬP TỔNG KẾT CHUYÊN ĐỀ 11) | THÍ NGHIỆM BENJAMIN LIBET (1983), TỘI PHẠM HỌC THẦN KINH (ADRIAN RAINE) & TỔNG KẾT 10 CHỈ DẤU CHUYÊN ĐỀ 11 | **244** | 5.386 | 26/70/13/38/97 | Đạt mục tiêu |

### Chuyên đề 12 — Tâm Lý Đồng Phạm, Cộng Hưởng Điên Loạn & Nhà Tù

> Tổng chuyên đề: **2.428 câu · 45.970 từ**; trung bình **242,8 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **121** | ĐIÊN LOẠN TAY ĐÔI (FOLIE À DEUX — SHARED PSYCHOSIS) | HỘI CHỨNG LASÈGUE-FALRET (1877), CHỊ EM NHÀ PAPIN (1933) & CHỊ EM SINH ĐÔI ERIKSSON (2008) | **244** | 5.476 | 44/39/31/32/98 | Đạt mục tiêu |
| **122** | TÂM LÝ BĂNG NHÓM & NGHI THỨC GIA NHẬP BẰNG MÁU | CƠ CHẾ PHI CÁ NHÂN HÓA (DEINDIVIDUATION), BẤT HÒA NHẬN THỨC TRONG NGHI THỨC GIA NHẬP & TÂM LÝ BẦY ĐÀN BĂNG ĐẢNG | **240** | 5.101 | 42/38/29/35/96 | Đạt mục tiêu |
| **123** | KẺ ĐỒNG LÕA THẦM LẶNG (THE ENABLER) | TÂM LÝ NGƯỜI CHE GIẤU TỘI ÁC TRONG GIA ĐÌNH — CƠ CHẾ PHỦ NHẬN, ĐỒNG PHỤ THUỘC & RANH GIỚI PHÁP LÝ | **242** | 4.781 | 30/33/24/30/125 | Đạt mục tiêu |
| **124** | HIỆU ỨNG THỂ CHẾ HÓA (INSTITUTIONALIZATION / PRISONIZATION) | HỌC THUYẾT PRISONIZATION CỦA DONALD CLEMMER (1940) — NHÀ TÙ BIẾN THÀNH TRƯỜNG HỌC TỘI PHẠM & SỰ TÊ LIỆT TÁI HÒA NHẬP | **244** | 4.681 | 33/30/25/31/125 | Đạt mục tiêu |
| **125** | CUỘC CHIẾN THỨ BẬC SAU SONG SẮT (PRISON HIERARCHY & CONVICT CODE) | LUẬT NGẦM NHÀ TÙ (CONVICT CODE — SYKES & MESSINGER, 1960), TÂM LÝ SINH TỒN & PHÂN TẦNG ĐẲNG CẤP TÙ NHÂN | **244** | 4.447 | 34/29/22/27/132 | Đạt mục tiêu |
| **126** | HỘI CHỨNG TÌNH YÊU TỘI PHẠM (HYBRISTOPHILIA) | THUẬT NGỮ JOHN MONEY (1986), NGHIÊN CỨU SHEILA ISENBERG & HỒ SƠ THƯ TÌNH TỬ TÙ (TED BUNDY, RICHARD RAMIREZ, CHARLES MANSON) | **240** | 4.259 | 32/28/17/30/133 | Đạt mục tiêu |
| **127** | THÍ NGHIỆM NHÀ TÙ STANFORD (ZIMBARDO, 1971) & BÀI HỌC QUẢN GIÁO | THÍ NGHIỆM NHÀ TÙ STANFORD (PHILIP ZIMBARDO, 1971), HIỆU ỨNG LUCIFER & NHỮNG PHẢN BIỆN KHOA HỌC HIỆN ĐẠI | **247** | 4.276 | 32/36/20/21/138 | Đạt mục tiêu |
| **128** | ĐỘNG LỰC THỐNG TRỊ - PHỤC TÙNG TRONG CÁC CẶP ĐÔI SÁT NHÂN HÀNG LOẠT | PHÂN TÍCH TÂM LÝ ĐỒNG PHẠM (IAN BRADY & MYRA HINDLEY; PAUL BERNARDO & KARLA HOMOLKA) — BÀI HỌC PHÁP LÝ "THỎA THUẬN VỚI QUỶ DỮ" | **243** | 4.356 | 33/35/18/13/144 | Đạt mục tiêu |
| **129** | TRẠI GIAM BIỆT GIAM (SOLITARY CONFINEMENT) & SỰ SỤP ĐỔ CỦA TÂM TRÍ | HỘI CHỨNG SHU (BS. STUART GRASSIAN), TÁC ĐỘNG CÔ LẬP GIÁC QUAN LÊN HỒI HẢI MÃ & QUY TẮC NELSON MANDELA CỦA LIÊN HỢP QUỐC | **243** | 4.354 | 25/27/24/23/144 | Đạt mục tiêu |
| **130** | TÁI HÒA NHẬP & VÒNG LẶP TRỪNG PHẠT (TẬP TỔNG KẾT CHUYÊN ĐỀ 12) | THUYẾT DÁN NHÃN (LABELING THEORY — HOWARD BECKER, 1963), SỰ KỲ THỊ NGƯỜI MÃN HẠN TÙ & TỔNG KẾT 10 CHỈ DẤU CHUYÊN ĐỀ 12 | **241** | 4.239 | 30/25/24/17/145 | Đạt mục tiêu |

### Chuyên đề 13 — Kỹ Nghệ Xã Hội & Tâm Lý Tội Phạm Kỷ Nguyên Số

> Tổng chuyên đề: **2.304 câu · 47.818 từ**; trung bình **230,4 câu/tập**.

| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |
|:---:|---|---|---:|---:|:---:|---|
| **131** | NGHỆ THUẬT THAO TÚNG TÂM LÝ (SOCIAL ENGINEERING) | 6 VŨ KHÍ ẢNH HƯỞNG CỦA ROBERT CIALDINI (1984) & HUYỀN THOẠI HACKER KEVIN MITNICK — "CON NGƯỜI LÀ MẮT XÍCH YẾU NHẤT" | **244** | 5.084 | 72/40/47/44/41 | Đạt mục tiêu |
| **132** | BẪY "MỔ HEO" (PIG BUTCHERING SCAM / SHA ZHU PAN) | QUY TRÌNH LỪA ĐẢO TÌNH CẢM - ĐẦU TƯ TOÀN CẦU (BÁO CÁO FBI IC3 & ĐẠI HỌC TEXAS 2024) — KHI NỖI CÔ ĐƠN GẶP LÒNG THAM THỜI 4.0 | **225** | 5.012 | 58/43/43/39/42 | Đạt tối thiểu |
| **133** | TỐNG TIỀN TÌNH DỤC KỸ THUẬT SỐ (SEXTORTION) | CƠ CHẾ TÂM LÝ KHỦNG HOẢNG DANH DỰ, ĐÒN BẨY HOẢNG LOẠN & CÔNG THỨC BẺ GÃY KẺ TỐNG TIỀN (CẢNH BÁO FBI & CỤC AN NINH MẠNG) | **231** | 4.493 | 40/58/33/46/54 | Đạt tối thiểu |
| **134** | HỘI CHỨNG ẢO TƯỞNG TRÊN KHÔNG GIAN MẠNG (ONLINE DISINHIBITION EFFECT) | HỌC THUYẾT JOHN SULER (2004) — 6 YẾU TỐ GIẢI ỨC CHẾ ĐỘC HẠI & BẢN CHẤT CỦA BẠO LỰC NGÔN TỪ SAU BÀN PHÍM | **228** | 4.629 | 31/49/81/23/44 | Đạt tối thiểu |
| **135** | DEEPFAKE & ẢO ẢNH DANH TÍNH | VỤ LỪA ĐẢO DEEPFAKE 25 TRIỆU USD TẠI HỒNG KÔNG (2024), NHÂN BẢN GIỌNG NÓI AI & SỰ SỤP ĐỔ CỦA "TRĂM NGHE KHÔNG BẰNG MỘT THẤY" | **229** | 4.665 | 80/16/24/44/65 | Đạt tối thiểu |
| **136** | TÂM LÝ HỌC CỦA KẺ TROLLING & ĐE DỌA KHỦNG BỐ ẢO (SWATTING) | BỘ TỨ BÓNG TỐI TRONG TROLLING (ERIN BUCKELS, 2014) & VỤ ÁN SWATTING BI KỊCH WICHITA (TYLER BARRISS, 2017) | **233** | 4.683 | 71/25/26/48/63 | Đạt tối thiểu |
| **137** | BẪY VIỆC LÀM GIẢ MẠO & BUÔN NGƯỜI CÔNG NGHỆ CAO | BÁO CÁO LIÊN HỢP QUỐC (UNODC / OHCHR 2023) VỀ CÁC ĐẶC KHU LỪA ĐẢO TRỰC TUYẾN & TÂM LÝ THAO TÚNG "VIỆC NHẸ LƯƠNG CAO" | **226** | 4.807 | 42/57/50/33/44 | Đạt tối thiểu |
| **138** | THAO TÚNG THỊ TRƯỜNG & TÂM LÝ FOMO TIỀN ẢO (CRYPTO SCAMS) | CƠ CHẾ "BƠM VÀ XẢ" (PUMP & DUMP), VỤ LỪA ĐẢO ONECOIN 4 TỶ USD (RUJA IGNATOVA) & TÂM LÝ BẦY ĐÀN TÀI CHÍNH | **230** | 4.850 | 42/48/51/51/38 | Đạt tối thiểu |
| **139** | CHỢ ĐEN KỸ THUẬT SỐ (DARK WEB PSYCHOLOGY) | ĐẾ CHẾ SILK ROAD (ROSS ULBRICHT, 2011–2013) & SỰ SỤP ĐỔ CỦA ẢO TƯỞNG VÔ HÌNH TUYỆT ĐỐI TRƯỚC PHÁP LUẬT | **229** | 5.034 | 51/35/50/59/34 | Đạt tối thiểu |
| **140** | BẮT NẠT HỌC ĐƯỜNG TRÊN KHÔNG GIAN SỐ (CYBERBULLYING) & ĐẠI KẾT CHUYÊN ĐỀ 13 (TẬP 140/140) | CƠ CHẾ BẠO LỰC 24/7 PHÁ VỠ CHỐN AN TOÀN, BẢO VỆ THẾ HỆ TRẺ & TỔNG KẾT 10 CHỈ DẤU CHUYÊN ĐỀ 13 | **229** | 4.561 | 48/50/43/44/44 | Đạt tối thiểu |

---

## V. PHÂN TÍCH CHẤT LƯỢNG VÀ RỦI RO

### V.1. Điểm mạnh hiện tại

1. **Đủ bộ 140/140 tập và 14/14 chuyên đề**, không thiếu file kịch bản hoặc file review.
2. **100% tập parse được** bằng parser chuẩn; không có lỗi cú pháp khiến parser ngừng xử lý.
3. **Khối lượng rất lớn:** 34.090 câu thoại và 923.455 từ, đủ cho series tài liệu dài hạn.
4. **140/140 tập đạt ngưỡng tối thiểu 220 câu** và **96/140 tập đạt/vượt 240 câu** sau đợt nâng cấp Tập 04, 14, 18, 19 ngày 06/07/2026.
5. **Phân bố nhân vật đúng định hướng** của kênh: chuyên gia và điều tra viên chiếm trọng tâm phân tích, Host dẫn nhịp, N1/N2 tạo phản ứng xã hội.

### V.2. Điểm cần xử lý trước sản xuất

1. **Không còn tập nào dưới 220 câu** sau khi nâng cấp Tập 04, 14, 18, 19; tuy nhiên vẫn có 44 tập nằm trong dải 220–239 câu nếu muốn chuẩn hóa đồng đều quanh mốc 240.
2. **Một số tập quá dài** so với nhịp 20–30 phút nếu giữ nguyên tốc độ đọc hiện tại; đặc biệt Tập 54 đạt 293 câu.
3. **Mất cân bằng hồi ở một số tập**: có hồi dưới 20 câu hoặc một hồi chiếm tỷ trọng quá lớn; cần biên tập lại nhịp thay vì chỉ tăng tổng câu.
4. **File review không đồng nhất**: Chuyên đề 13 đã cập nhật nguồn và số đo thật ngày 06/07/2026, nhưng nhiều review cũ ở Chuyên đề 00–12 có thể còn boilerplate hoặc chưa phản ánh số liệu hiện hành.
5. **Chưa có pipeline sản xuất** cho 140 tập: chưa có `Bang_Shot_Anh`, chưa có job ảnh nền, chưa có thư mục xuất bản Tap01–Tap140.

### V.3. Khuyến nghị thứ tự xử lý

| Ưu tiên | Việc cần làm | Phạm vi |
|:---:|---|---|
| 1 | Rà soát dữ kiện/nguồn trước khi sản xuất | Từng tập khi chọn đưa vào video; không xem số câu là bằng chứng chất lượng nội dung |
| 2 | Theo dõi các tập còn trong dải 220–239 câu nếu muốn chuẩn hóa đồng đều quanh mốc 240 | 44 tập còn lại trong dải này; Tập 04, 14, 18, 19 đã xử lý ngày 06/07/2026 |
| 3 | Kiểm tra nhịp 5 hồi và rút gọn các tập quá dài | Ưu tiên tập >280 câu và các hồi <20 câu |
| 4 | Chuẩn hóa lại review theo mẫu Chuyên đề 13 | Toàn bộ Chuyên đề 00–12 nếu dùng làm căn cứ sản xuất |
| 5 | Lập bảng shot và job ảnh nền | Chỉ sau khi kịch bản từng tập được chốt theo cổng H23 |

---

## VI. GHI CHÚ PHƯƠNG PHÁP ĐO

- Parser: `.work/parse_kichban.py`.
- Chỉ tính phần tử `LOI`; các phần tử `BGM` và `SFX` không tính là câu thoại.
- Vai `N` là tổng N1/N2 vì cả hai đều dùng nhãn `NGƯỜI BÌNH THƯỜNG`; chỉ phần direction phân biệt N1/N2.
- Số từ lấy theo bộ đếm của parser; có thể khác nhỏ so với đếm thô bằng khoảng trắng do cách tách dấu câu và cụm tiếng Anh.
- Mục “Hồ sơ / khái niệm trọng điểm” trích từ metadata đầu kịch bản hoặc tiêu đề Hồi 2 để phục vụ tra cứu; báo cáo không tự xác nhận tính đúng sai của mọi dữ kiện lịch sử.

## VII. KẾT LUẬN

Kho **Bảy Tâm Lý Và Hành Vi** hiện là một series kịch bản hoàn chỉnh về cấu trúc với **140/140 tập**, **34.090 câu thoại** và **923.455 từ**. Về mặt kỹ thuật parse, series đã sẵn sàng để đưa vào bước rà soát biên tập sâu. Tuy nhiên, series **chưa sẵn sàng sản xuất hàng loạt** vì chưa có cổng nghiệm thu nội dung đồng nhất, chưa có bảng shot, chưa có ảnh nền và chưa có pipeline xuất bản cho Tap01–Tap140.

Lộ trình hợp lý: **chọn tập pilot → rà nguồn và nghiệm thu nội dung → cân bằng 5 hồi → lập bảng shot → sinh ảnh/âm thanh thử → dựng một tập mẫu → chuẩn hóa quy trình rồi mới nhân rộng**.

---

*Báo cáo sinh tự động từ dữ liệu thực trong cây thư mục tại thời điểm đo; dữ liệu trung gian lưu tại `.work/baytamly_scan.json`.*
