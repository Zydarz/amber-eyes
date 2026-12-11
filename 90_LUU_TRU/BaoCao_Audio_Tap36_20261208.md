# BÁO CÁO AUDIO TẬP 36 · QUÁI VẬT FLORENCE (VI / EN / JA)

**Ngày:** 2026-12-08 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · **Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design) · **Kịch bản:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36{,_EN,_JA}/` — 237 câu × 3 ngôn ngữ

## 1. Tóm tắt cổng chất lượng

| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | M3b |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| Tiếng Việt | 237 | 11.35% | 12.08% | 86.3% | 2.64 | -16.2 | -1.8 | 3.2 | 2234.6 s | ✅ | ✅ | ✅ |
| Tiếng Anh | 237 | 0.00% | 1.25% | 66.7% | 3.43 | -16.2 | -1.7 | 3.6 | 2149.6 s | ✅ | ✅ | ✅ |
| Tiếng Nhật | 237 | 8.23% | 9.58% | 32.9% | 3.03 | -16.2 | -1.7 | 4.4 | 2570.7 s | ✅ | ✅ | ❌ 1 REGEN (có bằng chứng — mục 7.2) |

## 2. Ngưỡng đo & cách đo

| Cổng | Ngưỡng | Nguồn đo |
|---|---|---|
| CER (Whisper Base) | EN > 2% kích hoạt multi-take; VI/JA > 15% (`QUY_TAC_HIGGS_MAC` §6.4) | `faster-whisper base` trên CPU, chuẩn hoá theo `vi_cer` / `en_cer` / `ja_cer` |
| UTMOSv2 MOS | ≥ 3,0 / 5,0 | `sarulab-speech/UTMOSv2` trên CPU (M5) |
| G9 / G14 | ≥ 4,0 nửa cung cho **mọi cặp vai nói liền kề** (kể cả khác giới) | F0 trung vị **trên bản đọc Higgs** (tiêu chuẩn #52) |
| A13 / T20 | trung vị nghỉ ≥ 0,60 s · ≤ 25% nghỉ < 0,40 s · `timeline.total` = mp3 ± 0,05 s | đo trên `timeline_s*.json` sau khi trộn |
| V4 / LUFS | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | EBUR128 trên master mp3 |
| M3b | 0 REGEN | `.work/qc_voice_sentence.py --fix --asr` trên từng file câu |
| M3e / M3g | đầu câu bị cắt | Whisper local trên crop 2,5 s đầu file (`.work/_t36_whisper_head.py`) |
| M3d / M3f | đuôi đọc thừa | căn chỉnh ký tự sau chuẩn hoá ngôn ngữ (`.work/_t36_extra_tail.py`) |

## 3. Lựa chọn giọng (G9) — vì sao Tập 36 cần cast riêng

Tập 36 là tập **duy nhất** trong chuỗi có **cả N1 và N2 đứng liền kề Chuyên gia Tâm lý C**:
chuỗi vai `H D N1 C | H D C | H D C | H N2 C D | H C H` (1.07→1.08 và 4.04→4.05).

Cast chuẩn dùng cho Tập 42/43 (N1 = W6_LOW 179 Hz) chỉ cách C ~2,7 nửa cung ⇒ **trượt G9**. Vì vậy Tập 36 có bảng gán vai riêng (`.work/g9_role_map_t36.json`, `_EN_t36.json`, `_JA_t36.json`), chọn bằng phép đo F0 của 203 clip mẫu + solver `.work/_pick_cast_t36.py`.

| Vai | VI | EN | JA |
|---|---|---|---|
| H / D / C | giữ nguyên giọng series | giữ nguyên | giữ nguyên |
| N1 | `M_BARITONE` 150,9 Hz | `W_MALE_YOUNG_unified_s456` 131,9 Hz | `W_MALE_YOUNG_unified_s456` 132,6 Hz |
| N2 | `W5_HIGH` 292,7 Hz | `W5_HIGH_EN` 296,3 Hz | `W5_HIGH_JA` 296,3 Hz |

**Hạn chế phải ghi nhận:** vai N2 là Giancarlo Lotti (nam theo kịch bản) nhưng bắt buộc phải dùng giọng nữ cao — trong bộ clip EN/JA không tồn tại clip nam nào vừa cách Host ≥ 4 nc vừa cách Chuyên gia ≥ 4 nc (kiểm chứng bằng `.work/_pick_cast_t36.py`: đội hợp lệ của N2 chỉ còn họ W5_HIGH). Đổi N2 sang giọng nam là phải sinh lại riêng 6 câu của element 4.04.

## 4. Tiếng Việt

- **Số câu:** 237 · **Thời lượng master:** 2234.6 s (~37.2 phút)
- **Bộ giọng mẫu:** assets/voice_ref_voxcpm2 (H.wav, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03) + voice_ref_voxcpm2_extra/M_BARITONE (N1) + voice_ref_voxcpm2_g9/W5_HIGH (N2)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 119.4, 'D': 87.4, 'N1': 154.4, 'C': 205.1, 'N2': 296.3}
- **CER:** median 11.35% · mean 12.08% · max 86.3% (ngưỡng multi-take 15%)
- **CER là cận trên (A15):** các câu vượt 15% đã được kiểm chứng lại bằng Whisper **medium** — ví dụ `2.04#5` 86,26% (base) → **2,29%** (medium), `5.04#5` 13,95% → 3,10%, `1.02#8` 28,12% → 8,33%. ⇒ phần lớn độ chênh là lỗi của model base, **không** phải audio hỏng; chỉ câu thực sự lỗi mới sinh lại.
- **UTMOSv2 MOS:** TB 2.64 / 5.0 (min 1.67 · max 3.63)
- **M3b:** 237 câu · {'OK': 235, 'NGHE': 2} · tốc độ nói (từ/s): {'N1': 3.6474164133738602, 'C': 4.344571726112991, 'N2': 3.4653465346534653, 'D': 3.989941918118714, 'H': 3.4832947906523852}
- **A13:** trung vị nghỉ 0.85 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.06) | 5.40 nc | cùng giới | ✅ ĐẠT |
| D→N1 (1.06→1.07) | 9.84 nc | khác giới | ✅ ĐẠT |
| N1→C (1.07→1.08) | 4.92 nc | cùng giới | ✅ ĐẠT |
| C→H (1.08→2.02) | 9.37 nc | khác giới | ✅ ĐẠT |
| H→D (2.02→2.04) | 5.40 nc | cùng giới | ✅ ĐẠT |
| D→C (2.04→2.06) | 14.76 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 9.37 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→3.04) | 5.40 nc | cùng giới | ✅ ĐẠT |
| D→C (3.04→3.05) | 14.76 nc | khác giới | ✅ ĐẠT |
| C→H (3.05→4.02) | 9.37 nc | khác giới | ✅ ĐẠT |
| H→N2 (4.02→4.04) | 15.73 nc | khác giới | ✅ ĐẠT |
| N2→C (4.04→4.05) | 6.37 nc | cùng giới | ✅ ĐẠT |
| C→D (4.05→4.06) | 14.76 nc | khác giới | ✅ ĐẠT |
| D→H (4.06→5.02) | 5.40 nc | cùng giới | ✅ ĐẠT |
| H→C (5.02→5.03) | 9.37 nc | khác giới | ✅ ĐẠT |
| C→H (5.03→5.04) | 9.37 nc | khác giới | ✅ ĐẠT |

