# KẾ HOẠCH CLIP TIKTOK — TẬP 06 · "NỤ CƯỜI CHÚ HỀ & 29 BÍ MẬT DƯỚI SÀN NHÀ"

*Ngày cập nhật: 30/11/2026 · Trạng thái: **kịch bản viết lại (bản 2 — súc tích, kịch tính, liền mạch), chờ duyệt trước khi đọc giọng** (L4)*
*Bản sao lưu cũ: `.work/_cu/KE_HOACH_CLIP_TAP06_cu_20261130.md`*
*Kế hoạch cha: `02_SAN_XUAT/TIKTOK/KE_HOACH_TIKTOK.md` · Đặc tả audio máy đọc được: `02_SAN_XUAT/TIKTOK/Tap06/SPEC_AUDIO_CLIP_TAP06.json`*
*Nguồn dữ liệu chuẩn: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap06/KeHoach_Video_Tap06.md` · `01_KICH_BAN/Ho_So_Toi_Pham/Tap06/kichban_tap06_23102026.md`*

> **Spec đã đồng bộ bản 2 (30/11/2026):** `SPEC_AUDIO_CLIP_TAP06.json` (VI/EN/JA) được sinh lại từ **bảng md này**
> bằng `.work/_build_tk_tap06_v2.py` — **50 câu · 23 nền · 0 lỗi QC**. Cột `Source` của TK5 có 4 mã chưa tồn tại
> trong master (`4.14#1`, `4.14#3-4`, `5.01#1`, `5.01#3`) — xem `BAO_CAO_SPEC_TAP06_V2_20261130.md` mục 7.2.
> **Bảng md này là nguồn sự thật**: sửa md ⇒ chạy lại builder, đừng sửa tay file spec.

---

## 0. Tóm tắt chốt

| Hạng mục | Giá trị |
|---|---|
| Số clip | **5 clip** (Part 1–5: mỗi clip 1 câu chuyện trọn vẹn, liên kết thành series) |
| Tổng câu thoại | **50 câu** đọc giọng (10 câu/clip — nhịp nhanh, súc tích) |
| Thời lượng mục tiêu | ~50–65 s/clip (chuẩn TikTok giữ chân người xem) |
| Hệ sinh thái K10 | Đủ 10 chỉ dấu tâm lý & hành vi cốt lõi của Tập 06 |
| Ngôn ngữ | Tiếng Việt · Cast: Host (H), Điều tra viên (D), Chuyên gia (C) |
| Engine giọng | **Higgs Audio v3 + giọng mẫu VoxCPM2** |
| Hình ảnh nền | Tái sử dụng nền dọc 9:16 `assets/bg/tk06_*.png` đã có (Q5: video không chèn chữ burn-in) |

---

## 1. Cấu trúc 5 clip — Mạch kể chuyện liền mạch (Series 5 phần)

| Clip | Chỉ dấu | Góc tiếp cận sáng tạo | Hook (0–3 s) | Số câu |
|---|---|---|---|---|
| **TK1** | #9 · #1 | **Nụ cười chú hề & Đệ nhất phu nhân**: Vỏ bọc công dân gương mẫu che mắt cả nước Mỹ | *"Bắt tay Đệ nhất phu nhân, khoác áo chú hề, và giấu 29 bí mật rùng rợn dưới sàn nhà."* | 10 |
| **TK2** | #7 · #8 | **Cái bẫy còng tay ảo thuật**: Ranh giới giữa thủ đoạn MO và chữ ký tâm lý Signature | *"Một chiếc còng tay và một trò ảo thuật. Cái bẫy chết người lấy đi ba mươi ba sinh mạng."* | 10 |
| **TK3** | #4 · #8 | **Mời cảnh sát uống bia**: Sự tự đắc ái kỷ khi bị theo dõi 24/7 | *"Kẻ thủ ác gõ cửa kính xe cảnh sát, mời bia và tuyên bố: Các anh sẽ chẳng tìm thấy gì đâu."* | 10 |
| **TK4** | #3 · #2 | **Ngủ say trên 26 thi thể**: Cơ chế chia ngăn tâm trí đến mức rùng rợn | *"Ăn tối, ngủ say ngay phía trên 26 thi thể. Sự chia ngăn rùng rợn của bộ não ác tính."* | 10 |
| **TK5** | #4 · #10 | **Nạn nhân thứ ba mươi tư**: Bản án tử hình, 14 năm vẽ tranh chú hề và cái kết không lời xin lỗi | *"Sát hại ba mươi ba người, nhưng trước tòa hắn lại tự nhận mình là nạn nhân thứ ba mươi tư."* | 10 |

