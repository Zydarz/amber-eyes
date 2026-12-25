# -*- coding: utf-8 -*-
"""Sinh MoTa_Dai_TK1..6 cho TikTok Tap12 (VI/EN/JA) theo khuon 24 dong cua Tap11.
- Hook = cau dau trong SPEC_AUDIO_CLIP_TAP12.json cua tung ngon ngu.
- LINKS: dien link YouTube Tap 12 tung ngon ngu roi chay lai; de trong => CTA "link trong bio".
- Kiem tra het 18 file truoc khi ghi; ban cu luu o .work/_cu/mota_dai_t12_pre_20261224/ (L5).
usage: py -3 .work/_tk_gen_mota_dai_t12.py
"""
import json
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parent
TT = WORK.parent / "02_SAN_XUAT" / "TIKTOK"
BACKUP = WORK / "_cu" / "mota_dai_t12_pre_20261224"

LINKS = {"VI": "", "EN": "", "JA": ""}
MINUTES = {"VI": 39, "EN": 34, "JA": 41}  # timeline_s*_t12.json: 2364,1 / 2072,0 / 2509,4 s
DIRS = {"VI": "Tap12", "EN": "Tap12_EN", "JA": "Tap12_JA"}

BANNED_VI = [
    "máu", "thi thể", "sát hại", "đòn", "trói", "bầm", "đập", "đầu độc", "diệt cỏ", "bỏ đói",
    "móc áo", "hiếp", "cắt đầu", "lột da", "ngắt tay", "bóp cổ", "trần trụi", "tự sát", "thuốc độc",
]

META = {
    "VI": "Hồ sơ có thật, dữ liệu có nguồn.",
    "EN": "An authentic case file, with sourced data.",
    "JA": "実在の事件記録。データにも出所がある。",
}
NOTES = {
    "VI": [
        "Nội dung do AI tạo hình và giọng, dùng để phân tích tâm lý — không phải phóng sự.",
        "Nội dung không phù hợp cho trẻ em. Nếu bạn hoặc người bạn quen đang khó khăn, gọi 111 (ẩn danh, miễn phí).",
        "Mang tính giáo dục, phân tích tâm lý tội phạm; không thay thế tư vấn y tế, tâm lý hay pháp lý.",
        "Kênh không kết tội, không bôi nhọ ai; các nhận định là khung lý thuyết và kịch bản có điều kiện, không phải chẩn đoán lâm sàng.",
        "Hồ sơ có thật — dữ liệu đối chiếu báo cáo điều tra của Hạ viện Hoa Kỳ (1979) và hồ sơ giải mật RYMUR của FBI.",
    ],
    "EN": [
        "Visuals and voice are AI-generated for psychological analysis — not a news report.",
        "Not suitable for children. If you or someone you know is struggling, please reach out to a support line in your area.",
        "Educational criminal-psychology analysis; not a substitute for medical, psychological, or legal advice.",
        "The channel does not convict or defame anyone; assessments are theoretical frameworks and conditional scenarios, not clinical diagnoses.",
        "A true case file — data cross-referenced with the U.S. House investigative report (1979) and the FBI's declassified RYMUR files.",
    ],
    "JA": [
        "画像と音声はAIによる生成で、心理分析を目的としたものであり、報道ではありません。",
        "児童には適していません。自分や身近な人が苦しい状況にある場合は、お住まいの地域の相談窓口へご連絡ください。",
        "犯罪心理学の教育的な解説であり、医療・心理・法律の専門的な助言に代わるものではありません。",
        "本チャンネルはいかなる個人の罪も断定・中傷せず、見解はすべて理論的な枠組みと条件付きのシナリオであり、臨床診断ではありません。",
        "実在の事件記録 — データは米国下院の調査報告書（1979年）およびFBIの機密解除文書RYMURと照合しています。",
    ],
}
TAGS = {
    "VI": "#AmberEyes #TamLyToiPham #HosoCoThat #Jonestown #JimJones {tk} #TrueCrimeVN",
    "EN": "#AmberEyes #CriminalPsychology #Jonestown #JimJones #PeoplesTemple #TrueCrime {x}",
    "JA": "#AmberEyes #犯罪心理学 #ジョーンズタウン #ジムジョーンズ #人民寺院 #実話犯罪 {x}",
}
XTAGS = {
    "EN": ["#HaloEffect #RainbowFamily", "#CoerciveControl #CultSurvivor", "#Milgram #FootInTheDoor",
           "#Groupthink #IrvingJanis", "#DeathTape #FBIFiles", "#ChristineMiller #Conscience"],
    "JA": ["#ハロー効果 #カルトの仮面", "#強制的支配 #孤立", "#ミルグラム実験 #服従の心理",
           "#集団浅慮 #同調圧力", "#死のテープ #FBI機密解除", "#クリスティーンミラー #良心の声"],
}