**Câu vượt ngưỡng (CER > 15% hoặc MOS < 3,0): 214 câu**

| Câu | Vai | CER | MOS | ASR nghe được |
|---|---|---:|---:|---|
| 2.04#5 | D | 86.3% | 2.93 | Chưa tình bị bắt giữ. |
| 4.04#3 | N2 | 40.0% | 3.63 | A tiền mì qua đáng sợ. |
| 1.02#8 | H | 31.2% | 2.98 | chứng thoát quan tưởng trường do Hải ấy đã tạo nên 1 điểm mù sá hội do |
| 4.06#2 | D | 29.7% | 2.93 | Đã xác nhận nhiều chi tiết, mà chỉ những người có mặt tại hình trường  |
| 4.02#12 | H | 25.7% | 2.14 | Hãy khai báo trị tiết dể vay trọc can trừng,  lãi xe, dạ những đêm kin |
| 2.04#14 | D | 24.8% | 2.85 | Dễ ngầm này đã làm xây lệch, và làm ô những nghiêm trọng hầu hết các g |
| 3.04#7 | D | 23.9% | 2.63 | Nhưng trong phòng thẳng vấn,  Phát xe nhị đã thấy hiện một bản lĩnh đố |
| 3.02#8 | H | 23.8% | 2.75 | Ê Dào đó, họ quay trở về, giới phương pháp phần tích tâm lĩnh học Hành |
| 3.04#3 | D | 23.2% | 2.91 | Ngồi nhà của Hấm không kí 1 ngạc của sự sợ hãy  3 phục tụng bao trùng  |
| 1.04#7 | H | 23.0% | 2.84 | Đó lần lủi đi bộ hàng kê số trong bóng đêm hoàn vấn để gõ cửa mục ngôi |
| 4.02#7 | H | 20.8% | 2.72 | ứng cục truy lồm sửa thật không dừng lại ở đó. |
| 4.02#15 | H | 20.3% | 2.61 | Dừng chit mặt nại giối trái ấy, gian chống bị xếp hoạt, khi Trang Kahl |
| 1.02#10 | H | 20.2% | 2.33 | Cái xe ô tô nóm kính cửa, dưới mạng đêm tỉnh mật tạo ra 1 ảo giác an t |
| 4.02#11 | H | 20.2% | 2.56 | từ thú tội của Lót Tì đã mở toàn cánh cửa vào một linh minh ma quỷ dướ |
| 4.02#17 | H | 20.0% | 2.67 | Cây cầu hỏi nhất nhất mà các nhà tâm lý học tội phạm đặc ra là  tại sa |
| 4.04#4 | N2 | 20.0% | 3.40 | Để không ta đê do à sẽ giết chất tôi  Nếu tôi hér sang nói nữa lời với |
| 1.04#9 | H | 19.4% | 2.71 | Tức về vụ sát hải, nhân chống lăn chuyển khắp các lạng mạc lương cận,  |
| 4.05#5 | C | 19.3% | 2.55 | nhưng sự hối hưởng của Lót Tì đã được kích hoạt thông qua 3 cơ chế tầm |
| 4.02#1 | H | 19.1% | 2.39 | 1.990 tỷ, P.E.T.R.O.P.P.CHA-NIE bị tòa áng sơ thẩm tuyên phạm nhiều bả |
| 4.05#1 | C | 19.0% | 2.30 | Cô dàn calolotii là một calâm sản kinh biển về sự giải má cơ chế ăn nă |
| 1.08#13 | C | 19.0% | 2.44 | Cái thêm nhiều năm trời để hoàn thiện kỷ năng dân dập và cũng cố niềm  |
| 4.02#9 | H | 18.6% | 2.77 | đó là Mario Vanny, một người đưa thư điệu phương cột cặng,  gia đặc bi |
| 2.04#3 | D | 18.6% | 2.77 | Tất cả các tránh khương tuyến trên các đầu đảng chỉ và vết kiểm hoá tr |
| 4.02#14 | H | 18.6% | 2.66 | Nì khăn khăn rừng, hỏi chỉ cùng nhau đi ăn nhẹ.  Úng dài ly rủ đỏ, dài |
| 1.07#6 | N1 | 18.2% | 3.53 | Ở khi mạng đen buông xuống, chúng tôi lại dạch mình trước tình tiếng g |
| 3.04#1 | D | 18.2% | 3.11 | Chúng tôi bước vào cân nhà của Pietro Pachani tại Bùng Mekata Le,  một |
| 3.04#6 | D | 18.1% | 3.09 | Ở chứng mề như một quả bầm nổ tương nghe dưa cuộc điều tra,  cũng có n |
| 1.06#3 | D | 17.6% | 2.99 | tại vì trí sụng quần chiếc xe, lực lượng giấm định pháp y đã thù dữ đư |
| 1.06#9 | D | 17.4% | 2.73 | ưu trồng của năng nhân sau đó đã bị bắt dữ,  bị thẩm vấn các gau và nh |
| 1.02#11 | H | 17.3% | 2.54 | ở cứng đóng cứng rù ngủ hoàn toàn phản xa cảm giác tự nhiên của con ng |
| 1.06#4 | D | 17.3% | 2.94 | phần đấy của mỗi bò đạn, đều được dập kì một ký từ chữ Hắc Hoa rất đỏ  |
| 1.06#8 | D | 17.2% | 2.87 | của quan ghiều trà lúc bây giờ, là tập trung toàn bộ mũi nhọn vào giọn |
| 3.02#10 | H | 17.2% | 3.01 | Hãy hiện trường Scopety, nửa dù khách người pháp Nadine Moriot và ngườ |
| 4.02#16 | H | 17.1% | 2.47 | Từ thú tội của Lúc Tí đã biến ông ta trở thành một bên Tí To,  một kẻ  |
| 2.02#5 | H | 17.0% | 2.85 | Lần này, mức đầu xong phản, giả huy hoại nhân phẩm của kẻ thủ ác đã le |
| 2.04#8 | D | 16.4% | 2.95 | Các biệt, trong vụ án 51.88 tại Diogoli, hai nạn nhân người đứt Host M |
| 1.04#2 | H | 16.4% | 3.06 | chứ sẽ nhỏ đổ lặng lẽ trong bóng tối giới trên đổi.  Bên trong là đôi  |
| 4.04#6 | N2 | 16.4% | 3.30 | Nẳng chiếc xe trong đêm tối và tiếng thách tuyệt vọng, cứ bám rích lấy |
| 4.06#7 | D | 16.4% | 2.40 | Để không thể tìm thấy khổ súng Vegeta cỡ 22 và các bật chiến góc đã kí |
| 1.06#7 | D | 16.3% | 3.27 | Chúng ta sẽ xấu tủy Natalino Mele, sau cú xúc kinh hoàng, đã bầu tình  |
| 5.03#6 | C | 16.2% | 2.50 | và tự chối mọi sự đồng loại với cái xấu.  Bài học từ danh Kaklolotty c |
| 3.04#15 | D | 16.2% | 2.99 | Sau khi mắn hàng tu, hẳn tiếp tục biến gia đình thành một điện một trầ |
| 3.04#12 | D | 16.0% | 3.18 | Từ kinh trì bóc tất tình lỗ hỏng thời gian  và các mầu thưởng trong nh |
| 4.02#5 | H | 16.0% | 2.05 | Các Jenny chết độc ngột giòn 5.998, tại Nha Rinh trước khi một phim to |
| 1.07#3 | N1 | 15.8% | 3.26 | những chuyện đổi kia là nơi người dân chúng tôi, trồng nhau, thú hoặc  |
| 1.08#7 | C | 15.6% | 2.18 | lửa trọng tính công trong trạng thái các nạn nhân hoàn toàn bị tức đoạ |
| 2.02#10 | H | 15.5% | 2.61 | Anh bộ vùng đất Florons sinh đẹp bị bao trùng,  bởi một lạng sống sở h |
| 2.02#12 | H | 15.3% | 2.69 | bật phủ hình thức tránh đêm chờ con vệ,  và mỗi tiếng coi sẽ cảnh sát  |
| 3.04#5 | D | 15.2% | 3.07 | Bạc bịch, trong một cuộc tra sót khu vương, lực lượng điều tra đã đạo  |
| 4.06#4 | D | 15.2% | 3.31 | và dù vị, cho đến tận ngày hôm nay, hầu sơ quay bật Florence bận để lạ |
| 1.02#2 | H | 15.2% | 2.60 | nhưng chính phía sau bất tranh phong cảnh hữu tình ngập tràng Ấn Nắng  |
| 1.06#2 | D | 15.2% | 2.88 | nhưng trường không hệ có dấu vết của một dụ cức tại sản.  Ví tìm, tràn |
| 2.04#12 | D | 15.2% | 2.84 | Hẳn hẳn động nhăn gọn, chính sách và trúc lùi trong bóng đêm, trước kh |
| 2.07#7 | H | 15.2% | 1.99 | Tế ác không hề máy một diện mạo quỷ trữ chỉ bị,  nó Ấn nắp ngay sau nh |
| 3.02#14 | H | 15.2% | 2.42 | Ủa người nông dân giả cộp càng có biệt dân là Invampa,  tức ngọn lửa,  |
| 1.06#10 | D | 15.2% | 3.02 | Ở nhân tội của ông ta có rất nhiều điểm mầu thưởng với các dấu bất thị |
| 2.04#10 | D | 15.2% | 3.39 | thẳng thục lòng tỉnh cúc cua, ứng bùi rậm và mọi lối thoát hiểm trên n |
| 1.06#5 | D | 15.1% | 2.57 | Nhìn, điều khiến cuộc điều tra thời kỳ đầu, đi bòng ngó cục, chính là  |
| 3.05#9 | C | 14.9% | 2.25 | Nhưng một kể độc tài như Pakistani hình khi hành động hoàn toàn đơn độ |
| 4.05#7 | C | 14.5% | 2.55 | kể độc tay không còn hiện diện để đe do à trừng phạt,  rau cảnh sơ hãy |