---

## 2. Diễn xuất từng clip (lời đọc + hình + âm)

### TK1 — "Nụ cười chú hề và chiếc mặt nạ công dân" (Part 1)

*BGM: `bgm_sub_drone.mp3` · Mạch: Hook đối lập cực mạnh → Bắt tay Đệ nhất phu nhân → Huy hiệu Mật vụ & Chú hề Pogo → Giải mã mặt nạ tự thôi miên → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK1.01#1` | H | neutral | -0.02 | 0.4 | `tk06_clown_mirror_chiaroscuro` | push | Bắt tay Đệ nhất phu nhân, khoác áo chú hề, và giấu 29 bí mật rùng rợn dưới sàn nhà. | `hook` |
| `TK1.01#2` | H | neutral | -0.02 | 0.5 | `tk06_polish_parade_chicago_1978` | pan | Ngày 6 tháng 5 năm 1978, tại lễ diễu hành ở Chicago. | `1.02#1` |
| `TK1.01#3` | H | neutral | -0.02 | 0.5 | `tk06_polish_parade_chicago_1978` | push | Một người đàn ông bảnh bao tự tin bắt tay Đệ nhất phu nhân Hoa Kỳ Rosalynn Carter. | `1.02#1` |
| `TK1.01#4` | H | neutral | -0.02 | 0.5 | `tk06_secret_service_pin_handshake` | still | Trên ve áo vest của ông ta cài chiếc huy hiệu an ninh chữ S do chính Mật vụ Hoa Kỳ cấp. | `1.02#2` |
| `TK1.01#5` | H | neutral | -0.02 | 0.5 | `tk06_clown_costume_closet` | pull | Ông ta còn là người đàn ông nhân từ, thường xuyên hóa thân thành Chú hề Pogo đi từ thiện. | `1.02#6` |
| `TK1.01#6` | C | neutral | -0.02 | 0.5 | `tk06_psychological_mask_metaphor` | push | Mặt nạ của kẻ săn mồi không dệt từ sự cô độc, mà từ chính địa vị và ánh hào quang xã hội. | `1.15#2` |
| `TK1.01#7` | C | neutral | -0.02 | 0.5 | `tk06_clown_mirror_chiaroscuro` | still | Khoác áo chú hề hay bắt tay chính khách phục vụ hai mục đích sống còn trong tâm trí Gacy. | `1.15#3` |
| `TK1.01#8` | C | neutral | -0.02 | 0.6 | `tk06_psychological_mask_twin_silhouette` | push | Nó như liều thuốc tự thôi miên, giúp hắn tin mình là công dân vĩ đại đứng trên pháp luật. | `1.15#5` |
| `TK1.01#9` | H | neutral | -0.02 | 0.6 | `tk06_dossier_gacy_case_06` | pull | Không một ai nghi ngờ, cho đến khi mùi tử khí bốc lên từ dưới nền nhà. | `CTA` |
| `TK1.01#10` | H | neutral | -0.02 | 0.0 | `tk06_closing_rose_closed_dossier` | still | Xem trọn vẹn hồ sơ Tập sáu của Amber Eyes tại link trong bio. | `CTA` |

---

### TK2 — "Cái bẫy còng tay ảo thuật và chữ ký tâm lý" (Part 2)