# clip: (chi dau, ten chi dau, doan mo, 4 y, ve sau cua dong chi dau, cau hoi)
DATA = {
"VI": [
 ("#9", "Hiệu ứng Hào quang & Điểm mù Chính trị",
  "Trước khi cái tên Jonestown trở thành vết sẹo của nước Mỹ, Jim Jones là gương mặt được chính giới San Francisco chào đón. Tập 12 mở hồ sơ bằng câu hỏi: làm sao một nhà từ thiện được ca ngợi lại dựng được cả một đế chế khép kín ngay trước mắt mọi người?",
  ["Peoples Temple ra đời ở bang Indiana thập niên 1950 với bếp ăn từ thiện, nhà dưỡng lão và khẩu hiệu hòa hợp chủng tộc.",
   "Jones nhận nuôi trẻ em thuộc nhiều chủng tộc, gọi gia đình mình là “Gia đình Cầu vồng” và biến nó thành tấm bình phong đạo đức.",
   "Ở San Francisco, hắn kết thân với giới chính khách và được bổ nhiệm làm Chủ tịch Ủy ban Nhà ở của thành phố.",
   "Chính khách cần khối phiếu kỷ luật của hàng nghìn tín đồ; người lên tiếng nghi ngờ thì sợ bị gán nhãn kỳ thị — thế là các dấu hiệu bất thường bị bỏ qua suốt nhiều năm."],
  "khi một người trông quá tốt đẹp, câu hỏi cần thiết nhất lại là câu không ai dám hỏi.",
  "Theo bạn, vì sao càng nhiều người ca ngợi một ai đó, ta càng ngại đặt câu hỏi về họ?"),
 ("#3", "Cắt đứt tình thân & Cơ chế chia ngăn",
  "Họ bán nhà để đi tìm một xã hội công bằng, và nhận lại bốn bề rừng rậm. Tập 12 lần theo từng bước biến một lời hứa thiên đường thành nơi không ai có thể rời đi.",
  ["Trong các buổi “Thanh lọc tâm trí”, thành viên bị sỉ nhục công khai và bị ép tố cáo chính cha mẹ, vợ chồng mình.",
   "Tín đồ được thuyết phục bán nhà, giao nộp tiền tiết kiệm và trợ cấp — mất tài sản và mất người thân cũng là mất đường lui.",
   "Tới Jonestown giữa rừng Guyana, hộ chiếu và tiền bạc bị thu giữ ngay tại cổng.",
   "Mỗi ngày là mười một tiếng lao động dưới nắng xích đạo với cơm trắng chan nước loãng, trong khi đội an ninh có vũ trang tuần tra ngày đêm."],
  "muốn kiểm soát một con người, kẻ thao túng tách họ khỏi những người yêu thương họ trước tiên.",
  "Theo bạn, dấu hiệu nào cho thấy một cộng đồng đang dần khóa lối ra của bạn?"),
 ("#8", "Quỹ đạo leo thang & Sự phục tùng quyền lực",
  "Ngày 18/11/1978, 918 người mất đi sinh mạng, trong đó có hơn 300 trẻ em và thanh thiếu niên. Câu hỏi “Tại sao?” không có lời đáp đơn giản: họ bị cô lập, kiệt sức và bị vũ trang vây quanh. Tập 12 bóc tách phần khó thấy nhất — cái bẫy tâm lý đã giăng ra từ nhiều năm trước.",
  ["Thí nghiệm của Stanley Milgram cho thấy trước một nhân vật được coi là quyền lực hợp pháp, con người có xu hướng chuyển trách nhiệm đạo đức sang kẻ ra lệnh.",
   "Jones không đòi hỏi điều lớn lao ngay từ đầu: chỉ vài giờ công ích, một phần thu nhập. Đó là kỹ thuật Foot-in-the-Door.",
   "Rồi yêu cầu tăng dần: bán nhà, cắt đứt gia đình, giao nộp toàn bộ tài sản.",
   "Khi đã đánh đổi cả cuộc đời, thừa nhận mình lầm đường trở thành điều đau đớn nhất — bẫy chi phí chìm khép lại."],
  "không ai bước thẳng vào vực thẳm; người ta bị dẫn xuống từng bậc thang rất nhỏ.",
  "Theo bạn, ở bậc thang nào một người vẫn còn có thể quay đầu?"),
 ("#1", "Ảnh hưởng xã hội & Tư duy tập thể",
  "Trong một nhóm mà ai cũng gật đầu, sự im lặng của bạn cũng bị tính là đồng ý. Tập 12 dùng khái niệm Groupthink để giải thích vì sao những con người lương thiện có thể cùng nhau tin vào một điều phi lý.",
  ["Nhà tâm lý học Irving Janis dùng khái niệm “Tư duy tập thể” để giải thích cách một nhóm đi tới những quyết định phi lý và tự hủy hoại.",
   "Khi giữ hòa thuận nội bộ quan trọng hơn nhìn thẳng vào hiện thực, cả nhóm tự tạo ra một điểm mù khổng lồ.",
   "Tại Jonestown, sự đồng thuận được tôn vinh như đức hạnh, còn một thoáng phân vân cũng bị xem là phản bội.",
   "Giữa rừng sâu, bị cộng đồng ruồng bỏ đồng nghĩa với việc không còn nơi nào để đi — nên phần lớn chọn im lặng."],
  "thứ dập tắt tiếng nói lý trí đôi khi không phải kẻ cầm đầu, mà là ánh mắt của những người ngồi cạnh.",
  "Bạn đã bao giờ im lặng chỉ vì cả nhóm đều đồng ý chưa?"),
 ("#7", "Chữ ký tâm lý & Cuộn băng Q 042",
  "Trong kho hồ sơ của FBI có một cuộn băng mang ký hiệu Q 042. Tập 12 mở lại 44 phút ấy, không phải để gây sốc, mà để nghe xem một kẻ thao túng dùng lời nói tước đi hy vọng của cả một cộng đồng ra sao.",
  ["Cuộn băng ghi lại diễn biến tại ngôi nhà chung của Jonestown chiều 18/11/1978.",
   "Jones báo với đám đông rằng phái đoàn của Nghị sĩ Leo Ryan đã bị phục kích ở đường băng — nơi ông Ryan, ba nhà báo và một người xin hồi hương thiệt mạng.",
   "Hắn vẽ ra một mối đe dọa cận kề và tuyên bố không còn đường quay lại, để đám đông tin rằng mọi lối thoát đã đóng.",
   "Hắn gọi sự hủy diệt là “cái chết cách mạng” — một cái tên đẹp để che đi một mệnh lệnh tàn nhẫn."],
  "thủ đoạn của Jones thay đổi theo từng giai đoạn, nhưng khao khát kiểm soát tâm trí và để lại dấu ấn cho hậu thế thì không đổi.",
  "Theo bạn, vì sao một kẻ thao túng lại muốn lưu giữ chính bằng chứng tố cáo mình?"),
 ("#10", "Nạn nhân học & Lương tri Độc lập",
  "Giữa hội trường Jonestown, một phụ nữ khoảng sáu mươi tuổi bước tới micro. Tập 12 dành trọn một hồi cho Christine Miller — người đã nói lên điều mà rất nhiều người xung quanh không còn đủ sức để nói.",
  ["Bà là một nữ tín đồ da màu đã gắn bó nhiều năm với Peoples Temple, không phải người ngoài cuộc.",
   "Bà đề nghị tìm con đường khác, trong đó có việc đưa mọi người sang Liên Xô, và lên tiếng cho quyền được sống của trẻ nhỏ.",
   "Theo bản ghi Q 042, bà nói: “Tôi cảm thấy chừng nào còn có sự sống, con người vẫn còn có hy vọng.”",
   "Jones bác bỏ mọi giải pháp, còn chính đám đông quanh bà cất tiếng la ó để át đi lời bà."],
  "bà không ngăn được bi kịch, nhưng chứng minh rằng ngay trong áp lực tột cùng, con người vẫn có thể nói “không”.",
  "Nếu ở trong căn phòng đó, bạn nghĩ điều gì sẽ giúp mình dám đứng về phía bà Christine?"),
],
"EN": [
 ("#9", "Halo Effect & Political Blind Spot",
  "Before Jonestown became a scar on American memory, Jim Jones was a man San Francisco's politicians were glad to be seen with. Episode 12 opens the file with one question: how did a celebrated humanitarian build a closed empire in plain sight?",
  ["Peoples Temple began in 1950s Indiana with soup kitchens, care homes and a promise of racial harmony.",
   "Jones adopted children of different races, called his household the “Rainbow Family”, and turned it into a moral shield.",
   "In San Francisco he befriended leading politicians and was appointed chairman of the city's Housing Authority.",
   "Politicians wanted the disciplined votes of his followers, and doubters feared being branded bigots — so the warning signs went unanswered for years."],
  "when someone looks too good to question, that is exactly the question nobody asks.",
  "Why do you think it gets harder to question someone the more they are praised?"),
 ("#3", "Severed Family Bonds & Compartmentalization",
  "They sold their homes to find a fairer world, and found jungle on every side. Episode 12 retraces how a promise of paradise became a place no one could leave.",
  ["In so-called “Catharsis” sessions, members were publicly humiliated and pressed to denounce their own parents and spouses.",
   "Followers were persuaded to sell their homes and hand over savings and benefits — losing their money and their relatives meant losing the way back.",
   "On arrival at Jonestown, deep in Guyana, passports and money were taken at the gate.",
   "Days meant eleven hours of labor under the equatorial sun on plain rice and watery broth, while armed guards patrolled around the clock."],
  "to control a person, a manipulator first separates them from the people who love them.",
  "What would tell you that a community is quietly closing your way out?"),
 ("#8", "Escalation Trajectory & Obedience to Authority",
  "On November 18, 1978, 918 people lost their lives, more than 300 of them children and teenagers. “Why?” has no simple answer: they were isolated, exhausted and surrounded by armed guards. Episode 12 examines the part that is hardest to see — a psychological trap laid years earlier.",
  ["Stanley Milgram's experiments showed that, facing an authority seen as legitimate, people tend to hand moral responsibility to whoever gives the orders.",
   "Jones did not ask for everything at once. It began with a few volunteer hours and a share of income — the Foot-in-the-Door technique.",
   "Then the demands grew: sell the house, cut off the family, surrender everything you own.",
   "Once a whole life has been traded away, admitting the mistake becomes the most painful step of all — the sunk-cost trap closes."],
  "no one walks straight into the abyss; people are led down one small step at a time.",
  "At which step do you think a person could still have turned back?"),
 ("#1", "Social Influence & Groupthink",
  "In a room where everyone nods, even your silence is counted as a yes. Episode 12 uses the idea of Groupthink to explain how decent people can come to believe something irrational together.",
  ["Psychologist Irving Janis used “Groupthink” to explain how groups arrive at irrational, self-destructive decisions.",
   "When keeping the peace matters more than facing reality, the whole group creates its own massive blind spot.",
   "In Jonestown, agreement was praised as virtue, while a moment of hesitation was treated as betrayal.",
   "Deep in the jungle, being cast out by the group meant having nowhere left to go — so most people stayed silent."],
  "what silences reason is sometimes not the leader, but the eyes of the people sitting next to you.",
  "Have you ever stayed silent just because everyone else agreed?"),
 ("#7", "Psychological Signature & Tape Q 042",
  "Among the FBI's files is a cassette labelled Q 042. Episode 12 returns to those 44 minutes not to shock, but to hear how a manipulator uses words to strip an entire community of hope.",
  ["The tape captures what happened in the Jonestown pavilion on the afternoon of November 18, 1978.",
   "Jones tells the crowd that Congressman Leo Ryan's delegation has been ambushed at the airstrip, where Ryan, three journalists and one departing member were killed.",
   "He conjures an imminent threat and declares there is no turning back, so that people believe every exit is closed.",
   "He calls the destruction a “revolutionary” act — a noble name covering a merciless order."],
  "Jones's methods changed over the years, but the need to control minds and leave his mark on history never did.",
  "Why do you think a manipulator would preserve the very evidence that condemns him?"),
 ("#10", "Victimology & Independent Conscience",
  "In the Jonestown pavilion, a woman of about sixty stepped up to the microphone. Episode 12 devotes a full act to Christine Miller, who said what many around her no longer had the strength to say.",
  ["She was no outsider: a Black woman who had given many years of her life to Peoples Temple.",
   "She pressed for another way out, including moving everyone to the Soviet Union, and spoke up for the children's right to live.",
   "On tape Q 042 she says: “I feel like as long as there's life, there's hope.”",
   "Jones rejected every alternative, and the crowd around her shouted her down."],
  "she could not stop the tragedy, but she proved that even under crushing pressure a person can still say no.",
  "If you had been in that room, what would have helped you stand beside Christine?"),
],
"JA": [
 ("#9", "ハロー効果と政治的盲点",
  "ジョーンズタウンの名がアメリカの傷跡となる前、ジム・ジョーンズはサンフランシスコの政治家たちに歓迎される人物だった。第12話は、この問いからファイルを開く——称賛された慈善家は、なぜ人々の目の前で閉ざされた帝国を築けたのか。",
  ["人民寺院は1950年代のインディアナ州で、炊き出しや高齢者施設、人種融和の理想を掲げて始まった。",
   "ジョーンズはさまざまな人種の子どもを養子に迎えて「レインボー・ファミリー」と呼び、道徳的な盾とした。",
   "サンフランシスコでは有力政治家と親交を結び、市の住宅委員会の委員長に任命された。",
   "政治家は信者たちの統制された票を求め、疑う者は差別主義者と呼ばれることを恐れた。こうして異変の兆候は何年も見過ごされた。"],
  "あまりに立派に見える人物にこそ必要な問いを、誰も口にできなくなる。",
  "称賛される人ほど疑問を向けにくくなるのは、なぜだと思いますか？"),
 ("#3", "断ち切られた家族の絆と心理的区画化",
  "公平な社会を求めて家を売った人々を待っていたのは、四方を囲む密林だった。第12話は、楽園の約束が誰も出られない場所へ変わるまでの過程をたどる。",
  ["「心の浄化」と呼ばれる集会で、信者は人前で辱められ、親や配偶者を告発するよう強いられた。",
   "信者は家を売り、貯金や給付金まで差し出すよう説得された。財産と家族を失うことは、帰る道を失うことでもあった。",
   "ガイアナの密林にあるジョーンズタウンに着くと、パスポートと現金は入口で取り上げられた。",
   "赤道直下の日差しの下で1日11時間働き、食事は白米と薄いスープだけ。武装した警備員が昼夜見回っていた。"],
  "人を支配しようとする者は、まずその人を愛する人々から引き離す。",
  "ある集団が静かに出口を閉ざし始めているサインは、何だと思いますか？"),
 ("#8", "エスカレーション軌道と権威への服従",
  "1978年11月18日、918人の命が失われ、うち300人以上が子どもや10代の若者だった。「なぜ」に単純な答えはない。人々は孤立し、疲れ果て、武装した警備員に囲まれていた。第12話は、最も見えにくい部分、何年も前から仕掛けられていた心理の罠を読み解く。",
  ["スタンレー・ミルグラムの実験は、正当と見なす権威を前にすると、人は道徳的責任を命令する側に委ねやすいことを示した。",
   "ジョーンズは最初から大きな犠牲を求めなかった。数時間の奉仕、収入の一部——フット・イン・ザ・ドアの手法である。",
   "やがて要求は膨らむ。家を売ること、家族と縁を切ること、全財産を差し出すこと。",
   "人生のすべてを差し出した後では、過ちを認めることが何よりつらくなる。サンクコストの罠が閉じる瞬間だ。"],
  "人は一気に深淵へ落ちるのではない。小さな段差を一つずつ下ろされていく。",
  "どの段階までなら、まだ引き返せたと思いますか？"),
 ("#1", "社会的影響と集団浅慮",
  "全員がうなずく部屋では、沈黙さえ賛成と数えられる。第12話は「集団浅慮」という概念から、善良な人々がなぜ不合理なことを共に信じてしまうのかを解説する。",
  ["心理学者アーヴィング・ジャニスは、集団が非合理で自己破壊的な決定に至る過程を「集団浅慮」という概念で説明した。",
   "現実を直視することより内部の和が優先されると、集団は自ら巨大な盲点を生み出す。",
   "ジョーンズタウンでは同調が美徳とされ、わずかなためらいさえ裏切りと見なされた。",
   "密林の奥で仲間に見放されることは、行き場を失うことを意味した。だから多くの人が口を閉ざした。"],
  "理性の声を消すのは、指導者ではなく、隣に座る人の視線であることもある。",
  "全員が賛成しているというだけで、黙ってしまった経験はありますか？"),
 ("#7", "心理的署名とテープQ 042",
  "FBIの記録の中に「Q 042」と記された一本のカセットテープがある。第12話がこの44分間に立ち返るのは、衝撃を与えるためではない。言葉がいかにして一つの共同体から希望を奪うのかを聞き取るためだ。",
  ["テープには、1978年11月18日午後のジョーンズタウンの集会場の様子が記録されている。",
   "ジョーンズは、レオ・ライアン下院議員の視察団が滑走路で襲撃されたと群衆に告げた。現場では議員と記者3人、帰国を望んだ信者1人が亡くなった。",
   "差し迫った脅威を語り、もう引き返せないと宣言することで、すべての出口が閉ざされたと信じ込ませた。",
   "彼は破滅を「革命的」な行為と呼んだ。冷酷な命令を覆い隠すための、美しい名前だった。"],
  "手口は時期ごとに変わっても、心を支配し、歴史に自分の痕跡を残したいという欲求は変わらなかった。",
  "人を操る者は、なぜ自分を告発する証拠をあえて残したのだと思いますか？"),
 ("#10", "被害者学と独立した良心",
  "ジョーンズタウンの集会場で、60歳前後の女性がマイクの前に進み出た。第12話は一幕を割いて、周囲の多くの人がもう口にできなかったことを語ったクリスティーン・ミラーを描く。",
  ["彼女は部外者ではない。長年を人民寺院に捧げてきた黒人女性だった。",
   "全員でソ連へ移る案を含む別の道を求め、子どもたちの生きる権利のために声を上げた。",
   "テープQ 042の中で、彼女はこう語る。「命がある限り、希望はあると感じます。」",
   "ジョーンズはあらゆる代案を退け、周囲の群衆も怒号で彼女の声をかき消した。"],
  "悲劇は止められなかった。それでも彼女は、極限の圧力の中でも人は「ノー」と言えることを示した。",
  "もしあの場にいたら、何があれば彼女の隣に立てたと思いますか？"),
],
}


