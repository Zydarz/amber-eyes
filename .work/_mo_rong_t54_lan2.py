"""Tập 54 (29/12/2026): chèn 46 câu mở rộng lần 2 (người dùng duyệt 29/12/2026) vào kịch bản VI/EN/JA.
Ba bản khớp từng dòng (431 dòng) ⇒ chèn theo số dòng VI gốc. Bản cũ: .work/_cu/t54_truoc_mo_rong_lan2_29122026/kichban/"""
from pathlib import Path
R = Path(__file__).resolve().parent.parent; K = R / '01_KICH_BAN/Ho_So_Toi_Pham'; B = R / '.work/_cu/t54_truoc_mo_rong_lan2_29122026/kichban'
# (số dòng gốc, 'after'|'before', {vi, en, ja})
ADD = [
(143, 'after', dict(
vi="""Trong khoa học hình sự có một nguyên lý gắn với tên nhà khoa học người Pháp Edmond Locard: mọi sự tiếp xúc đều để lại dấu vết.
Ông là người lập nên một trong những phòng thí nghiệm pháp y hiện đại đầu tiên, tại thành phố Lyon.
Theo nguyên lý ấy, khi một người chạm vào một người khác hay một nơi chốn, cả hai đều mang đi một chút gì của nhau.
Đó có thể là một sợi vải, một hạt bụi đất, hay một dấu vết sinh học rất nhỏ.
Vì thế, hiện trường đầu tiên không chỉ là một địa điểm, mà là nơi hai thế giới đã chạm vào nhau.
Mọi nỗ lực che giấu của thủ phạm, suy cho cùng, là một cuộc chạy đua chống lại nguyên lý đó.
Và cũng chính nguyên lý đó cho người điều tra lý do để không bỏ cuộc.""",
en="""Forensic science has a principle linked to the French scientist Edmond Locard: every contact leaves a trace.
He founded one of the first modern forensic laboratories, in the city of Lyon.
By that principle, when one person touches another person or a place, each carries away a little of the other.
It might be a fiber of cloth, a grain of soil, or a tiny biological trace.
So the first scene is not just a location, it is the place where two worlds touched.
Every effort the offender made to hide things was, in the end, a race against that principle.
And that same principle gives investigators a reason not to give up.""",
ja="""法科学には、フランスの科学者エドモン・ロカールの名と結びついた原則があります、あらゆる接触は痕跡を残す、というものです。
ロカールは、リヨンの街に、最初期の近代的な法科学研究所の一つを開いた人物です。
この原則によれば、人が別の人や場所に触れるとき、双方が互いの何かを少しずつ持ち去ります。
それは一本の布の繊維かもしれず、一粒の土かもしれず、ごく小さな生物学的痕跡かもしれません。
だからこそ、最初の現場とは単なる場所ではなく、二つの世界が触れ合った場所なのです。
犯人の隠蔽の努力は、結局のところ、この原則との競争でした。
そしてこの同じ原則が、捜査員にあきらめない理由を与えてくれます。""")),
(171, 'after', dict(
vi="""Các nhà nghiên cứu còn nói đến ý thức pháp y, tức là hiểu biết của thủ phạm về cách cảnh sát tìm dấu vết.
Người có ý thức pháp y cao thường dồn nhiều công sức cho việc xóa dấu hơn cả cho chính hành vi phạm tội.
Hiểu biết ấy có thể đến từ nghề nghiệp, từ sách báo, phim ảnh, hoặc từ một lần từng va chạm với pháp luật.
Vì thế, nó gợi ý về cách một người suy nghĩ, chứ không chỉ ra được người đó là ai.""",
en="""Researchers also speak of forensic awareness, meaning an offender's understanding of how police look for traces.
A person with high forensic awareness often puts more effort into erasing traces than into the crime itself.
That knowledge can come from a job, from books, newspapers and films, or from a past brush with the law.
So it hints at how a person thinks, but it cannot point to who that person is.""",
ja="""研究者たちは、法科学的な意識という言葉も使います、警察がどのように痕跡を探すかについての、犯人の理解のことです。
この意識が高い人は、犯行そのものよりも、痕跡を消すことに多くの労力を注ぐ傾向があります。
その知識は、職業から得たものかもしれず、本や新聞、映画からかもしれず、過去に法と関わった経験からかもしれません。
ですから、それはその人の考え方を示唆しても、その人が誰なのかを示すことはできません。""")),
(220, 'after', dict(
vi="""Điều ta biết chắc chỉ là cô đã bước ra khỏi cổng, và từ đó gia đình không còn nghe được tin cô.
Mọi điều xảy ra sau thời điểm ấy là một khoảng trống mà chỉ một người còn giữ câu trả lời.""",
en="""All we know for certain is that she walked out through the gate, and from then on her family never heard from her again.
Everything that happened after that moment is a void, and only one person still holds the answer.""",
ja="""確かに分かっているのは、彼女が門を出て行き、それ以来、家族が彼女の消息を聞くことはなかったということだけです。
その瞬間から後に起きたことはすべて空白で、その答えを持っているのは、ただ一人だけです。""")),
(255, 'after', dict(
vi="""Chuyên gia an ninh người Mỹ Gavin de Becker, trong cuốn sách Món quà của nỗi sợ, mô tả thêm vài tín hiệu như thế.
Một là sự gán ghép cùng phe, khi người lạ liên tục nói chúng ta, như thể hai người đang chung một hoàn cảnh.
Hai là lời hứa không ai yêu cầu, kiểu như tôi chỉ giúp một chút rồi đi ngay.
Ông cho rằng chính lời hứa không ai đòi hỏi ấy lại là điều đáng ngờ nhất.
Và trên hết, ông khuyên ta đừng gạt đi cảm giác bất an của mình chỉ vì sợ bị cho là bất lịch sự.
Cảm giác ấy thường là bộ não đang nhận ra điều gì đó trước khi ta kịp gọi tên nó.""",
en="""The American security specialist Gavin de Becker, in his book The Gift of Fear, describes a few more signals like these.
One is forced teaming, when a stranger keeps saying we, as if the two of you were in the same situation.
Another is the unsolicited promise, something like I will just help for a minute and then go.
He argues that a promise no one asked for is the most suspicious thing of all.
And above all, he urges us not to brush aside our own unease just because we are afraid of seeming impolite.
That feeling is often the brain recognizing something before we are able to name it.""",
ja="""アメリカの安全の専門家ギャヴィン・デ・ベッカーは、著書『ギフト・オブ・フィアー』の中で、こうした信号をさらにいくつか挙げています。
一つは、無理な仲間意識で、見知らぬ人が、まるで同じ境遇にいるかのように、何度も「私たち」と言うことです。
もう一つは、頼まれてもいない約束で、たとえば、少し手伝ったらすぐ帰るから、といった言葉です。
デ・ベッカーは、誰も求めていない約束こそが最も疑わしいと述べています。
そして何よりも、失礼だと思われるのが怖いからといって、自分の不安を打ち消さないようにと勧めています。
その感覚は多くの場合、私たちが名前をつける前に、脳が何かに気づいている証なのです。""")),
(264, 'after', dict(
vi="""
**CHUYÊN GIA TÂM LÝ** *(giải thích, chừng mực)*:
Suy luận về địa bàn ấy có một nền tảng nghiên cứu riêng, gọi là lập hồ sơ địa lý.
Phương pháp này gắn với nhà tội phạm học Kim Rossmo, người phát triển một công thức ước tính khu vực sinh sống của thủ phạm vào giữa những năm chín mươi.
Ý tưởng cốt lõi là sự suy giảm theo khoảng cách: càng xa nơi quen thuộc của một người, khả năng người đó hành động ở đó càng giảm.
Nhưng ngay sát nhà, khả năng ấy cũng thấp, vì người ta sợ bị hàng xóm nhận ra.
Các nhà nghiên cứu gọi khoảng ấy là vùng đệm.
Phương pháp này được xây dựng chủ yếu cho những chuỗi vụ việc có nhiều địa điểm của cùng một thủ phạm.
Trong vụ này, các địa điểm là nơi bỏ vật chứng, không phải nơi gặp nạn nhân, nên mọi suy luận càng phải thận trọng.
Bản đồ chỉ có thể gợi ý nơi nên tìm, nó không bao giờ chỉ ra được một con người cụ thể.""",
en="""
**PSYCHOLOGIST** *(explaining, measured)*:
That kind of reasoning about place has its own research field, called geographic profiling.
The method is associated with the criminologist Kim Rossmo, who developed a formula in the mid nineteen nineties to estimate where an offender lives.
Its core idea is distance decay: the farther a place is from somewhere a person knows well, the less likely they are to act there.
But right next to home, that likelihood is also low, because people fear being recognized by neighbors.
Researchers call that area the buffer zone.
The method was built mainly for series of incidents with many locations linked to the same offender.
In this case, the locations are where evidence was left, not where the victim was met, so every inference must be even more cautious.
A map can only suggest where to look, it can never point to a specific person.""",
ja="""
**PSYCHOLOGIST** *(説明する、慎重に)*:
こうした場所についての推論には、地理的プロファイリングと呼ばれる独自の研究分野があります。
この手法は犯罪学者キム・ロスモと結びついていて、ロスモは一九九〇年代半ばに、犯人の居住地域を推定する公式を開発しました。
その核となる考え方は距離減衰で、よく知っている場所から遠いほど、そこで行動する可能性は低くなります。
しかし自宅のすぐそばでも、近所の人に気づかれることを恐れるため、その可能性は低くなります。
研究者たちは、その範囲を緩衝地帯と呼んでいます。
この手法は主に、同じ犯人による多くの地点を伴う一連の事件のために作られました。
この事件では、地点は証拠が置かれた場所であって、被害者と出会った場所ではないため、あらゆる推論はより慎重でなければなりません。
地図が示せるのは探すべき場所だけで、特定の人物を指し示すことは決してできません。""")),
(293, 'after', dict(
vi="""Trong các vụ án cũ, có một nguyên tắc mà người trong nghề luôn nhắc nhau.
Vật chứng phải được niêm phong, ghi rõ ai đã cầm, cầm khi nào và cất ở đâu.
Người ta gọi đó là chuỗi lưu giữ vật chứng.
Một mẫu được bảo quản đúng cách có thể chờ hàng chục năm, cho đến khi công nghệ đủ sức đọc nó.
Còn một mẫu đã nhiễm bẩn hay thất lạc thì không công nghệ nào cứu được.
Vì vậy, công việc thầm lặng của người cất giữ hồ sơ hôm qua có thể quyết định một cái tên của ngày mai.""",
en="""In old cases, there is a rule that people in the profession always remind each other of.
Evidence must be sealed, with a clear record of who handled it, when, and where it was stored.
This is called the chain of custody.
A properly preserved sample can wait for decades, until technology is able to read it.
But a sample that has been contaminated or lost cannot be saved by any technology.
So the quiet work of the people who stored the files yesterday may decide a name tomorrow.""",
ja="""古い事件では、この仕事に携わる人たちが互いに繰り返し確認し合う原則があります。
証拠は封印され、誰が、いつ扱い、どこに保管したかを明確に記録しなければなりません。
これを証拠の保管の連鎖と呼びます。
正しく保存された試料は、技術がそれを読み取れるようになるまで、何十年でも待つことができます。
しかし汚染されたり紛失したりした試料は、どんな技術でも救えません。
だからこそ、昨日記録を保管した人たちの地道な仕事が、明日の一つの名前を決めるかもしれないのです。""")),
(331, 'after', dict(
vi="""Có những nghiên cứu tâm lý, bắt đầu từ thí nghiệm của Bluma Zeigarnik năm 1927, cho thấy việc dang dở thường được nhớ lâu hơn việc đã xong.
Hiệu ứng ấy không phải lúc nào cũng xuất hiện, nhưng nó giúp giải thích vì sao một vụ án chưa có hồi kết cứ trở lại trong trí nhớ tập thể.
Sự tò mò tự nó không xấu.
Nó chỉ trở thành vấn đề khi ta quên rằng phía sau mỗi giả thuyết là những con người thật.""",
en="""Some psychological studies, beginning with Bluma Zeigarnik's experiments in nineteen twenty seven, suggest that unfinished tasks are often remembered longer than finished ones.
The effect does not always appear, but it helps explain why a case without an ending keeps returning to collective memory.
Curiosity in itself is not wrong.
It only becomes a problem when we forget that behind every theory there are real people.""",
ja="""一九二七年のブルーマ・ゼイガルニクの実験に始まる心理学の研究の中には、やり残したことの方が、終えたことより長く記憶に残りやすいことを示したものがあります。
この効果はいつも現れるわけではありませんが、結末のない事件がなぜ人々の記憶に何度も戻ってくるのかを説明する助けになります。
好奇心そのものは悪いことではありません。
問題になるのは、一つ一つの仮説の向こうに実在の人々がいることを、私たちが忘れたときだけです。""")),
(349, 'before', dict(
vi="""Gần ba mươi năm đã trôi qua kể từ buổi tối mùa đông ấy.
Những sinh viên cùng thời với cô giờ đã bước vào tuổi trung niên.
Thành phố Nam Kinh cũng đã thay đổi rất nhiều.
Nhưng trong hồ sơ, thời gian như vẫn dừng lại ở tháng một năm 1996.""",
en="""Nearly thirty years have passed since that winter evening.
The students of her generation have now reached middle age.
The city of Nanjing has also changed a great deal.
But in the case file, time seems to have stopped in January 1996.""",
ja="""あの冬の夜から、三十年近くが過ぎました。
彼女と同じ時代の学生たちは、今では中年になっています。
南京の街も、大きく変わりました。
それでも事件の記録の中では、時間は一九九六年一月で止まったままのようです。""")),
(381, 'after', dict(
vi="""Nhà nghiên cứu gia đình Pauline Boss gọi đó là mất mát mơ hồ, khái niệm bà đặt ra từ những năm bảy mươi khi làm việc với gia đình các quân nhân mất tích.
Theo bà, đó là loại mất mát gây căng thẳng nặng nề nhất, vì nó không có một điểm kết thúc rõ ràng.
Bà không khuyên các gia đình cố khép lại, mà học cách sống cùng câu hỏi chưa có lời đáp.
Một ngôi mộ, một nghi lễ, một ngày tưởng niệm, những điều tưởng nhỏ ấy giúp nỗi đau có hình hài.
Như bài báo năm 2016 cho biết, gia đình Ái Thanh thậm chí không có một nơi như thế để tìm về.""",
en="""The family researcher Pauline Boss calls this ambiguous loss, a concept she developed in the nineteen seventies while working with families of soldiers missing in action.
In her view, it is the most stressful kind of loss, because it has no clear ending.
She does not advise families to force closure, but to learn to live with a question that has no answer.
A grave, a ritual, a day of remembrance, these seemingly small things give grief a shape.
As a 2016 report noted, Aiqing's family does not even have such a place to return to.""",
ja="""家族研究者のポーリン・ボスは、これを「あいまいな喪失」と呼びました、一九七〇年代、戦闘中に行方不明となった兵士の家族と向き合う中で生まれた概念です。
ボスによれば、それははっきりとした終わりがないため、最もストレスの大きい喪失です。
ボスは、無理に区切りをつけることではなく、答えのない問いとともに生きることを学ぶよう家族に勧めています。
お墓、儀式、追悼の日、一見小さなそうしたものが、悲しみに形を与えてくれます。
二〇一六年の記事が伝えたように、愛青さんの家族には、そうした帰る場所さえありません。""")),
]
def build(lines, lang):
    out = []
    pos = {n: (w, d[lang]) for n, w, d in ADD}
    for i, l in enumerate(lines, 1):
        if i in pos and pos[i][0] == 'before': out += pos[i][1].split('\n')
        out.append(l)
        if i in pos and pos[i][0] == 'after': out += pos[i][1].split('\n')
    return out
for lang, src, dst in [('vi', B/'kichban_tap54_26122026.md', K/'Tap54/kichban_tap54_29122026.md'), ('en', B/'kichban_tap54_EN.md', K/'Tap54_EN/kichban_tap54_EN.md'), ('ja', B/'kichban_tap54_JA.md', K/'Tap54_JA/kichban_tap54_JA.md')]:
    t = src.read_text(encoding='utf-8'); tail = ''
    if lang == 'vi' and '| Phần thêm' in t: t, tail = t.split('| Phần thêm', 1); tail = '| Phần thêm' + tail
    L = t.rstrip('\n').split('\n'); assert len(L) == 431, (lang, len(L))
    N = build(L, lang); dst.write_text('\n'.join(N) + '\n' + tail, encoding='utf-8'); print(lang, len(L), '->', len(N), dst.name)
old = K / 'Tap54/kichban_tap54_26122026.md'
if old.exists(): old.unlink()   # bản gốc đã ở _cu; chỉ để 1 file kịch bản VI cho script_file()