*BGM: `bgm_jazz_noir.mp3` · Mạch: Hook trò ảo thuật chết người → Phân tách MO vs Signature → Mồi nhử việc làm & còng tay → Bộ sưu tập chiến lợi phẩm & hầm mộ → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK2.01#1` | H | neutral | -0.02 | 0.4 | `tk06_redflag_trick_handcuffs` | push | Một chiếc còng tay và một trò ảo thuật. Cái bẫy chết người lấy đi ba mươi ba sinh mạng. | `hook` |
| `TK2.01#2` | D | neutral | -0.02 | 0.5 | `tk06_psychological_mask_metaphor` | still | Hồ sơ hiện trường tách bạch rõ giữa “Thủ đoạn gây án” và “Chữ ký tâm lý” của John Wayne Gacy. | `2.09#1` |
| `TK2.01#3` | D | neutral | -0.02 | 0.5 | `tk06_pharmacy_counters_renovation` | pan | Về thủ đoạn gây án MO, hắn liên tục thay đổi kỹ thuật để dễ dàng khống chế con mồi. | `2.09#2` |
| `TK2.01#4` | D | neutral | -0.02 | 0.5 | `tk06_pharmacy_counters_renovation` | pull | Hắn dụ các nạn nhân trẻ bằng việc làm lương cao, rồi mời rượu hoặc cần sa để làm tê liệt phản kháng. | `2.09#3` |
| `TK2.01#5` | D | neutral | -0.02 | 0.5 | `tk06_redflag_trick_handcuffs` | push | Sau đó, hắn rủ họ chơi trò “còng tay ảo thuật”, lừa nạn nhân tự tra tay vào còng rồi khóa chặt. | `2.09#4` |
| `TK2.01#6` | D | neutral | -0.02 | 0.5 | `tk06_psychological_mask_twin_silhouette` | still | Ngược lại, “Chữ ký tâm lý” Signature là thứ bất biến không bao giờ thay đổi. | `2.09#5` |
| `TK2.01#7` | D | neutral | -0.02 | 0.5 | `tk06_highschool_ring_jas` | pull | Hắn giữ lại nhẫn tốt nghiệp, ví tiền và bằng lái xe để thỏa mãn cơn đói ảo tưởng. | `2.09#7` |
| `TK2.01#8` | D | neutral | -0.02 | 0.6 | `tk06_crawlspace_trapdoor_opened` | push | Kỳ dị nhất, hắn chôn thi thể ngay dưới sàn nhà để hàng ngày bước đi bên trên nạn nhân. | `2.09#8` |
| `TK2.01#9` | H | neutral | -0.02 | 0.6 | `tk06_crawlspace_subterranean_tunnel` | pull | Đó không phải nơi phi tang, mà là vương quốc ngầm khẳng định quyền sinh sát của riêng hắn. | `2.09#8` |
| `TK2.01#10` | H | neutral | -0.02 | 0.0 | `tk06_closing_rose_closed_dossier` | still | Giải mã trọn vẹn tâm lý John Wayne Gacy trong Tập sáu, link trong bio. | `CTA` |

---

### TK3 — "Trêu ngươi cảnh sát và sự tự đắc ái kỷ" (Part 3)

