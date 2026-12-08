# -*- coding: utf-8 -*-
"""Vá kịch bản EN / JA Tap 36 về đủ 237 câu, khớp 1:1 theo mã câu với bản VI (Florence).

Nguyên tắc: KHÔNG dịch lại toàn bộ. Kịch bản EN/JA sẵn có chỉ BỊ THIẾU câu ở giữa
element (vài câu bị gộp/tách). Script này:
  1. chèn các câu còn thiếu (dịch mới từ VI),
  2. gộp các cặp câu bị tách nhầm,
  3. tách các cặp câu bị gộp nhầm,
theo đúng thứ tự mã câu VI.

Cấu trúc lệnh (mỗi element là list các item, theo thứ tự đích):
  ("old", k)        -> giữ câu thứ k của bản CŨ
  ("new", text)    -> câu dịch mới
  ("merge", i, j)  -> gộp câu i và j (j ngay sau i) thành 1
  ("split", k, a, b) -> tách câu k thành a và b
"""
import json
import os
import shutil
import sys
import datetime

sys.stdout.reconfigure(encoding='utf-8')

WORK = 'D:/TEST/Gax/amber-eyes/.work'

# --------------------------------------------------------------------- EN
EN = {
 '1.06': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('new', "In the aftermath of that psychological shock, the six-year-old Natalino Mele unwittingly redirected the police suspicion squarely onto his own father."),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12)],

 '1.08': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11),
          ('new', "Whenever a case is closed off with a familiar yet fundamentally flawed explanation, the vigilance of an entire society becomes paralyzed in an instant."),
          ('old', 12)],

 '2.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('new', "From the 1974 double homicide of Pasquale Gentilcore and Stefania Pettini to the killings at Scandicci and Calenzano in 1981, the killer always employed the very same method of stealthy approach."),
          ('new', "Notably, in the 1983 Giogoli case, two German victims, Horst Meyer and Jens Rüsch, were murdered inside a small van, demonstrating that the killer struck at vague silhouettes within the vehicle rather than at clearly identified targets."),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12)],

 '2.07': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8),
          ('new', "The Guardoni stalking culture did not merely distort the crime scenes; it also erected a flawless screen shielding the impotence of the entire law enforcement apparatus."),
          ('new', "Thousands of fruitless hours of nocturnal patrol had exhausted the investigators psychologically."),
          ('new', "Meanwhile, the killer calmly returned to his ordinary rhythm, washed his hands clean, and blended back into the crowd as though nothing had ever happened.")],

 '3.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9),
          ('new', "At the Scopeti crime scene, the French tourist Nadine Mauriot and her companion Jean-Michel Kraveichvili were ambushed inside their tent at the edge of the woods."),
          ('new', "Only days later, an anonymous envelope whose letters had been cut out of a magazine was delivered directly to Silvia Della Monica, the magistrate then personally directing the case."),
          ('new', "Inside lay a scrap of fabric accompanied by a horrific piece of evidence cut from the female victim's body, a pathological symbolic provocation the likes of which had never been seen before."),
          ('new', "This brazenness revealed that the killer was no longer satisfied with hiding in the shadows, but had begun to crave the supreme attention of the authorities and the press."),
          ('old', 10), ('old', 11)],

 '3.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12),
          ('new', "In particular, the SAM screening dossier revealed that Pacciani had been sentenced to thirteen years in prison in 1951 for shooting a man dead with a handgun after catching him with his lover by the riverbank."),
          ('new', "At that time, he did not merely take his rival's life but also carried out acts of bodily desecration that revealed an extreme sexual hatred."),
          ('new', "After serving his full sentence, he continued to turn his household into a literal hell, raining savage lashings down upon his wife and daughters."),
          ('new', "These hallmarks of tyrannical domestic violence matched the psychological profile of the predator we were hunting with absolute precision.")],

 '3.05': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10),
          ('new', "The 1989 behavioral analysis dossier by John Douglas and Robert Ressler at Quantico indicated that the perpetrator was a middle-aged man living alone or in a deeply fractured family, holding menial employment and possessing a personal vehicle he used to thread his way along the mountain trails."),
          ('new', "FBI experts concluded that the killer harbored a profound sense of inadequacy, using weaponry and violence as a compensating instrument for his wholesale failure in intimate life."),
          ('new', "Yet the tragedy of the investigation lay in the fact that the FBI's incisive scientific analysis was shelved for years by local investigators out of conservative cultural prejudices."),
          ('new', "They squandered far too much time chasing wild theories of occult cults and elite secret societies instead of focusing on the genuinely pathological figure standing in the middle of ordinary life."),
          ('new', "His sense of inadequacy and unconscious resentment drove him to project his own failure onto young couples, transforming murder into a fantasized act of revenge."),
          ('old', 11), ('old', 12)],

 '4.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12),
          ('new', "The term The Snack Buddies, Compagni di merende in the original Italian, originated in Mario Vanni's naive, evasive reply before the court when questioned about his nebulous relationship with Pacciani."),
          ('new', "Vanni insisted they merely went for snacks, drank a few glasses of red wine, and stroll along the hillsides, deliberately trivializing meetings saturated with criminality."),
          ('new', "But that false mask was quickly torn apart when Giancarlo Lotti decided to break the silence and take the stand as a witness."),
          ('new', "Lotti's confession turned him into a Pentito, an accomplice who turns state's evidence in the terminology of the Italian justice system."),
          ('old', 13), ('old', 14)],

 '4.04': [('merge', 1, 2,
           "I didn't want to be there... swear to God, I never wanted to witness those horrific things..."),
          ('old', 3),
          ('split', 4,
           "Pacciani was terrifying...",
           "He threatened to slaughter me like an animal if I ever breathed a single word."),
          ('old', 5),
          ('new', "The images of those cars in the darkness and the screams of despair clung to me like an endless curse."),
          ('new', "I was afraid of Pacciani, but I feared my own silence even more every time I faced my conscience."),
          ('old', 6), ('old', 7), ('old', 8), ('old', 9)],

 '4.05': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11),
          ('new', "Once he grasped that Pacciani was no longer an omnipotent force capable of sheltering or punishing him, the cognitive architecture of Lotti's mind collapsed entirely."),
          ('new', "The need to shed a moral burden accumulated across decades drove him to seek spiritual release through submitting to justice."),
          ('old', 12)],

 '4.06': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5),
          ('new', "Independent forensic and criminological experts, Carmelo Lavorino among them, repeatedly pointed out major contradictions in Lotti's testimony as well as doubts over evidence extracted during his interrogation."),
          ('old', 6),
          ('new', "Nevertheless, the 2000 ruling of the Court of Cassation closed the door of prosecution against the accomplices, ending a seventeen-year nightmare stretching across the hills of Florence."),
          ('old', 7)],

 '5.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7),
          ('new', "In the hearts and minds of those parents, the greatest torment was the guilt of the protector who could not shield their children from the fangs of the killer."),
          ('new', "Many families carried that anguish and that grievance down into the grave without ever once witnessing a verdict that was completely clear."),
          ('new', "The tragedy of the Monster of Florence became a collective scar, warning future generations about the exorbitant price of complacency and the vulnerabilities lurking within community safety systems."),
          ('old', 8), ('old', 9)],

 '5.03': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7),
          ('new', "Fourth, Recognize and escape from toxic dependency; the lesson of the infernal pact between Pacciani, Vanni, and Lotti shows that manipulators always seek out the weak and slow-witted in order to impose their power and turn them into shields for their own crimes."),
          ('new', "If you notice that you are being drawn into sinister behavior or controlled by fear, seeking help from those with authority is the only path by which you can save your own life and your own dignity."),
          ('old', 8)],

 '5.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5),
          ('new', "Every case that passes through our files leaves behind not merely archival pages, but a stern reminder of our duty to uphold ethical standards and to protect the humanitarian values of society."),
          ('old', 6), ('old', 7)],
}