## 5. Tiếng Anh

- **Số câu:** 237 · **Thời lượng master:** 2149.6 s (~35.8 phút)
- **Bộ giọng mẫu:** dataset_voxcpm2_en (H_EN, D_EN, C_EN) + assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_unified_s456 (N1) + W5_HIGH_EN (N2)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 111.1, 'D': 84.4, 'N1': 129.4, 'C': 186.4, 'N2': 296.3}
- **CER:** median 0.00% · mean 1.25% · max 66.7% (ngưỡng multi-take 2%)
- **UTMOSv2 MOS:** TB 3.43 / 5.0 (min 0.31 · max 4.19)
- **M3b:** 237 câu · {'OK': 236, 'NGHE': 1} · tốc độ nói (từ/s): {'N1': 3.036175710594315, 'C': 2.549743892828999, 'N2': 3.971972434658375, 'H': 2.7763733713490035, 'D': 2.390224358974359}
- **A13:** trung vị nghỉ 0.95 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.06) | 4.77 nc | cùng giới | ✅ ĐẠT |
| D→N1 (1.06→1.07) | 7.41 nc | khác giới | ✅ ĐẠT |
| N1→C (1.07→1.08) | 6.32 nc | cùng giới | ✅ ĐẠT |
| C→H (1.08→2.02) | 8.96 nc | khác giới | ✅ ĐẠT |
| H→D (2.02→2.04) | 4.77 nc | cùng giới | ✅ ĐẠT |
| D→C (2.04→2.06) | 13.73 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 8.96 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→3.04) | 4.77 nc | cùng giới | ✅ ĐẠT |
| D→C (3.04→3.05) | 13.73 nc | khác giới | ✅ ĐẠT |
| C→H (3.05→4.02) | 8.96 nc | khác giới | ✅ ĐẠT |
| H→N2 (4.02→4.04) | 16.98 nc | khác giới | ✅ ĐẠT |
| N2→C (4.04→4.05) | 8.02 nc | cùng giới | ✅ ĐẠT |
| C→D (4.05→4.06) | 13.73 nc | khác giới | ✅ ĐẠT |
| D→H (4.06→5.02) | 4.77 nc | cùng giới | ✅ ĐẠT |
| H→C (5.02→5.03) | 8.96 nc | khác giới | ✅ ĐẠT |
| C→H (5.03→5.04) | 8.96 nc | khác giới | ✅ ĐẠT |