*BGM: `bgm_jazz_noir.mp3` · Mạch: Hook gõ cửa xe cảnh sát → Cuộc bám đuôi 24/7 → Mời bia & câu tuyên bố ngạo mạn → Giải mã cơ chế Bù trừ quyền lực → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK3.01#1` | H | neutral | -0.02 | 0.4 | `tk06_diner_booth_confrontation` | push | Kẻ thủ ác gõ cửa kính xe cảnh sát, mời bia và tuyên bố: Các anh sẽ chẳng tìm thấy gì đâu. | `hook` |
| `TK3.01#2` | H | neutral | -0.02 | 0.5 | `tk06_gas_station_neon_midnight` | pan | Hai xe cảnh sát dân sự liên tục bám sát chiếc Oldsmobile của Gacy từ sáng sớm đến nửa đêm. | `2.10#4` |
| `TK3.01#3` | H | neutral | -0.02 | 0.5 | `tk06_diner_booth_confrontation` | push | Giữa đêm đông buốt giá, hắn thản nhiên dừng xe, bước sang mời các sĩ quan vào nhà hàng ăn tối. | `2.10#8` |
| `TK3.01#4` | H | neutral | -0.02 | 0.5 | `tk06_diner_booth_confrontation` | still | Hắn cười lớn, mua bia chiêu đãi họ và nói: “Tôi biết các anh đang làm nhiệm vụ, nhưng vô ích thôi.” | `2.10#9` |
| `TK3.01#5` | C | neutral | -0.02 | 0.5 | `tk06_psychological_mask_metaphor` | pull | Hành vi trêu ngươi điều tra viên là biểu hiện cực đoan của cơ chế “Bù trừ quyền lực”. | `2.11#1` |
| `TK3.01#6` | C | neutral | -0.02 | 0.5 | `tk06_police_entry_summerdale` | push | Bị cả đội cảnh sát bám đuôi không làm Gacy sợ hãi, mà kích thích cơn hưng phấn tột độ. | `2.11#2` |
| `TK3.01#7` | C | neutral | -0.02 | 0.5 | `tk06_diner_counter_officers` | still | Hắn xem những người thực thi pháp luật như khán giả đang chiêm ngưỡng trí tuệ vượt trội của mình. | `2.11#3` |
| `TK3.01#8` | C | neutral | -0.02 | 0.6 | `tk06_psychological_mask_twin_silhouette` | pull | Khi điều khiển được cảm xúc kẻ săn đuổi, hắn tự ru ngủ rằng mình bất khả xâm phạm. | `2.11#4` |
| `TK3.01#9` | H | neutral | -0.02 | 0.6 | `tk06_police_entry_summerdale` | push | Nhưng sự ngạo mạn đó lại chính là ngòi nổ khiến cảnh sát quyết tâm lật tung căn nhà hắn. | `CTA` |
| `TK3.01#10` | H | neutral | -0.02 | 0.0 | `tk06_closing_rose_closed_dossier` | still | Xem toàn bộ màn đấu trí nghẹt thở này trong Tập sáu trên YouTube, link trong bio. | `CTA` |

---

### TK4 — "Ngủ say trên 26 thi thể và cơ chế chia ngăn" (Part 4)

*BGM: `bgm_cellar_wind.mp3` · Mạch: Hook rợn người → Nhát xẻng đầu tiên → Nghĩa trang dưới phòng khách → 26 thi thể → Giải mã Chia ngăn nhận thức → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK4.01#1` | H | neutral | -0.02 | 0.4 | `tk06_crawlspace_subterranean_tunnel` | push | Ăn tối, ngủ say ngay phía trên 26 thi thể. Sự chia ngăn rùng rợn của bộ não ác tính. | `hook` |
| `TK4.01#2` | H | neutral | -0.02 | 0.5 | `tk06_forensic_trowel_damp_soil` | pan | Chỉ sau vài nhát xẻng đầu tiên, tay thám tử đã chạm phải mảnh vải và xương người trong đất ẩm. | `3.08#1` |
| `TK4.01#3` | H | neutral | -0.02 | 0.5 | `tk06_crawlspace_trapdoor_opened` | push | Ngay dưới phòng khách tiếp bạn bè và phòng ngủ mỗi đêm là một nghĩa trang tập thể. | `3.08#3` |
| `TK4.01#4` | D | neutral | -0.02 | 0.5 | `tk06_flashlight_beam_lime_dust` | still | Tổng cộng hai mươi sáu thi thể được tìm thấy chen chúc dưới khoảng không gian bò của ngôi nhà. | `3.10#4` |
| `TK4.01#5` | C | neutral | -0.02 | 0.5 | `tk06_gacy_house_daylight_winter` | pull | Làm sao một kẻ sát nhân có thể sống thanh thản nhiều năm ngay trên mồ chôn do mình tạo ra? | `3.11#1` |
| `TK4.01#6` | C | neutral | -0.02 | 0.5 | `tk06_compartmentalization_floor_section` | push | Câu trả lời nằm ở cơ chế “Chia ngăn nhận thức” cực đoan của bộ não thái nhân cách. | `3.11#2` |
| `TK4.01#7` | C | neutral | -0.02 | 0.5 | `tk06_two_faces_silhouette` | still | Gacy dựng trong tâm trí hai ngăn kéo biệt lập, tuyệt đối không bao giờ cho phép giao thoa. | `3.11#3` |
| `TK4.01#8` | C | neutral | -0.02 | 0.6 | `tk06_crawlspace_subterranean_tunnel` | pull | Kết liễu nạn nhân dưới hầm xong, hắn tắm rửa sạch sẽ, lên ăn tối và ngủ say như chưa có gì. | `3.11#8` |
| `TK4.01#9` | H | neutral | -0.02 | 0.6 | `tk06_gacy_house_daylight_winter` | still | Một bức tường tâm trí lạnh lẽo ngăn cách hoàn toàn giữa người hàng xóm tốt và con quái vật. | `3.11#8` |
| `TK4.01#10` | H | neutral | -0.02 | 0.0 | `tk06_closing_rose_closed_dossier` | still | Xem phân tích chi tiết cơ chế chia ngăn trong Tập sáu tại link trong bio. | `CTA` |