# --------------------------------------------------------------------- JA
JA = {
 '1.06': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('new', "その恐怖の衝撃を受けた6歳の少年ナターリーノ・メーレは、捜査当局の疑いをおのずから自分の父親へと振り向かせてしまったのです。"),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12)],

 '1.08': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11),
          ('new', "ある事件が、馴染みがありながら本質的に歪んだ説明によって閉じられたとき、社会全体の警戒心は瞬時に麻痺してしまいます。"),
          ('old', 12)],

 '2.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7),
          ('merge', 8, 9,
           "そして、殺人犯が常に夜空に全く月の光がない新月の週末を選んで犯行に及んでいたという、身の毛もよだつ規則性こそが浮き彫りとなったのです。"),
          ('old', 10), ('old', 11), ('old', 12), ('old', 13), ('old', 14), ('old', 15)],

 '2.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4),
          ('merge', 5, 6,
           "この法医学的真実は、1968年の真犯人がこれまで一度も逮捕されていなかったという、耐え難い現実を突きつけました。"),
          ('old', 7),
          ('new', "1974年のパスクアーレ・ジェンティルコーレとステファニア・ペッティーニの二重殺人事件から、1981年のスカンディッチとカレンツァーノでの殺人に至るまで、殺人犯は常にまったく同一の、忍び寄る手口を用いていました。"),
          ('new', "とりわけ1983年のジョゴリ事件では、德国人の二人、ホスト・マイヤーとイェンス・リュッシュが小型ワゴン車内で殺害されたように、犯人は標的を識別するのではなく、車内の薄暗い人影だけを狙って襲撃していたのです。"),
          ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12), ('old', 13)],

 '2.07': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('merge', 7, 8,
           "悪意は奇怪な怪物の姿をして現れるわけではなく、日常の最も平凡で素朴な顔のすぐ後ろに潜んでいるのです。"),
          ('old', 9),
          ('new', "グアルドーニに根ざした尾行文化は、現場を歪めただけでなく、司法機構全体の無力さを覆い隠す完璧な防壁を作り上げていました。"),
          ('new', "闇夜に捧げられた数千時間にも及ぶ無意味な巡回が、捜査員たちの精神を完全に打ち砕きました。"),
          ('new', "その一方、殺人犯は平穏な日常のリズムへ静かに戻り、手を洗い清めて、何も起こっていないかのように人波の中に紛れていました。")],

 '3.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8),
          ('merge', 9, 10,
           "そして、数万件に及ぶ膨大な前歴者リストの中から、捜査線上に一人の男の名が決定的に浮かび上がってきました――ピエトロ・パッチャーニです。"),
          ('new', "スコペティの現場で、フランス人女性旅行者ナディン・モーリオと同行者のジャン＝ミシェル・クラヴェイチヴィリは、森の縁に張られたテントの中で待ち伏せ攻撃されました。"),
          ('new', "わずか数日後、雑誌から切り抜いた文字を貼り付けた無記名の封筒が、当時の専属捜査を直接指揮していた女性検事シルヴィア・デラ・モニカに届けられました。"),
          ('new', "その封筒の中には一切れの布片が入れられ、女性犠牲者の死体から切り取った容赦のない証拠物が添えられていて、それは前例を見ない、病的な象徴としての挑発行為なのです。"),
          ('new', "この無法無天の挙動は、殺人犯が闇に隠れ続けることにはもう満足せず、権威やメディアからの絶大な注目に渇き始めたことを示しています。"),          ('old', 11), ('old', 12)],

 '3.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4),
          ('merge', 5, 6,
           "極めつけは、庭の家庭菜園を掘り起こした際、捜査班が地中から未使用の22口径実包を発見し、その底部にあのHの刻印があったことでした。"),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12), ('old', 13),
          ('new', "とくに、SAM特別捜査班の対象者調査報告書には、パッチャーニが1951年に、恋人と川辺で現場に遭遇した男を拳銃で射殺し、13年の禁固に処されたことが記されています。"),
          ('new', "その当時彼は、恋人の命を奪うだけでなく、性的憎悪を体現する遺体への冒涜行為にも及んでいました。"),
          ('new', "刑期を満了した後も彼は、家庭を妻や娘たちへの容赦ない鞭打ちの地獄へと変え続けました。"),
          ('new', "このような暴君的な家内暴力の痕跡は、我々が追っていた捕食者の心理的肖像と完全に一致していました。")],

 '3.05': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('merge', 7, 8,
           "ゆえに、彼が真実を告白したり、心からの後悔を示したりすることは決してなく、彼の涙は自己憐憫と他者操作のための道具に過ぎないのです。"),
          ('old', 9), ('old', 10), ('old', 11),
          ('new', "クヴァンティコにおけるジョン・ダグラスとロバート・レスラーの1989年の行動分析プロファイルは、犯人を、孤独に暮らすか深く破綻した家族を持つ中年男性であり、肉体労働に就き、山の細道を抜け道として個人用車両で移動する人物だと示していました。"),
          ('new', "FBIの専門家たちは、犯人が深い無力感を抱き、性的生活における全面的失敗を補填する道具として武器と暴力を用いたと結論づけました。"),
          ('new', "しかし捜査の悲劇は、FBIの鋭い科学的分析が、保守的な文化的偏見によって長い間、地方の捜査官に棚上げされていたことにありました。"),
          ('new', "彼らは、日常の中に取り紛れている異常な犯罪者に焦点を当てる代わりに、オカルト教派や上流階層の秘密結社についての無意味な仮説の追跡に多大な時間を費やしていたのです。"),
          ('new', "無力感と無意識の憎悪は彼を自身の失敗を若き恋人たちへ投影させ、殺人を空想的な復讐へと変質させました。"),
          ('old', 12),
          ('merge', 13, 14,
           "そしてそれこそが、後に世間が痛烈な皮肉を込めて呼ぶことになる、「おやつ仲間たち」への扉を開ける鍵となったのです。")],

 '4.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7), ('old', 8), ('old', 9), ('old', 10), ('old', 11), ('old', 12),
          ('new', "「おやつ仲間たち」という語はイタリア語の「Compagni di merende」であり、裁判所でパッチャーニとの曖昧な関係を問われた際にマリオ・ヴァンニが目を伏せて口にした素直で誤魔化し的な答弁に由来しています。"),
          ('new', "ヴァンニは、たった数杯のワインを飲みながら丘の斜面でおやつを食べて歩いただけだと主張し、犯罪に彩られた面会を日常のものとして矮小化しようとしたのです。"),
          ('new', "しかしその偽りの仮面は、ジャンカルロ・ロッティが沈黙を破って証人席に立つことを決意した瞬間、切り裂かれてしまいました。"),
          ('new', "ロッティの自白は彼をイタリアの司法が呼ぶ「ペンティト」、すなわち正義の側に回る共犯者へと変えました。"),
          ('split', 13,
           "しかし、犯罪心理学者たちが最も深く問い直すべき核心は、なぜロッティは後悔したのかという点です。",
           "長年にわたる沈黙を保った共犯者を、どうやって告発へと踏み出させたのかという心理的メカニズムは何だったのか。")],

 '4.04': [('replace', 1,
           "俺はあんな場所に行きたくなかった、あんな恐ろしい光景を本当に見たくなんなかったんだ…"),
          ('old', 2), ('old', 3), ('old', 4), ('old', 5),
          ('new', "闇の中の車のイメージと絶望の叫び声が、果てしない呪縛のようにずっと私に纏わりついていました。"),
          ('new', "私はパッチャーニを恐れていましたが、良心を突き合わせるたびに、自分の沈黙のほうがずっと怖かったのです。"),
          ('old', 6), ('old', 7),
          ('merge', 8, 9,
           "俺がすべてを話したのは、減刑を求めたからではなく、真実を話さなければ俺の魂が恐怖の地獄の業火で燃え尽きてしまうからだったのだ。"),
          ('old', 10)],

 '4.05': [('old', 1), ('old', 2), ('old', 3),
          ('merge', 4, 5,
           "彼の十数年に及ぶ沈黙は、抹殺への恐怖と、現実から逃避するための感情的解離という二つの強固な心理的枷によって維持されていました。"),
          ('old', 6),
          ('merge', 7, 8,
           "第一に、「絶対的権力の影の崩壊」であり、パッチャーニが逮捕され衰弱したことで強圧的支配の鎖が断ち切られ、無条件の服従から解放されたのです。"),
          ('old', 9),
          ('merge', 10, 11,
           "第二に、「累積したモラル・インジュリー（道徳的損傷）」であり、惨劇の記憶は風化することなく、嗜虐的性質を持たないロッティの良心を苛み続けました。"),
          ('old', 12),
          ('merge', 13, 14,
           "そして第三に、「魂の浄化への渇望と司法的生存本能の融合」であり、警察官の粘り強く共感的な聴取に直面し、告白こそが内なる地獄からの唯一の脱出路であると悟ったのです。"),
          ('old', 15),
          ('new', "パッチャーニが自分を防護したり罰したりできる万能の力ではなくなったと悟った瞬間、ロッティの精神の中で分節されていた思考は完全に崩壊しました。"),
          ('new', "数十年にわたって積み重なった道徳的負担を祓い落とす必要は、正義に服従することで精神的救済を求めるように彼を動かしました。"),
          ('old', 16)],

 '4.06': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5),
          ('new', "カルメロ・ラヴォリーノ之类的独立した法医学・犯罪学の専門家たちは、ロッティの供述における重大な矛盾や、取調の過程で導出された証拠への疑義を繰り返し指摘してきました。"),
          ('old', 6),
          ('new', "それとはいえ、2000年のイタリア最高破棄院の判決は、共犯者たちに対する追及の扉を閉ざし、フィレンツェの丘陵に17年にわたって続いた恐怖の連鎖に終止符を打ったのです。"),
          ('old', 7)],

 '5.02': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5), ('old', 6),
          ('old', 7),
          ('new', "父親や母親である者たちの心の奥にある最大の苦痛とは、殺人犯の牙から自分の子供を守れなかった保護者の罪悪感そのものです。"),
          ('new', "多くの家族は、完全に晴れ渡った判決を目にすることもないまま、痛みと憤懑を抱えたまま墓場へと葬られました。"),
          ('new', "フィレンツェの怪物事件は集合的な傷跡となり、自己満足の代償のたかしさと、地域安全システムに潜む穴を後の世代に警告しました。"),
          ('old', 8), ('old', 9)],

 '5.03': [('old', 1),
          ('merge', 2, 3,
           "第一に、「一時のプライバシーのために生命の安全を決して犠牲にしてはならない」ということであり、照明がなく、緊急の脱出経路のない孤立した密閉空間は、捕食者にとって常に最良の狩場となります。"),
          ('old', 4),
          ('merge', 5, 6,
           "第二に、「生存本能が発する直感の警告を絶対に軽視せず、無条件に尊重すること」であり、不可解な不安や息苦しさ、監視されている気配を感じる場所へ足を踏み入れたなら、合理的な理由を探すことなく直ちにその場を離脱してください。"),
          ('old', 7),
          ('merge', 8, 9,
           "第三に、「沈黙の壁を打ち破り、悪意へのあらゆる加担を拒絶すること」であり、ジャンカルロ・ロッティの悲劇的な歩みは、悪への妥協が偽りの安全しかもたらさず、最終的には自己の人格と魂の破滅を招くことを証明しています。"),
          ('old', 10),
          ('new', "第四に、「有害な依存関係を見分け、そこから脱出しなさい」ということであり、パッチャーニ、ヴァンニ、ロッティの間の悪魔の盟約が示しているように、操る者は常に弱い者、鈍い者を探して権力を押しつけ、彼らを自分たちの罪の盾にしようとします。"),
          ('new', "自分が不透明な行為へと引き込まれている、あるいは恐怖によって支配されていることに気づいたとき、権限ある者の助けを求めること만이、自らの命と尊厳を自ら救う唯一の道です。"),
          ('old', 11)],

 '5.04': [('old', 1), ('old', 2), ('old', 3), ('old', 4), ('old', 5),
          ('new', "この一つひとつの事件は、保管される記録の束だけでなく、倫理的な基準を守り、社会の人道的な価値を守るという私たちの責務を厳肃に思い出させます。"),
          ('old', 6), ('old', 7)],
}