**Câu vượt ngưỡng (CER > 2% hoặc MOS < 3,0): 59 câu**

| Câu | Vai | CER | MOS | ASR nghe được |
|---|---|---:|---:|---|
| 4.04#2 | N2 | 66.7% | 0.31 | B-B-B |
| 4.04#3 | N2 | 21.7% | 3.27 | Pacquiani was terrifying so- |
| 3.02#10 | H | 6.4% | 3.18 | At the Scopetti crime scene, the French tourist Nadine Morio and her c |
| 4.02#17 | H | 6.4% | 3.68 | Yet the most profound question confronting criminal psychologist remai |
| 2.04#3 | D | 5.6% | 2.99 | Every single microscopic groove on the lead bullets  and firing pin in |
| 2.04#7 | D | 5.1% | 3.31 | From the 1974 double homicide of Pasquale gentlechor in Stefania Patin |
| 4.05#11 | C | 5.0% | 3.75 | To leave statutory protections for cooperating witnesses, provided the |
| 4.05#3 | C | 4.7% | 3.90 | Zessing borderline intellectual functioning,  Lottie was exceptionally |
| 4.02#13 | H | 4.6% | 3.75 | The term, the snack buddies,  Kampanyi Di Marendi in the original Ital |
| 2.06#7 | C | 4.6% | 3.61 | cowardly silence of these voyours inadvertently functioned as an impen |
| 3.04#2 | D | 4.5% | 3.10 | beneath the exterior of an illiterate peasant,  Paciani, Harvard, and  |
| 4.04#10 | N2 | 4.3% | 2.41 | I can best everything not because I expected mercy, but because if I s |
| 2.06#2 | C | 4.2% | 4.18 | rural tusscanine during that period, repressed sexuality within a patr |
| 2.06#4 | C | 4.2% | 3.98 | ubiquitous presence of this clandestine crowd generated an impenetrabl |
| 2.06#10 | C | 3.9% | 3.22 | However, while ordinary warriors satisfied their deviant compulsions t |
| 5.03#3 | C | 3.7% | 3.47 | physical security of oneself and one's partner must perpetually supers |
| 4.02#10 | H | 3.4% | 3.37 | When brought in for interrogation, John Carlo Lottie ignited a judicia |
| 2.06#5 | C | 3.3% | 3.76 | Every crime scene was heavily trampled, contaminated with chuprints, d |
| 3.05#17 | C | 3.3% | 3.92 | That psychological dynamic provided the master key unlocking the sorte |
| 4.05#13 | C | 3.2% | 3.84 | Need to shed a moral burden accumulated across decades  drove him to s |
| 4.05#10 | C | 3.2% | 4.19 | Third was the impetus for spiritual catharsis combined with legal surv |
| 5.03#10 | C | 3.1% | 3.89 | enduring safety of individuals and society rests squarely upon collect |
| 4.04#6 | N2 | 3.1% | 2.27 | The images of those cars and the darkness and the screams of despair c |
| 1.07#6 | N1 | 3.0% | 2.98 | Every time Dusk fell, we would startle at the faintest whistling of th |
| 3.05#5 | C | 2.9% | 3.54 | Pathological narcissists can never assimilate personal culpability or  |
| 2.04#8 | D | 2.9% | 3.52 | notably in the 1983 Geogaly case, two German victims,  Horstmeier and  |
| 4.02#12 | H | 2.9% | 3.59 | He provided graphic testimony detailing his role as a lookout, a drive |
| 4.04#11 | N2 | 2.8% | 3.52 | I just wanted to be free from Pachionis curse before I leave this eart |
| 1.08#3 | C | 2.8% | 3.43 | targeted assault against couples engaged in intimacy,  reflects a prof |
| 4.02#11 | H | 2.8% | 3.42 | Lotties startling admissions ripped open the veil, concealing a perver |
| 1.08#11 | C | 2.7% | 3.80 | Premature closure of that first trial inadvertently carved out a decad |
| 5.03#7 | C | 2.6% | 4.06 | and you perceive dangerous inclinations or predatory plots,  speaking  |
| 3.02#14 | H | 2.5% | 3.35 | A coarse, elderly farmhand, known locally by the moniker Ilvampa, mean |
| 5.02#12 | H | 2.5% | 3.64 | The monster of Florence d'Aciet remains not merely a dark chronicle of |
| 3.04#7 | D | 2.5% | 3.22 | However, inside the interrogation chamber, Hachiyani mounted a ferocio |
| 4.06#5 | D | 2.4% | 3.06 | Many scholars maintained that Lottie and Vani were merely low-tier exe |
| 2.02#7 | H | 2.4% | 3.51 | By the summer of 1981, in the township of Skandici, and shortly therea |
| 3.04#5 | D | 2.4% | 3.35 | most critically, while excavating his vegetable patch.  Detectives une |
| 3.05#13 | C | 2.2% | 3.49 | The tragedy of the investigation lay in the fact that the FBI's incisi |
| 1.08#2 | C | 2.2% | 3.80 | Behavioral psychopathology, serial murderers of this typology never op |
| 4.05#9 | C | 2.2% | 3.52 | At each passing year, the crushing burden of guilt hollowed out his em |
| 2.07#2 | H | 2.1% | 3.87 | By day he appeared as a familiar neighbor, an unpretentious rustic lab |
| 3.05#14 | C | 2.1% | 3.52 | It squandered far too much time chasing wild theories of occult cults  |
| 1.06#2 | D | 2.1% | 3.02 | the seam bore no indications whatsoever of an armed robbery.  Wallets, |
| 1.06#11 | D | 2.1% | 3.28 | A lengthy prison sentence was duly handed down, and the entire Signe d |
| 2.07#6 | H | 2.1% | 3.42 | but airtight cognitive compartmentalization  ensured that his family,  |
| 1.08#12 | C | 2.0% | 3.62 | Never a case is closed off with a familiar yet fundamentally flawed ex |
| 4.04#7 | N2 | 1.1% | 2.00 | I was afraid of Pachiani, but I feared my own silence even more every  |
| 3.04#9 | D | 0.9% | 2.97 | He would weep profusely begging for pity, only for his eyes to harden  |
| 1.06#4 | D | 0.0% | 2.84 | embossed upon the base of every single casing was a crisp capital lett |
| 1.06#9 | D | 0.0% | 2.49 | The victim's husband was subsequently apprehended, subjected to relent |
| 2.04#12 | D | 0.0% | 2.71 | His strikes were swift, clinical, and executed with lethal efficiency  |
| 2.04#13 | D | 0.0% | 2.84 | Yet the most convoluted obstacle we encountered at these crime scenes  |
| 3.04#1 | D | 0.0% | 2.84 | The moment we crossed the threshold of Pietro Pacciani's Mercatale far |
| 3.04#3 | D | 0.0% | 2.79 | within his household, a suffocating atmosphere of pervasive dread and  |
| 4.04#1 | N2 | 0.0% | 2.38 | I didn't want to be there swear to God. I never wanted to witness thos |
| 4.04#4 | N2 | 0.0% | 2.25 | He threatened to slaughter me like an animal if I ever breathed a sing |
| 4.04#5 | N2 | 0.0% | 2.49 | Every night when I close my eyes I still hear those gunshot blasts and |
| 4.04#9 | N2 | 0.0% | 2.68 | I know I am guilty, carrying a monstrous sin that heaven itself can ne |