---

### TK5 — "Nạn nhân thứ ba mươi tư" (Part 5)

*BGM: `bgm_piano_warm.mp3` · Mạch: Hook trơ trẽn → Phán quyết 33 tội danh & án tử hình → 14 năm ở Menard vẽ tranh Chú hề Pogo → Tự thương hại bệnh lý → Đêm 10/5/1994 tại Stateville → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK5.01#1` | H | neutral | -0.02 | 0.4 | `tk06_clown_mirror_chiaroscuro` | push | Sát hại ba mươi ba người, nhưng trước tòa hắn lại tự nhận mình là nạn nhân thứ ba mươi tư. | `hook` |
| `TK5.01#2` | D | neutral | -0.02 | 0.5 | `tk06_dossier_gacy_case_06` | pan | Ngày 12 tháng 3 năm 1980, bồi thẩm đoàn bác bỏ hoàn toàn lập luận mất trí của Gacy. | `4.14#1` |
| `TK5.01#3` | D | neutral | -0.02 | 0.5 | `tk06_police_entry_summerdale` | still | Hắn bị tuyên có tội cho cả ba mươi ba vụ sát hại và nhận mức án cao nhất: tử hình. | `4.14#3-4` |
| `TK5.01#4` | H | neutral | -0.02 | 0.5 | `tk06_clown_costume_closet` | push | Suốt mười bốn năm chờ thi hành án ở Menard, hắn không hề gửi một lời xin lỗi nào. | `5.01#1` |
| `TK5.01#5` | H | neutral | -0.02 | 0.5 | `tk06_clown_mirror_chiaroscuro` | pull | Ngược lại, hắn vẽ hơn hai nghìn bức tranh Chú hề Pogo để bán đấu giá kiếm tiền. | `5.01#3` |
| `TK5.01#6` | C | neutral | -0.02 | 0.5 | `tk06_redflag_externalized_blame` | still | Tự gọi mình là “nạn nhân thứ ba mươi tư” là đỉnh điểm của sự tự thương hại bệnh lý. | `5.02#1` |
| `TK5.01#7` | C | neutral | -0.02 | 0.5 | `tk06_psychological_mask_metaphor` | push | Với kẻ thái nhân cách, mất đi đặc quyền và tự do mới là bi kịch, chứ không phải mạng người. | `5.02#4` |
| `TK5.01#8` | H | neutral | -0.02 | 0.6 | `tk06_closing_rose_closed_dossier` | still | Nửa đêm ngày 10 tháng 5 năm 1994, tại Trại giam Stateville, án tử hình được thi hành. | `5.03#1` |
| `TK5.01#9` | H | neutral | -0.02 | 0.7 | `tk06_closing_rose_closed_dossier` | pull | Cho đến hơi thở cuối cùng, hắn vẫn ngoan cố từ chối khuất phục trước công lý. | `5.03#4` |
| `TK5.01#10` | H | neutral | -0.02 | 0.0 | `tk06_closing_rose_closed_dossier` | still | Xem trọn vẹn hồ sơ John Wayne Gacy trên kênh YouTube Amber Eyes, link trong bio. | `CTA` |

