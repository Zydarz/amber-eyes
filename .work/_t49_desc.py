# -*- coding: utf-8 -*-
import pathlib, shutil
R = pathlib.Path('../02_SAN_XUAT/Ho_So_Toi_Pham')
SRC = """• Al Jazeera, 23/12/2022: https://www.aljazeera.com/news/2022/12/23/charles-the-serpent-sobhraj-released-from-nepal-prison
• Dawn: https://www.dawn.com/news/1727615
• North & South (Herman Knippenberg): https://northandsouth.co.nz/2021/04/13/serpent-herman-knippenberg"""
vi = f"""Tập 49: Charles Sobhraj — "Con Rắn" trên cung đường Hippie và bậc thầy thao túng | Amber eyes

Thập niên 1970, hàng nghìn người trẻ khoác ba lô đi dọc Hippie Trail qua Thái Lan, Ấn Độ và Nepal, mang theo niềm tin rằng người lạ trên đường cũng là bạn. Trên chính cung đường ấy, một người đàn ông hào hoa, nói nhiều thứ tiếng, chủ động mời họ chỗ ở, thuốc men và sự giúp đỡ.

Khi một đôi du khách người Hà Lan mất tích, một nhà ngoại giao trẻ tại Bangkok, Herman Knippenberg, đã tự mình lần theo từng manh mối. Đằng sau những cái tên giả là Charles Sobhraj.

Amber eyes phân tích hồ sơ qua 10 chỉ dấu tâm lý & hành vi:
1. Ảnh hưởng xã hội: niềm tin của cả một thế hệ du khách bị lung lay.
2. Cách nhìn nạn nhân: con người bị xem như công cụ và cuốn hộ chiếu.
3. Cách đối xử với người thân cận và khả năng chia ngăn tâm trí.
4. Thái độ trước cáo buộc và bản án.
5. Hệ thống tự bào chữa, hạ thấp người bị hại.
6. Ngòi nổ: tuổi thơ thiếu sự công nhận và nhu cầu kiểm soát.
7. Thủ đoạn tiếp cận (MO) và dấu ấn riêng.
8. Quỹ đạo leo thang và sự tự tin thái quá.
9. Hiệu ứng hào quang: lịch thiệp, hào phóng nên được tin.
10. Cảnh báo đỏ cho người đi du lịch: hộ chiếu, lòng tốt bất ngờ và trực giác.

⏱ MỐC CHƯƠNG
00:00 Intro
00:22 Hồi 1 · Con đường mộng mơ & Bẫy mồi trên Hippie Trail
07:26 Hồi 2 · Vỏ bọc hoàn hảo & Nghệ thuật thao túng
14:23 Hồi 3 · Cuộc đấu trí và tấm hồ sơ định mệnh
21:40 Hồi 4 · Vượt ngục, né dẫn độ & Bản án tại Nepal
28:00 Hồi 5 · Hệ thống tự bào chữa & Cảnh báo đỏ

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; nội dung giáo dục, không thay thế tư vấn tâm lý hay pháp lý.
• Sobhraj bị tòa án Nepal kết tội giết người và được trả tự do tháng 12/2022. Những vụ khác nhắc trong video là cáo buộc, không phải đều đã được tòa phán quyết.
• Khung tâm lý học dùng để giải thích hành vi, không phải chẩn đoán lâm sàng.
• Lời Điều tra viên, Chuyên gia, Nhân chứng được dựng lại từ tư liệu. Giọng đọc, hình ảnh, âm nhạc tạo bằng AI.

📚 NGUỒN THAM KHẢO
{SRC}

#AmberEyes #HoSoToiPham #CharlesSobhraj #TheSerpent #HippieTrail #HermanKnippenberg #TamLyToiPham #PhamVan #VuAnCoThat
"""
en = f"""Ep 49: Charles Sobhraj — "The Serpent" of the Hippie Trail and His Art of Control | Amber eyes

In the 1970s, young backpackers travelled the Hippie Trail through Thailand, India and Nepal, trusting that strangers on the road were friends. On that same road, a charming, multilingual man offered them a place to stay, medicine and help.

When a young Dutch couple vanished, a junior diplomat in Bangkok, Herman Knippenberg, began following the trail himself. Behind the false names was Charles Sobhraj.

Amber eyes examines the file through 10 psychological and behavioural markers:
1. Social impact: a generation's trust in the road is shaken.
2. How victims were seen: as tools, and as passports.
3. Those closest to him, and compartmentalisation.
4. His stance toward accusations and verdicts.
5. Self-justification by belittling those harmed.
6. Triggers: a childhood without recognition and a need for control.
7. Method of approach (MO) versus signature.
8. Escalation and overconfidence.
9. The halo effect: polite and generous, therefore trusted.
10. Red flags for travellers: passports, sudden generosity, intuition.

⏱ CHAPTERS
00:00 Intro
00:22 Act 1 · The dream road and the lure
06:53 Act 2 · The perfect cover and the art of manipulation
13:04 Act 3 · The duel and the fateful file
19:50 Act 4 · Escape, extradition and the Nepal verdict
25:40 Act 5 · Self-justification and red flags

⚠️ NOTE
• Not for children; educational content, not psychological or legal advice.
• Sobhraj was convicted of murder by a court in Nepal and released in December 2022. Other cases discussed are allegations and were not all decided by a court.
• Psychological frameworks explain behaviour; they are not a clinical diagnosis.
• Investigator, expert and witness lines are reconstructed from records. Voices, images and music are AI-generated.

📚 SOURCES
{SRC}

#AmberEyes #TrueCrime #CharlesSobhraj #TheSerpent #HippieTrail #HermanKnippenberg #CriminalPsychology
"""
ja = f"""第49回：チャールズ・ソブラジ ― ヒッピー・トレイルの「蛇」と人を操る技術 | Amber eyes

1970年代、多くの若者がバックパックを背負い、タイ、インド、ネパールを結ぶヒッピー・トレイルを旅していました。旅先で出会う見知らぬ人も友人だと信じて。その道で、数か国語を操る魅力的な男が、宿や薬や手助けを差し出していました。

オランダ人の若い二人が姿を消すと、バンコクの若い外交官ヘルマン・クニッペンベルクが自ら足取りを追い始めます。偽名の裏にいたのがチャールズ・ソブラジでした。

Amber eyesは10の心理・行動の指標から事件を読み解きます。
1. 社会への影響　2. 被害者の見方　3. 身近な人と心の区画化　4. 告発と判決への態度　5. 自己正当化　6. 引き金と生い立ち　7. 手口（MO）とシグネチャー　8. エスカレートと過信　9. ハロー効果　10. 旅行者への危険信号

⏱ チャプター
00:00 イントロ
00:22 第1幕 · 夢の道と罠
08:15 第2幕 · 完璧な仮面と操作の技術
15:52 第3幕 · 知恵比べと運命のファイル
23:55 第4幕 · 脱獄、引き渡し回避、ネパールの判決
30:50 第5幕 · 自己正当化と危険信号

⚠️ ご注意
• お子様向けではありません。教育目的の内容であり、心理・法律の助言ではありません。
• ソブラジはネパールの裁判所で殺人の有罪判決を受け、2022年12月に釈放されました。動画で触れる他の件は疑惑であり、すべてが裁判で判断されたわけではありません。
• 心理学の枠組みは行動を説明するためのもので、臨床診断ではありません。
• 捜査官・専門家・証言者の語りは資料をもとに再構成しています。音声・画像・音楽はAI生成です。

📚 出典
{SRC}

#AmberEyes #犯罪心理学 #チャールズソブラジ #TheSerpent #ヒッピートレイル #実録事件
"""
targets = {vi:['Tap49/xuat_ban/mo_ta.txt','Tap49/mo_ta.txt'],
 en:['Tap49_EN/xuat_ban/mo_ta_EN.txt','Tap49_EN/description_EN.txt'],
 ja:['Tap49_JA/xuat_ban/mo_ta_JA.txt','Tap49_JA/description_JA.txt','Tap49_JA/xuat_ban/mo_ta.txt','Tap49_JA/xuat_ban/description.txt']}
for text, fs in targets.items():
    print('title', len(text.split('\n')[0]), 'desc', len(text))
    for f in fs: (R/f).write_text(text, encoding='utf-8', newline='\n')
k = R/'Tap49/KeHoach_Video_Tap49.md'
s = k.read_bytes()
nl = b'\r\n' if b'\r\n' in s else b'\n'
add = "\n\n## Trạng thái dựng (24/12/2026)\n\n- [x] MP4 VI 2043,8 s / EN 1870,7 s / JA 2249,1 s; −16,0 LUFS; TP −1,6 / −1,7 / −1,8 dBFS; giải mã 0 lỗi\n- [x] Thumbnail, phụ đề, mô tả + tiêu đề 3 ngôn ngữ\n- [ ] Người dùng nghe duyệt (CanNghe_*), quyết định G9 bản JA\n"
k.write_bytes(s + add.encode().replace(b'\n', nl))