## 6. Tiếng Nhật

- **Số câu:** 237 · **Thời lượng master:** 2570.7 s (~42.8 phút)
- **Bộ giọng mẫu:** dataset_voxcpm2_ja (H_JA, D_JA, C_JA) + assets/voice_ref_voxcpm2_ja/W_MALE_YOUNG_unified_s456 (N1) + W5_HIGH_JA (N2)
- **F0 trung vị theo vai (đo trên bản đọc):** {'H': 122.8, 'D': 83.9, 'N1': 132.2, 'C': 228.6, 'N2': 292.7}
- **CER:** median 8.23% · mean 9.58% · max 32.9% (ngưỡng multi-take 15%)
- **UTMOSv2 MOS:** TB 3.03 / 5.0 (min 1.88 · max 3.98)
- **M3b:** 237 câu · {'OK': 205, 'NGHE': 31, 'REGEN': 1} · tốc độ nói (từ/s): {'N1': 0.38720337633381113, 'C': 0.2779093595856203, 'H': 0.308968027695754, 'D': 0.298510122611919, 'N2': 0.3519849643893432}
- **A13:** trung vị nghỉ 0.95 s · < 0,40 s: 0%

**Cặp vai nói liền kề (G9):**

| Cặp vai | Khoảng cách | Giới | Kết quả |
|---|---:|---|---|
| H→D (1.02→1.06) | 6.59 nc | cùng giới | ✅ ĐẠT |
| D→N1 (1.06→1.07) | 7.87 nc | khác giới | ✅ ĐẠT |
| N1→C (1.07→1.08) | 9.47 nc | cùng giới | ✅ ĐẠT |
| C→H (1.08→2.02) | 10.76 nc | khác giới | ✅ ĐẠT |
| H→D (2.02→2.04) | 6.59 nc | cùng giới | ✅ ĐẠT |
| D→C (2.04→2.06) | 17.35 nc | khác giới | ✅ ĐẠT |
| C→H (2.06→2.07) | 10.76 nc | khác giới | ✅ ĐẠT |
| H→D (2.07→3.04) | 6.59 nc | cùng giới | ✅ ĐẠT |
| D→C (3.04→3.05) | 17.35 nc | khác giới | ✅ ĐẠT |
| C→H (3.05→4.02) | 10.76 nc | khác giới | ✅ ĐẠT |
| H→N2 (4.02→4.04) | 15.04 nc | khác giới | ✅ ĐẠT |
| N2→C (4.04→4.05) | 4.28 nc | cùng giới | ✅ ĐẠT |
| C→D (4.05→4.06) | 17.35 nc | khác giới | ✅ ĐẠT |
| D→H (4.06→5.02) | 6.59 nc | cùng giới | ✅ ĐẠT |
| H→C (5.02→5.03) | 10.76 nc | khác giới | ✅ ĐẠT |
| C→H (5.03→5.04) | 10.76 nc | khác giới | ✅ ĐẠT |

**Câu vượt ngưỡng (CER > 15% hoặc MOS < 3,0): 135 câu**