---

## 3. Mô tả & Hashtag đăng TikTok (Caption)

> Lưu ý: Bật toggle **"AI-generated content"** khi đăng theo quy định mục 2.2 của `KE_HOACH_TIKTOK.md`.

### TK1 — Nụ cười chú hề và chiếc mặt nạ công dân
> Bắt tay Đệ nhất phu nhân Hoa Kỳ, đeo huy hiệu Mật vụ, khoác áo Chú hề Pogo đi từ thiện — nhưng lại giấu 29 bí mật rùng rợn ngay dưới sàn nhà.
> Xem bản phân tích đầy đủ Tập 06 (John Wayne Gacy) trên YouTube **Amber Eyes** — link ở bio.
> *(Nội dung có sử dụng giọng đọc và hình ảnh minh họa AI)*
> `#AmberEyes #TamLyToiPham #HoSoToiPham #JohnWayneGacy #TrueCrimeVN`

### TK2 — Cái bẫy còng tay ảo thuật và chữ ký tâm lý
> Một chiếc còng tay và một trò ảo thuật đã cướp đi 33 sinh mạng. Phân biệt rạch ròi giữa Thủ đoạn gây án (MO) và Chữ ký tâm lý (Signature) của John Wayne Gacy.
> Xem trọn bộ Tập 06 trên YouTube **Amber Eyes** — link ở bio.
> *(Nội dung có sử dụng giọng đọc và hình ảnh minh họa AI)*
> `#AmberEyes #TamLyHoc #JohnWayneGacy #HoSoToiPham #TrueCrimeVN`

### TK3 — Trêu ngươi cảnh sát và sự tự đắc ái kỷ
> Bị hai xe cảnh sát bám đuôi 24/7, Gacy thản nhiên gõ cửa kính, mời các sĩ quan uống bia và tuyên bố: "Các anh sẽ chẳng tìm thấy gì đâu."
> Giải mã cơ chế "Bù trừ quyền lực" trong Tập 06 trên YouTube **Amber Eyes** — link ở bio.
> *(Nội dung có sử dụng giọng đọc và hình ảnh minh họa AI)*
> `#AmberEyes #TamLyToiPham #JohnWayneGacy #HoSoToiPham #TrueCrimeVN`

### TK4 — Ngủ say trên 26 thi thể và cơ chế chia ngăn
> Làm thế nào một con người có thể ăn tối và ngủ say ngay phía trên 26 thi thể? Giải mã cơ chế "Chia ngăn nhận thức" rùng rợn nhất của bộ não thái nhân cách.
> Xem toàn bộ Tập 06 trên YouTube **Amber Eyes** — link ở bio.
> *(Nội dung có sử dụng giọng đọc và hình ảnh minh họa AI)*
> `#AmberEyes #TamLyHoc #ChiaNganNhanThuc #JohnWayneGacy #TrueCrimeVN`

### TK5 — Nạn nhân thứ ba mươi tư
> Sát hại 33 người, nhưng trước tòa John Wayne Gacy lại trơ trẽn tự nhận mình là "nạn nhân thứ 34". Kết cục 14 năm chờ án tử hình và cái kết không một lời xin lỗi.
> Xem trọn vẹn Tập 06 trên YouTube **Amber Eyes** — link ở bio.
> *(Nội dung có sử dụng giọng đọc và hình ảnh minh họa AI)*
> `#AmberEyes #JohnWayneGacy #TamLyToiPham #HoSoToiPham #TrueCrimeVN`