PLAN = {'EN': EN, 'JA': JA}


def nwords(text, lang):
    # parse_kichban.py dùng len(p.split()) cho MỌI ngôn ngữ (câu JA không có space
    # => words = 1). Giữ đúng công thức đó để JSON khớp bản .md.
    return len(text.split())


def build(lang):
    src = f'{WORK}/script_tap36_{lang}.json'
    data = json.load(open(src, encoding='utf-8'))
    idx = {el['id']: el for el in data}
    out = []
    report = []
    for el in data:
        eid = el['id']
        if el.get('kind') != 'LOI' or eid not in PLAN[lang]:
            out.append(el)
            continue
        old = el.get('sentences') or []
        items = PLAN[lang][eid]
        new_sents = []
        for it in items:
            op = it[0]
            if op == 'old':
                new_sents.append(dict(old[it[1] - 1]))
            elif op == 'new':
                new_sents.append({'text': it[1]})
            elif op == 'merge':
                # text gộp phải là MỘT câu (một dấu kết câu) vì parser tách câu
                # theo '.'/「。」 + chữ hoa — gộp bằng cách nối chuỗi sẽ bị tách lại.
                new_sents.append({'text': it[3]})
            elif op == 'replace':
                new_sents.append({'text': it[2]})
            elif op == 'split':
                new_sents.append({'text': it[2]})
                new_sents.append({'text': it[3]})
            else:
                raise SystemExit(f'op unknown {op}')
        # chuan hoa id + words + text
        for i, s in enumerate(new_sents, 1):
            s['id'] = f'{eid}#{i}'
            s['text'] = s['text'].strip()
            s['words'] = nwords(s['text'], lang)
        el = dict(el)
        el['sentences'] = new_sents
        el['text'] = ' '.join(s['text'] for s in new_sents)
        out.append(el)
        report.append((eid, len(old), len(new_sents)))
    return data, out, report


def main():
    dry = '--dry' in sys.argv
    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    bdir = f'{WORK}/_cu/t36_scripts_parity_{ts}'
    os.makedirs(bdir, exist_ok=True)
    for lang in ('EN', 'JA'):
        src = f'{WORK}/script_tap36_{lang}.json'
        shutil.copy2(src, os.path.join(bdir, os.path.basename(src)))
    print('backup ->', bdir)
    for lang in ('EN', 'JA'):
        old, new, rep = build(lang)
        n_old = sum(len(e.get('sentences') or []) for e in old)
        n_new = sum(len(e.get('sentences') or []) for e in new)
        print(f'--- {lang}: {n_old} -> {n_new} cau')
        for eid, a, b in rep:
            print(f'    {eid}: {a} -> {b}')
        if dry:
            continue
        dst = f'{WORK}/script_tap36_{lang}.json'
        with open(dst, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(new, f, ensure_ascii=False, indent=1)
        print('   wrote', dst, os.path.getsize(dst), 'bytes')


if __name__ == '__main__':
    main()