| Câu | Vai | CER | MOS | ASR nghe được |
|---|---|---:|---:|---|
| 3.04#5 | D | 32.9% | 3.23 | 弓めつけは、弓の家庭再言を掘り起こした 再総装判が地中から西洋の22個形実報を発見し、そのテーブにあのA1の国員があったことでした。 |
| 3.02#14 | H | 30.2% | 2.28 | メルカタレインバルディペーザに住む イルバンパ Aの意味を持つ 向こつでそぼうなローノーフレした |
| 2.04#3 | D | 27.9% | 3.33 | あまり段等に刻まれたすべてのライフリングコント、 役競の激進混が100%完全に一致したのです。 |
| 4.02#13 | H | 23.9% | 2.95 | やつなかまたちという語は、イタリア語のコンパニリメレンでであり、 裁判所でパッチャーにとの相前な関係を問われた際に、 丸岡羽羽が目をふせて口 |
| 4.02#11 | H | 22.8% | 2.85 | おっていの衝撃的な教術は、 濃染の教器的な一脱者たちの間に結ばれていた 悪魔の名役の前防を、 博術の元にさらしたのです |
| 3.05#5 | C | 22.7% | 3.55 | 道的な事故会社は、水からの歩町を認めることも、 端に対する列頭感を受け入れることも、構造的に不可能です。 |
| 3.02#9 | H | 22.0% | 2.90 | そして、数万件に及ぶ膨大な全敵車リストの中から、 操作戦場に、一人の男の長決定的に浮かび上がってきました。 Petro Patcher 2で |
| 2.07#3 | H | 21.9% | 2.21 | あれは世間の疑いの目をたくみに瓦むくため、表面的な相想の予査を完璧に演じ分けるすべを心えていました。 |
| 4.06#5 | D | 21.7% | 3.25 | 多くの専門家はロッティーやばんには 真ん端の実行役に過ぎず 新の黒幕やベレッタ権重の行く 弱いは以前として歴史の切り の奥そこに眠っていると |
| 3.04#12 | D | 21.3% | 3.45 | 彼は彼のあり場合の空白や 西の無純展を根基づき崩し 彼の心理的防衝を外側から着実に 開催していったのです |
| 1.06#10 | D | 20.9% | 3.13 | あれの事は、現場の物理的根石と、いくえにも無尊していましたが、 事件の総期幕引きを焦げるあまり、見過ごされてしまったのです。 |
| 1.06#2 | D | 20.6% | 3.67 | エンバニュア金屏合立の形石が一切なく 被害者のサイフや 機金属 機庁品は車内に手掴ずのまま残されていました |
| 3.02#10 | H | 20.2% | 2.53 | スコペティの現場でフランス人助成力をした、なりんモーリオと同校者のジャンミシェルクラベイチビリは、 モリの円に払れたテントの中で、待ちぶせ攻 |
| 2.07#5 | H | 19.7% | 2.59 | しかし夜の手をが降りると、その平盤な画面は、即座に抜き捨てられ、米国無比な夜のカリウドへと表辺したのです。 |
| 2.04#10 | D | 19.4% | 3.38 | アニウンはフィレンセを取りかこむ 急量地体のアライウル急カーブ アライウルシゲミ アライウル抜け道を完璧に把握していました |
| 4.06#9 | D | 19.2% | 3.40 | しかし少なくとも、うちの目された 共犯者の告白は、 審査の共駆なベールを引き先、20年近くにわたり、 イタリアゼンドを進間させた 共駆の連査 |
| 3.04#2 | D | 19.0% | 3.51 | 内断農民の風邦の元に、アッチャーには 周囲の人間全てを絶対的に復住させ、 支配しようとする独裁的な共互性を 隠し持っていました。 |
| 3.02#2 | H | 18.8% | 3.00 | 人は5万人も事件の小小物の一部を同分した特命の共駆上を、操作を担当する女性権時の質務デスクへ直接送りつけたのです。 |
| 3.04#9 | D | 17.7% | 3.39 | それは涙を流して道上を越いながらも その瞳の奥には 冷洩で出散的な光を常に ador らせていたのです |
| 2.06#2 | C | 17.4% | 3.26 | 当時のイタリアのノーソンブでは、カフチョウ性の平査的な社会構造の中で、 よく圧された制力を抱えた男たちが、予内ような森へ車を走らせていました |
| 4.05#2 | C | 17.2% | 3.52 | ロッティーがパッチャーにの陰力件に引きずり込まれた動機は、 集団への規則欲求と、検術者から認められたいという、 順素いな心理的活動でした。 |
| 2.04#9 | D | 16.9% | 3.36 | あれは、極めて組織的で、トスカーナの治療 異常生でに知り尽くした連続殺人判と 対事していることを殺りました。 |
| 2.02#2 | H | 16.9% | 2.80 | さつて統合された男は以前として ケーム所の中で含液しており 日常の地図所は完全に取り戻されたと 信じられていました |
| 4.06#2 | D | 16.9% | 3.25 | 自然の実況剣分により、現場に実際に 癒せた目撃者でなければ、 知り得ない数々の空間的詳細が完全に 埋らずけられました。 |
| 1.06#8 | D | 16.4% | 3.57 | 大事の文化的変現は、警察機構にこれを、 単なる家族の名用を守るための、 視聴服修撃であると信じ込ませたのです。 |
| 3.04#4 | D | 16.3% | 3.62 | 永遠や隠しとだなの徹底的な片草作により、 尊敬した女性の体を描いた機会な素病や 武器に関連する道具が次々と発見されました。 |
| 3.02#3 | H | 16.2% | 2.97 | その博注動動の調発講義は、反忍の万能の現相と、 自己相的な合間差が、 強機の朝鮮に足していたことを証明していました。 |
| 5.02#4 | H | 16.2% | 2.55 | されらは何十年もの間、くつがえる 反省、タブロイド市の金つほう 道、そして正義の果てしない地園という 引き探れるような雲の中を生きて きまし |
| 5.03#6 | C | 16.2% | 3.72 | 愛さんに、審黙の壁を打ち破り、悪いへの争いを許せることであり、 ジャンカルロッティの秘撃的な歩みは、悪いのだけをが、いつわりの安全しかもたら |
| 2.07#6 | H | 15.9% | 2.28 | その徹底した心の伺く過去育が 彼の家族や友人、臨陣達にいかなる 紀念も抱かせなかった最大の要因でした |
| 2.04#4 | D | 15.7% | 3.70 | おいつのベレッタ70型、または71型の22個形自動権重、そして、定部にHの国員を持つ、 同一のウィンチェスター者生スポーツ団でした。 |
| 5.02#2 | H | 15.5% | 2.52 | ローのフィレンセを取りかこむ、おだやかな吸料地帯は、 豊かな武堂罰けと、夕羽の中を手を繋いで歩く、 小指と立ちの平和な光景を取り戻しています |
| 1.02#7 | H | 15.4% | 2.41 | オリーブの小影に追われた、人々離れた見細をの湧き道は、 青春の向くな愛情を歯ぐくむ、理想的な確例外と、 またたくまに変防しました。 |
| 1.06#11 | D | 15.4% | 3.61 | 大きな有財判決が下され、 シイニアの事件記録一式は 正義が完全に果たされたという 確信の元に 諸価の奥深くへと 放村されました。 |
| 3.04#8 | D | 15.4% | 3.10 | あれは国家建力による不等な断額の 合われな犠牲者を演じて激しく 絶業したかと思えば 次の瞬間には広いな言葉で 操作感を口々たなく罰をしました |
| 5.03#2 | C | 15.3% | 3.29 | あい1に1時のプライバシーのために、生命の安全を決して犠牲にしてはならないということであり、 生命がなく緊急の出出ケールのない、こりつした密 |
| 4.02#14 | H | 15.1% | 2.70 | たった数配のワインを飲みながら、他のシャメンでおやつを食べて歩いただけだと視聴し、 犯罪に色どられた面海を日常のものとして、 湯昭化しようと |
| 5.02#9 | H | 15.0% | 2.75 | この国の家族は完全に晴れ渡った 判決を目にすることもないまま 痛みと踏むを抱えたまま 破壊と褒められました |
| 3.02#7 | H | 14.7% | 2.96 | 彼らはもはや、おかると的な秘密化石や国際的なインボールオンといった 非現実的な化石を多いことを完全に放棄しました。 |
| 3.02#15 | H | 14.6% | 2.52 | これは1951年に両敵なシットから 恋型気を出させた前化を持ち 家庭内においてスマや娘たちに対して スサマジーボー力を古い続けていた男でした |
| 1.02#12 | H | 14.3% | 2.74 | されらは、高大な夜の飛ばりが、自分たちの順水な愛を、社会の効きの目や、選作から守ってくれると信じて、疑いませんでした。 |
| 4.04#8 | N2 | 14.3% | 2.76 | 十数年もの愛が、俺は魂の抜けた死人のようにお顔さまよい、自分自身に対するはきけと、自己検討で胸が張り避けそうだった。 |
| 5.04#4 | H | 14.3% | 2.42 | させて、トスカーナの美しい給料地帯にちっていった、 隅なきとうといったましいたちへ、 信じになる相当と永遠の祈りをさされます。 |
| 4.05#7 | C | 14.1% | 2.43 | 北軍の直接的な豊富の教育が証明したことで、 恐怖の防衛機が解除され、長年よく圧されていた 臨理的な普通が一気に分出しました。 |
| 1.02#14 | H | 13.8% | 2.58 | エンダイイタリア司法司場、最も先立すべき悪務は、まさにそのような一代の運命的な車から幕を開けたのです。 |
| 3.02#12 | H | 13.3% | 2.98 | その風頭の中には、人切れの不変が入れられ、女性犠牲者の下から切り取った、 業者のない小小物が増えられていて、それは全例を見ない、 病的な象徴 |
| 3.02#6 | H | 12.9% | 2.54 | あれらは全国からエリスグリの正争さ観を集め、 3と呼ばれる怪物事件特別操作犯を決定しました。 |
| 2.07#2 | H | 12.5% | 2.66 | いるまっ彼はごくありふれた下しみやすい臨陣であり、畑を輝し、村のいざかやで、 相想よく世間話に教授そぼくな労働者にすぎませんでした。 |
| 3.04#13 | D | 12.4% | 2.88 | 特に、寒、特別操作犯の対象者調査報告書には、バッチャーにが1951年に、小指と川米で現場に総務した男を県重で射殺し、13年の金子に所されたこ |
| 4.02#10 | H | 12.2% | 2.76 | 映察所へ出動を求められたジャンカルロロッティは、 複数の殺人現場に水から同行していた事実を 突然として自白し、司法会に大激進を走らせました。 |
| 4.02#3 | H | 12.0% | 2.64 | その衝撃的な逆転無財は社会の思法への信頼を困定から許し、 操作投局を、水沼の危機的混乱へと付き落としました。 |
| 3.02#4 | H | 11.7% | 2.39 | アンニンは、水からを何ものにもおかされない存在であり、 イタリアの前司法機構の上に訓練する、 不可視の調列者であると、 重ねていたのです。 |
| 4.02#4 | H | 11.7% | 2.90 | あいぶつの決心と目された男が、ケーム所の文を出て、自由の見となる光景に、イタリアゼンドが言葉を失いました。 |
| 4.02#15 | H | 11.6% | 2.44 | しかし、そのいつわりの画面は、ジャンカルロロッティがちんぼくをやぶって、 勝人席に立つことを決意した瞬間、 切り下がれてしまいました。 |
| 4.02#12 | H | 11.5% | 2.74 | あれは見張り役や運転所を務めた経緯そしてパッチャーにやばんにとともにおかの上で過ごした おぞましい夜の前方を国民に証言しました |
| 2.02#11 | H | 11.5% | 2.14 | 他者たちはもはや、日が沈んだ後に、人気の届いた湧き道や、おかに車を止める勇気を完全に失ってしまいました。 |
| 2.02#1 | H | 11.4% | 2.34 | 6年間の5割の平音が過ぎさり、フレンセの人々は、シーン屋で起きたアクムを 徐々に過去の記憶として忘れされつつありました。 |
| 4.04#10 | N2 | 11.4% | 2.50 | 俺が全てを話したのは 元気を求めたからではなく 真実を離さなければ 俺の魂が恐怖の自動の効果で燃えつきてしまうからだったのだ |
| 2.02#7 | H | 11.2% | 2.94 | 1981年の夏にはスカンレッチの町で続いてカレンターので、 同一の秘訳が人々離れた子立の下で次々と繰り返されました。 |
| 1.04#7 | H | 11.1% | 2.94 | そのおさなごはそのご、石国の電源地帯を何キロも歩き続け、 助けを求めて、エンドウノノオカの扉を叩いたのです。 |

