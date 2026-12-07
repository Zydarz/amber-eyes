#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 33 — sinh mô tả YouTube (VI / EN / JA) theo khuôn Tập 31 / Tập 32.

Vì sao có file này:
- `02_SAN_XUAT/Ho_So_Toi_Pham/Tap33/mo_ta.txt` cũ là bản RÚT GỌN (không có khối
  "10 chỉ dấu tâm lý" của Tập 31) và khối nguồn còn là ô giữ chỗ ⇒ chặn đăng.
- Bản này: đủ 10 chỉ dấu (theo đúng nội dung kịch bản 240 câu + tài liệu nghiên cứu
  tâm lý của Tập 33), nguồn công khai ĐÃ kiểm tra mở được, có dòng ghi công Higgs
  (QUY_TAC_AUDIO_HIGGS.md §2 — Tập 33 dùng Higgs Audio v3).

Mốc chương: câu thoại ĐẦU TIÊN của mỗi hồi, đọc thẳng từ timeline THÀNH PHẨM
(`.work/timeline_s{,_EN,_JA}_t33.json`) — đúng quy ước `package.act_start_times`,
làm tròn giây như `package.mmss` (A11 #71). KHÔNG gõ tay.

Cổng: len(text) ≤ 5000 (đo trên file thật, A11 #86) · không BOM/NUL ·
JA không chứa chữ chỉ có trong tiếng Trung (bộ CN2JP lấy từ corpus thật) ·
JA không có dấu phẩy Trung Quốc / chữ Hán Quốc · mốc chương khớp timeline.

    py -3 .work/_make_desc_t33.py            # ghi file
    py -3 .work/_make_desc_t33.py --check    # chỉ đo, không ghi
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
sys.path.insert(0, str(Path(__file__).parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _ja_scan_cn_only import CN2JP  # noqa: E402  (bộ chữ Trung -> chữ Nhật, lấy từ corpus thật)

LIMIT = 5000
HIGGS = "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio"

TL_PATH = {
    "vi": R / ".work" / "timeline_s_t33.json",
    "en": R / ".work" / "timeline_s_EN_t33.json",
    "ja": R / ".work" / "timeline_s_JA_t33.json",
}


def mmss(t):
    """mm:ss — LÀM TRÒN giây, y hệt package.mmss (cắt cụt làm chapter rơi vào khoảng đen)."""
    total = int(t + 0.5)
    return f"{total // 60:02d}:{total % 60:02d}"


def act_starts(lang):
    """Mốc bắt đầu mỗi hồi = câu thoại đầu tiên của hồi (package.act_start_times)."""
    tl = json.loads(TL_PATH[lang].read_text(encoding="utf-8"))
    starts = {}
    for it in tl.get("items", []):
        a = it.get("act")
        if a and a not in starts:
            starts[a] = it["start"]
    if not starts:
        raise SystemExit(f"timeline {lang}: không tìm được mốc hồi")
    return starts, tl.get("total")


CH = {}
for _lg in ("vi", "en", "ja"):
    _st, _total = act_starts(_lg)
    CH[_lg] = [mmss(_st[a]) for a in sorted(_st)]
    print(f"[timeline {_lg}] total={_total:.2f}s  ·  " +
          "  ".join(f"H{i + 1} {t}" for i, t in enumerate(CH[_lg])))

# ---------------------------------------------------------------- VI
VI = f"""Tập 33: Hồ Sơ Natascha Kampusch — 3.096 Ngày Dưới Lòng Đất & Ý Chí Sinh Tồn Đánh Bại Thao Túng | Tâm lý học tội phạm: Giải mã 10 chỉ dấu tâm lý & 4 cảnh báo đỏ sinh tồn | Amber eyes

Sáng 2/3/1998, một chiếc xe tải trắng nằm chờ tại góc phố Schrannekgasse, quận Donaustadt, Vienna — nơi được ca ngợi là an toàn nhất thế giới. Cô bé Natascha Kampusch, mười tuổi, vừa được mẹ cho đi bộ một mình đến trường lần đầu, đã biến mất chỉ trong vài phút. 3.096 ngày sau, cô bước ra ánh sáng từ hầm ngầm 5 m² dưới garage ở Strasshof. Kẻ giam cầm — Wolfgang Přiklopil, kỹ sư viễn thông sống trong im lặng ngoại ô — lái xe bỏ trốn rồi tự kết liệu bằng tàu hỏa trong đêm đó, trước khi cảnh sát kịp tới: bị can chưa từng ra tòa.

Amber eyes không khai thác chi tiết bạo lực, mà giải phẫu hồ sơ này bằng khoa học hành vi qua Hệ sinh thái 10 chỉ dấu tâm lý (§A2c):
1. ẢNH HƯỞNG XÃ HỘI: Ảo tưởng an toàn ngoại ô của Vienna sụp đổ khi một đứa trẻ biến mất trên đường đi học; tám năm sau, vụ án buộc cả nước rà soát lại quy trình ứng cứu bắt cóc.
2. VẬT HÓA NẠN NHÂN: Phi nhân hóa (Dehumanization) — cô bé không phải một con người mà là "dự án" dựng từ số không: bị cắt khỏi thế giới, dạy lại từ đầu, thành người hầu tuyệt đối.
3. NGƯỜI THÂN & CHIA NGĂN: Chia ngăn nhận thức (Compartmentalization) — ban ngày là kỹ sư lịch sự, ban đêm là "Chủ nhân" trong hầm ngầm; ngay cạnh nhà, bà cụ 71 tuổi còn ngập ngừng vì sợ cô giẫm thảm cỏ.
4. THÁI ĐỘ TRƯỚC BẢN ÁN: Không có bản án — trước khi tự kết liệu, hắn đưa cho người bạn làm ăn mảnh giấy chỉ có chữ "Mama". Đó là sụp đổ cái tôi ái kỷ (Narcissistic Collapse): hoảng loạn vì mất kiểm soát, không phải ăn năn.
5. TỰ BÀO CHỮA: Ảo tưởng toàn năng nuôi dưỡng suốt tám năm — hắn từng nói "họ sẽ không bắt được tôi sống" — cùng câu chuyện bình thường hoá về công việc, gia đình, người hàng xóm.
6. NGÒI NỔ & ĐIỂM GÃY: Một cuộc gọi bất ngờ giữa trưa ngày 23/08/2006, khi hắn bận rộn, mở ra "cửa sổ cơ hội vàng" để cô chạy thoát.
7. SIGNATURE VS. MO: MO là hầm ngầm cách âm, cửa thép, khóa mật mã; Signature là thứ không đổi được — một người duy nhất có thể làm chứng. Hắn phải giữ cô sống, không chỉ giữ cô im lặng.
8. LEO THANG ẢO TƯỞNG: Tám năm biến cô bé thành "nô lệ hoàn hảo" không phải để giữ con mồi, mà để dựng thế giới nơi hắn là trung tâm — ngưỡng kiểm soát nâng lên từng năm cho tới khi sụp đổ.
9. HÀO QUANG & ĐIỂM MÙ: Hiệu ứng Hào quang (Halo Effect) quanh hình tượng người hàng xóm tử tete cùng điểm mù "thành phố an toàn nhất châu Âu"; khi cô bước ra ánh sáng bình tĩnh, dư luận lại nghi ngờ theo định kiến "nạn nhân hoàn hảo".
10. NẠN NHÂN HỌC & 4 CẢNH BÁO ĐỎ: Cô bác bỏ "Hội chứng Stockholm" — với cô, tìm chút bình thường trong khung của một tội ác là chiến lược sinh tồn, không phải hội chứng. 4 cảnh báo đỏ: an toàn ngoại ô; kiểm soát cưỡng ép; thành kiến bình thường hoá; tự do nội tâm.

⏱ MỐC CHƯƠNG
00:00 Intro
{CH['vi'][0]} Hồi 1 · Sự biến mất bên đường và chiếc bẫy trắng ngoại ô Vienna
{CH['vi'][1]} Hồi 2 · 3.096 ngày dưới hầm ngầm 5 m² và chiến lược sinh tồn kép
{CH['vi'][2]} Hồi 3 · Cửa sổ cơ hội vàng và cuộc đào thoát ngoạn mục
{CH['vi'][3]} Hồi 4 · Sự sụp đổ của ảo tưởng toàn năng và bản án trên đường ray
{CH['vi'][4]} Hồi 5 · Ngọn nến nhân bản và bài học thức tỉnh xã hội

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; mang tính giáo dục, phân tích dưới góc nhìn tâm lý học tội phạm, không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Thông tin dựa trên tư liệu công khai — xem nguồn bên dưới. Bị can tự kết liệu trước khi bị bắt nên không có bản án; kênh tôn trọng suy đoán vô tội, không kết tội hay bôi nhọ ai. Khung tâm lý học giải thích hành vi, không phải chẩn đoán lâm sàng.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ, không phải người thật; lời thoại của Điều tra viên, Chuyên gia và Nhân chứng là lời dựng lại dựa trên tư liệu. Giọng đọc, hình ảnh và âm nhạc được tạo bằng công cụ AI.

📚 NGUỒN THAM KHẢO & ĐỐI CHIẾU
▸ Wikipedia (EN) — Natascha Kampusch — https://en.wikipedia.org/wiki/Natascha_Kampusch
▸ Der Spiegel (28/08/2006) — ngày trốn thoát & người hàng xóm — https://www.spiegel.de/international/spiegel/abduction-in-austria-the-girl-and-the-beast-a-433843.html
▸ The Irish Times (31/08/2006) — lời khai của Ernst Holzapfel — https://www.irishtimes.com/news/kidnapper-s-friend-met-captive-last-month-1.1044743
▸ The Irish Times — bác bỏ "Hội chứng Stockholm" — https://www.irishtimes.com/life-and-style/people/it-s-natural-that-you-would-adapt-to-identify-with-your-kidnapper-1.649682
▸ Der Spiegel (2015) — nghi vấn mảnh giấy "Mama" — https://www.spiegel.de/panorama/justiz/natascha-kampusch-neue-anzeige-wegen-mordes-zum-tod-von-priklopil-a-1079214.html

🆘 Nếu bạn biết một trẻ em đang bị bạo hành, hãy gọi Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7).

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #TamLyToiPham #NataschaKampusch #Priklopil #Vienna #StockholmSyndrome
"""

# ---------------------------------------------------------------- EN
EN = f"""Ep 33: The Natascha Kampusch File — 3,096 Days Underground & the Will to Survive | Criminal Psychology: 10 Psychological Indicators & 4 Survival Red Flags | Amber eyes

On the morning of 2 March 1998, a white van was waiting at the corner of Schrannekgasse in Vienna's Donaustadt district — in a city called the safest place on Earth. Natascha Kampusch, ten, was walking to school alone for the first time; minutes later she was gone. 3,096 days on, she walked out of a 5 m² cellar beneath a garage in Strasshof. Her captor, Wolfgang Priklopil, a quiet technician, fled by car and killed himself by train that night, before police reached him. He was never tried.

Amber eyes does not sensationalize; it dissects this dossier through behavioral science and the 10-Indicator Psychological Ecosystem (§A2c):
1. SOCIAL IMPACT: Vienna's illusion of suburban safety collapsed when a child vanished on her way to school; eight years later the case forced a national review of abduction procedures.
2. OBJECTIFICATION OF VICTIMS: Dehumanization — she was not a person but a "project" built from zero: cut off from the world, re-educated from scratch, made absolutely submissive.
3. FAMILY & COMPARTMENTALIZATION: Cognitive compartmentalization — a polite technician by day, the "Master" in the cellar by night; next door, a 71-year-old woman hesitated to help, fearing the girl would step on her lawn.
4. ATTITUDE TOWARD VERDICT: There was no verdict — before killing himself he handed his business partner a slip of paper reading "Mama". That is a narcissistic collapse: panic at losing control, not remorse.
5. SELF-JUSTIFICATION: A delusion of omnipotence nurtured for eight years — he had told her "they will not catch me alive" — plus a normalized story of job, family and neighbour.
6. TRIGGERS & BREAKING POINTS: An unexpected phone call on the afternoon of 23/08/2006, while he was busy, opened the "golden window of opportunity" for her to run.
7. SIGNATURE VS. MO: MO was the soundproof cellar, steel door and combination lock; the signature was what could not change — a single witness. He had to keep her alive, not just silent.
8. ESCALATION OF DELUSION: Eight years of turning a child into a "perfect slave" was not about keeping prey but about building a world with himself at its centre; the threshold of control rose until it collapsed.
9. HALO EFFECT & BLIND SPOTS: The Halo Effect around the friendly neighbour, plus the blind spot of "Europe's safest city"; when she reappeared composed, public opinion turned to suspicion — the "perfect victim" fallacy.
10. VICTIMOLOGY & 4 SURVIVAL RED FLAGS: She rejected the label "Stockholm syndrome" — for her, finding normality inside a crime is a survival strategy, not a syndrome. 4 red flags: suburban safety; coercive control; the normalcy bias; an inner fortress of freedom.

⏱ CHAPTERS
00:00 Intro
{CH['en'][0]} Act 1 · The Disappearance on the Street & the White Suburban Trap
{CH['en'][1]} Act 2 · 3,096 Days in a 5 m² Cellar & the Dual Survival Strategy
{CH['en'][2]} Act 3 · The Golden Window of Opportunity & the Daring Escape
{CH['en'][3]} Act 4 · The Shattering of Omnipotence & the Verdict on the Railway
{CH['en'][4]} Act 5 · The Solitary Candle & the Societal Lessons of Rebirth

⚠️ DISCLAIMER
• Not suitable for children; intended for educational and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Information is based on public records — see sources below. The suspect killed himself before arrest, so the case never reached a verdict; this channel respects the presumption of innocence and does not intend to accuse or defame anyone. The framework explains behavior, not a clinical diagnosis.
• Owl, Wolf, Fox, Sheep, and Cat are illustrative characters, not real people; dialogue for the Investigator, Expert, and Witness is reconstructed from public records. Voiceover, visuals, and music were made with AI tools.

📚 REFERENCES & VERIFICATION
▸ Wikipedia (EN) — Natascha Kampusch — https://en.wikipedia.org/wiki/Natascha_Kampusch
▸ Der Spiegel (28/08/2006) — the day she escaped — https://www.spiegel.de/international/spiegel/abduction-in-austria-the-girl-and-the-beast-a-433843.html
▸ The Irish Times (31/08/2006) — Holzapfel's statement — https://www.irishtimes.com/news/kidnapper-s-friend-met-captive-last-month-1.1044743
▸ The Irish Times — interview: rejecting "Stockholm syndrome" — https://www.irishtimes.com/life-and-style/people/it-s-natural-that-you-would-adapt-to-identify-with-your-kidnapper-1.649682
▸ Der Spiegel (2015) — doubts over the "Mama" note — https://www.spiegel.de/panorama/justiz/natascha-kampusch-neue-anzeige-wegen-mordes-zum-tod-von-priklopil-a-1079214.html

🆘 If you know a child experiencing abuse or neglect, contact your local child protection helpline (Vietnam: 111, free 24/7).

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #NataschaKampusch #Priklopil #Vienna #StockholmSyndrome
"""

# ---------------------------------------------------------------- JA
JA = f"""第33話：ナターシャ・カンプシュ事件 — 地下の3096日と生還を賭けた意志｜犯罪心理学：10の心理指標と4つの生存レッドフラッグ｜Amber eyes

1998年3月2日の朝、オーストリアの首都ウィーンのドナウシュタット区、シュラネクガッセの角に白い小型トラックが待ち構えていました。世界でもっとも安全な都市の一つと称され続けていた街の、何でもない一朝のことでした。10歳のナターシャ・カンプシュは、その日初めて母に允許されて一人で学校へ向かいます。数分後、彼女は消えました。3096日後、彼女はシュトラスホーフのガレージ地下にある5㎡の地下室から光へと歩み出しました。誘拐したヴォルフガング・プリクロピルは、郊外の住宅で静かに暮らしていた通信技術者である男です。彼はその夜、車を走らせたあと鉄道に身を投げて自死しました。警察が辿り着く前のことです。被告は一度も法廷に立つことなく、この事件は閉じました。

Amber eyesは残虐な細部を餌にせず、「10の心理・行動指標エコシステム（§A2c）」に基づき、行動科学の視点から本事件の深層を解剖します。
1. 社会的影響：ウィーンの「郊外は安全」という幻想は、通学路で消えた子どもの出現によって崩れ去りました。8年のあいだ社会は彼女を死んだものとして扱い続け、この事件は最終的に国全体の児童誘拐の初動手順の見直しを迫りました。
2. 被害者のモノ化：非人間化（Dehumanization）——少女は「人」ではなく、ゼロから作り上げる「プロジェクト」でした。切断し、教え直し、絶対的な従属者に作り変えます。
3. 身内と区画化：認知の区画化（Compartmentalization）——昼間は物腰の良い通信技術者、夜は地下の「主人」。すぐ隣に暮らしていた71歳の老妇人は、彼女が助けを求め窓を叩いても、芝生を踏むことを恐れてためらいました。
4. 判決への態度：判決はありません。鉄道へ身を投じる前に、彼は友人へ「ママ」とだけ書かれた一枚を渡しました。それは自己愛の崩壊（Narcissistic Collapse）——支配権を失うことへの恐慌であって、罪悪感ではありません。
5. 自己正当化：8年にわたって育まれた万能の妄想「奴らは奴らを捕らえられない」という思い込み、そして「不審な点はなかった」という企業・家族・隣人の日常化された物語。
6. 引き金と臨界点：2006年8月23日の昼、予期しない一本の電話が彼の注意を引きつけた瞬間、「黄金の機会の窓」が開いた。
7. シグネチャーと手口（MO）：MOは防音地下室、鋼鉄の扉、暗号錠。シグネチャーは変えられないもの——証人になれるたった一人の存在。彼が彼女を生かしておかねばならなかった理由。
8. 妄想のエスカレーション：8年里、少女を「完璧な奴隷」に変えるのは獲物を守るためではなく、彼を中心とする世界を組み立てるためであり、支配の閾値は年々上がり、やがて一瞬で崩壊した。
9. ハロー効果と盲点：善良な隣人というイメージへのハロー効果と「ヨーロッパでもっとも安全な都市」という盲点。彼女は平静を装って現れ、世論は逆に疑い始めた。「完璧な被害者」という固定観念が、彼女を二次の被害者にした。
10. 被害者学と4つの生存レッドフラッグ：彼女は「ストックホルム症候群」というラベルを拒否しました。「犯罪の枠組みの中で普通さを求めるのは症候群ではなく、生存戦略です」と。4つの警告——郊外の安全という幻想への警戒／強制支配の識別／正常性バイアスの打破／内なる自由の要塞。

⏱ チャプター
00:00 オープニング
{CH['ja'][0]} 第1幕 · 運命の白昼拉致とウィーン郊外の罠
{CH['ja'][1]} 第2幕 · 地下室の3096日と二重精神の生存適応戦略
{CH['ja'][2]} 第3幕 · 黄金の機会の窓と白昼の決死脱出劇
{CH['ja'][3]} 第4幕 · 万能妄想の崩壊と線路上の自死
{CH['ja'][4]} 第5幕 · 一筋のロウソクと人間の尊厳の再生

⚠️ ご視聴にあたっての注意事項
• 本動画はお子様向けではありません。教育目的および犯罪心理学の観点からの分析・解説コンテンツであり、医学的、心理学的、または法的なアドバイスに代わるものではありません。
• 公開記録に基づいて制作されています。被告は逮捕される前に自死したため、判決には至っていません。本チャンネルは無罪推定を尊重し、特定の個人を糾弾・誹謗中傷する意図はありません。心理分析の枠組みは行動を説明するための理論的枠組みであり、実在の人物に対する臨床診断ではありません。
• 登場するキャラクター（フクロウ、オオカミ、キツネ、羊、猫）は演出用の架空のキャラクターです。捜査官・心理学者・証人の発言は公開記録に基づいて構成された再現です。音声、画像、音楽はAIツールを活用して制作されています。

📚 参考文献・照合資料
▸ Wikipedia（英語）— ナターシャ・カンプシュ — https://en.wikipedia.org/wiki/Natascha_Kampusch
▸ Der Spiegel（2006/8/28）— 逃走のその日と隣人の証言 — https://www.spiegel.de/international/spiegel/abduction-in-austria-the-girl-and-the-beast-a-433843.html
▸ The Irish Times（2006/8/31）— エルンスト・ホルツアプフェルの供述 — https://www.irishtimes.com/news/kidnapper-s-friend-met-captive-last-month-1.1044743
▸ The Irish Times — インタビュー「ストックホルム症候群」というラベルの拒否 — https://www.irishtimes.com/life-and-style/people/it-s-natural-that-you-would-adapt-to-identify-with-your-kidnapper-1.649682
▸ Der Spiegel（2015）— 「ママ」と書かれた一枚への疑義 — https://www.spiegel.de/panorama/justiz/natascha-kampusch-neue-anzeige-wegen-mordes-zum-tod-von-priklopil-a-1079214.html

🆘 児童虐待に関する相談窓口
もし虐待を受けている子ども、または虐待の疑いがある子どもに気づいた場合は、児童相談所虐待対応ダイヤル「189（いちはやく）」（通話料無料・24時間対応）へご連絡ください。緊急の場合は110番または119番通報を行ってください。

{HIGGS}

#AmberEyes #TrueCrime #犯罪心理学 #ナターシャ・カンプシュ #ウィーン #ストックホルム症候群 #生存レッドフラッグ #実話事件
"""

JOBS = (
    ("vi", VI, [P / "Tap33" / "mo_ta.txt",
                P / "Tap33" / "xuat_ban" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap33_EN" / "mo_ta.txt",
                P / "Tap33_EN" / "description.txt",
                P / "Tap33_EN" / "description_EN.txt"]),
    ("ja", JA, [P / "Tap33_JA" / "mo_ta.txt",
                P / "Tap33_JA" / "description.txt",
                P / "Tap33_JA" / "description_JA.txt",
                P / "Tap33_JA" / "xuat_ban" / "mo_ta.txt",
                P / "Tap33_JA" / "xuat_ban" / "description.txt"]),
)

# chữ giản thạch Trung Quốc KHÔNG dùng được trong tiếng Nhật (bộ của _qc_ja.py)
SIMPLIFIED = set("罗爱这时说对为后发经过们认识记访许论译调课谁让边远连运达进选适"
                 "钟镇银钱铁错闻队阴阵际难离稳穷灵显惊术极权杀伤药检变儿军农"
                 "产业务员单厂历压厌厉卖齐齿龄龙买卖头鸟亿仅从众优伤价")

check_only = "--check" in sys.argv
fail = False
for lang, txt, outs in JOBS:
    n = len(txt)
    problems = []
    if n > LIMIT:
        problems.append(f"VƯỢT {LIMIT}: {n} ký tự (dư {n - LIMIT})")
    if txt.startswith("\ufeff") or "\x00" in txt:
        problems.append("có BOM / byte NUL")
    if lang == "ja":
        cn = sorted({c for c in txt if c in CN2JP})
        if cn:
            problems.append("chữ chỉ có trong tiếng Trung: "
                            + "".join(cn) + " -> " + "".join(CN2JP[c] for c in cn))
        sim = sorted({c for c in txt if c in SIMPLIFIED})
        if sim:
            problems.append("chữ giản thạch: " + "".join(sim))
        if "，" in txt:
            problems.append(f"dấu phẩy Trung Quốc '，' {txt.count('，')} lần")
        if any("가" <= c <= "힣" for c in txt):
            problems.append("có chữ Hán Quốc (Korean)")
    # mốc chương phải khớp timeline đã đo
    for t in CH[lang]:
        if t not in txt:
            problems.append(f"thiếu mốc chương {t}")
    status = "ĐẠT" if not problems else "TRƯỢT"
    print(f"[{status}] {lang.upper()}: {n} ký tự / {LIMIT}  ·  chapters: "
          + " ".join(CH[lang]))
    for p in problems:
        print("   - " + p)
        fail = True
    if problems or check_only:
        continue
    for o in outs:
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(txt, encoding="utf-8", newline="\n")
        print(f"   -> {o.relative_to(R)}")

print("\nCHƯA GHI (chỉ kiểm)" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trên trước"))
sys.exit(1 if fail else 0)