def build(lang, i, hook):
    num, name, intro, facts, tail, q = DATA[lang][i]
    m, link = MINUTES[lang], LINKS[lang]
    if lang == "VI":
        title = f"Tập 12 · Thảm Kịch Jonestown — Chỉ dấu {num}: {name}."
        mark = f"Chỉ dấu {num}: {name} — {tail}"
        cta = f"📺 Xem trọn vẹn Tập 12 ({m} phút) trên YouTube Amber Eyes — " + (f"link: {link}" if link else "link trong bio.")
    elif lang == "EN":
        title = f"Ep. 12 · The Jonestown Tragedy — Psychological Marker {num}: {name}."
        mark = f"Marker {num}: {name} — {tail}"
        cta = f"📺 Watch the full Episode 12 ({m} minutes) on YouTube, Amber Eyes — " + (f"link: {link}" if link else "link in bio.")
    else:
        title = f"第12話 · ジョーンズタウンの惨劇 — 心理指標 {num}: {name}。"
        mark = f"心理指標 {num}: {name}——{tail}"
        cta = f"📺 YouTube「Amber Eyes」で第12話（{m}分）の完全版を公開中 — " + (f"リンク：{link}" if link else "リンクはプロフィールから。")
    tags = TAGS[lang].format(tk=f"#TK{i+1}", x=XTAGS.get(lang, [""] * 6)[i])
    return [hook + " 👁️", "", title, META[lang], "", intro, "",
            *("• " + f for f in facts), "• " + mark, "",
            *("• " + n for n in NOTES[lang]), "", q + " 👇", "", cta, "", tags]