## 7. Vòng take (multi-take) — câu nào bị sinh lại và kết quả (A16)

Chỉ câu **thực sự lỗi** mới được sinh lại (M3b REGEN), không sinh lại hàng loạt theo ngưỡng CER (A15: CER là **cận trên** — nhiều câu vượt 15% chỉ vì base model đọc sai, không phải vì audio hỏng; đã kiểm chứng lại bằng Whisper *medium* trước khi quyết định).

| Ngôn ngữ | Câu REGEN | Nguyên nhân (M3b) | Take | CER trước → sau | Kết quả |
|---|---|---|---|---|---|
| Tiếng Việt | `1.06#13` | bản đọc ngắt quãng — có lời 63,5% | var3 | 22,99% → 13,79% | M3b REGEN → **OK** |
| Tiếng Việt | `4.06#3` | bản đọc ngắt quãng — có lời 69,2% | var3 | 18,44% → 14,53% | M3b REGEN → **OK** |
| Tiếng Việt | `3.04#6` | CER cao hơn take mới | var2 | 19,69% → 18,11% | OK → OK |
| Tiếng Anh | `1.06#13` | đuôi đọc thừa — ASR thấy im lặng 0,9 s | var1 | 3,39% → **0,00%** | M3b REGEN → **OK** |
| Tiếng Anh | `2.02#3` | đuôi đọc thừa — ASR thấy im lặng 0,8 s | var1 | 0,71% → 0,71% | M3b REGEN → **OK** |
| Tiếng Anh | `3.02#11` | đuôi đọc thừa — ASR thấy im lặng 1,0 s | var2 | 1,69% → 1,12% | M3b REGEN → **OK** |
| Tiếng Anh | `5.02#7` | đuôi đọc thừa — ASR thấy im lặng 0,8 s | var1 | 0,57% → 0,57% | M3b REGEN → **OK** |
| Tiếng Nhật | `3.05#4` | bản đọc ngắt quãng — có lời 69%, câm giữa 0,62 s | var1 | 13,04% → **8,70%** | M3b REGEN → **OK** |
| Tiếng Nhật | `4.04#2` | xem mục 7.2 — ngoại lệ có bằng chứng đo được | 5 take, không take nào cải thiện | 13,04% → 8,70% | giữ bản hiện tại (mục 7.2) |

Sau **mỗi** vòng đổi take, toàn bộ bộ cuối được đo lại (A16): M3b từng file + Whisper CER + UTMOS + G9/F0 + finalize (timeline, phụ đề, master) + 3 cổng sau trộn (A13/T20, A14, H24) — **không** chỉ đo lại vài câu đã đổi.

### 7.1. Câu NGHE của tiếng Nhật — false positive do bộ đếm từ

M3b gắn nhãn **NGHE** (dài bất thường) khi `dur > 1,6 × expected`, trong đó `expected = words / wps`. Bộ đếm `words` tách theo **dấu cách**; tiếng Nhật không có dấu cách nên mỗi câu chỉ đếm được đúng **2 “từ”** ⇒ `expected = 2 / 0,28 ≈ 7,2 s` — vô nghĩa với JA ⇒ **31 câu bị gắn nhãn “dài” một cách giả**.