def main():
    plan, errs = [], []
    for lang, d in DIRS.items():
        clips = json.loads((TT / d / "SPEC_AUDIO_CLIP_TAP12.json").read_text(encoding="utf-8"))["clips"]
        for i in range(6):
            lines = build(lang, i, clips[f"TK{i+1}"]["lines"][0]["text"].strip())
            text = "\n".join(lines)
            tag = f"{d} TK{i+1}"
            if len(lines) != 24: errs.append(f"{tag}: {len(lines)} dong")
            if len(text) > 4000: errs.append(f"{tag}: {len(text)} ky tu")
            if "..." in text or any(l != l.strip() for l in lines): errs.append(f"{tag}: dau ba cham/khoang trang")
            if lang == "VI":
                errs += [f"{tag}: tu cam {w}" for w in BANNED_VI if w in text.lower()]
            plan.append((TT / d / f"MoTa_Dai_TK{i+1}.txt", text))
    if errs:
        print("\n".join(errs)); return 1
    for out, _ in plan:
        dst = BACKUP / out.parent.name / out.name
        if out.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(out, dst)
    for out, text in plan:
        with open(out, "w", encoding="utf-8", newline="\r\n") as f:
            f.write(text + "\n")
        print(out.parent.name, out.name, len(text), "ky tu")
    print(len(plan), "file; ban cu:", BACKUP)
    return 0


if __name__ == "__main__":
    sys.exit(main())