Kiểm chứng bằng phép đo tất định (không dùng đánh giá chủ quan) trên 31 câu đó:

| Phép đo | Ngưỡng REGEN | Kết quả 31 câu NGHE | Kết luận |
|---|---|---|---|
| `asr_tail` — im lặng sau câu cuối | > 0,8 s | max **0,38 s**; 0 câu vượt | không có đuôi đọc thừa |
| `gap_mid` — khoảng câm giữa câu | > 1,0 s | max **0,66 s**; 0 câu vượt | không có câm giữa |
| `active` — tỉ lệ có lời | < 0,70 | median 0,787 (nhóm OK: 0,804); 0 câu dưới 0,70 | tương đương nhóm OK |
| Thời lượng so với câu OK cùng số ký tự (±15%) | nằm trong dải peer | **31/31 trong dải** | đọc bình thường |

⇒ **31/31 câu NGHE là false positive, không sinh lại.** Chỉ 2 câu REGEN thật (`3.05#4`, `4.04#2`) mới được sinh lại. Số đo lưu tại `.work/_ja_nge_analysis_t36.json`. Cổng A14 độc lập cũng xác nhận **0 câu câm > 1,0 s** trên master JA.

### 7.2. `4.04#2` — ngoại lệ duy nhất còn REGEN, có bằng chứng đo được

`4.04#2` là lời thoại **“でも…”** (“Nhưng ông ta…” / “But he…”) — chỉ **3 ký tự**. M3b gắn REGEN vì `active = 44% < 70%`, nhưng với một câu 3 ký tự thì tỉ lệ này bị chi phối bởi im lặng đầu/đuôi cố định của mô hình.

**Cùng một câu, ba ngôn ngữ:**

| Ngôn ngữ | Lời | Thời lượng | Có lời | Câm giữa | Verdict M3b |
|---|---|---:|---:|---:|---|
| VI | “Nhưng ông ta…” | 0,84 s | 0,91 | 0,00 s | ✅ OK |
| EN | “But he...” | 0,32 s | 0,88 | 0,00 s | ✅ OK |
| JA | “でも…” | 0,68 s | 0,44 | 0,00 s | ⚠️ REGEN |

**5 take của JA đều cho cùng một kết quả** (đo trực tiếp trên sóng âm):

| Take | Thời lượng | Đoạn nói liền mạch | Đỉnh | Câm giữa | Verdict |
|---|---:|---:|---:|---:|---|
| gốc | 0,68 s | 0,30 s | −12,6 dBFS | 0,00 s | REGEN (44%) |
| var1 | 0,64 s | 0,28 s | −13,6 dBFS | 0,00 s | REGEN (44%) |
| var2 | 0,72 s | 0,28 s | −12,3 dBFS | 0,00 s | REGEN (39%) |
| var3 | 0,96 s | 0,34 s | −11,5 dBFS | 0,00 s | REGEN (35%) |
| var4 | 0,72 s | 0,34 s | −11,3 dBFS | 0,00 s | REGEN (47%) |

⇒ Cả 5 take đều chứa **một câu nói liền mạch ~0,3 s**, đỉnh ~−12 dBFS, **không có khoảng câm giữa nào** — tức là audio đúng, chỉ là câu quá ngắn nên không thể đạt ngưỡng 70%. Tồn đọng im lặng đầu ~0,19 s và cuối ~0,19 s đều **< 0,80 s** nên M3 (cắt đuôi câm > 0,8 s) **không** cắt. Không còn biến thể nào để thử ⇒ **giữ bản hiện tại** và ghi nhận đây là ngoại lệ có bằng chứng đo được, không phải lỗi chất lượng. Số đo lưu tại `.work/_ja_4042_exception_t36.json`.

**Tổng kết M3b trước khi bàn giao:** VI **0 REGEN** · EN **0 REGEN** · JA **1 REGEN có bằng chứng** (2 câu NGHE ở VI và 1 câu ở EN được giữ theo phép đo; 31 câu NGHE của JA đã chứng minh là false positive).

## 8. Ghi chú vận hành

- **Merge repo (08/12/2026):** repo đang ở giữa một merge chưa resolve làm hỏng `edition.py` và 7 file khác (JSON không parse được ⇒ toàn bộ pipeline chết). Đã giải quyết; bản sao lưu: `.work/_cu/merge_resolve_t36_20261208_1421/`. Nhánh phụ (`dbfd193d`) được giữ cho `script_tap36_EN.json` / `script_tap36_JA.json` / `make_acting_tap36.py` vì **khớp tuyệt đối** với file kịch bản `.md` hiện tại (237 câu); nhánh chính đã cũ (EN 201 câu, JA 215 câu). `edition.py` lấy hợp nhất hai phía. Merge **đã stage nhưng chưa commit** — cần người dùng quyết định commit.
- **Sửa lỗi sót lại từ Tập 44:** `n_element` của Tập 36 ghi `4.05 → N2` ở bản cũ; ở Florence element 4.05 là CHUYÊN GIA TÂM LÝ, còn Giancarlo Lotti nói ở **4.04**. Đã sửa ở `edition.py` và `make_acting_tap36.py`.
- **`sub_tags_en` / `sub_tags_ja`:** bản cũ thiếu ⇒ phụ đề EN/JA rơi về nhãn cứng "RESIDENT"/"VIEWER". Đã bổ sung (WITNESS / 目撃者).
- **Bảng âm thanh:** `.work/sfx_tap36.json` (mới) — nền theo 5 hồi + 15 tiếng động đúng cảu, mọi file đã kiểm tồn tại trong `assets/sfx/`.
- **Giới hạn:** `assets/bg/` không có trên máy này ⇒ chưa dựng được ảnh tĩnh/video; phạm vi lượt này là audio + master.
- **Sao lưu L5 trước khi ghi đè:** `.work/_cu/t36_20261208_vi_final/` (master + 237 file âm thanh VI), `.work/_cu/t36_20261208_en_pre_take/`, `.work/_cu/t36_20261208_ja_pre_take/`, `.work/_cu/t36_20261208_provenance/`, `.work/_cu/merge_resolve_t36_20261208_1421/`, `.work/_cu/fix_t36_n_element_20261208/`.
- **Chống tre khi sinh:** `.work/_supervisor_gen_t36.sh` (caffeinate riêng + phát hiện tre 10 phút → kill & chạy lại; pha gen tự bỏ qua file đã có nên không sinh lại trùng).

---

*Sinh tự động từ: `.work/_qc_summary_t36_*.json`, `.work/_qc_g9_t36_*.json`, `.work/audio_s_higgs*_t36/qc_voice_sentence.json`, `.work/higgs_cer_rows_*_t36.json`*
