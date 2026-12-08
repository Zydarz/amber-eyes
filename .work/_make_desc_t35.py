#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 35 — mô tả YouTube VI / EN / JA theo khuôn Tập 34 (mo_ta*.txt bản 06/12/2026).

Khuôn: tiêu đề | Amber eyes · 2 đoạn mở · 10 chỉ dấu (§A2c) · MỐC CHƯƠNG · LƯU Ý ·
NGUỒN (nhóm ▸) + đường dây hỗ trợ · ghi công Higgs (QUY_TAC_AUDIO_HIGGS §2) · hashtag.

Mọi dữ kiện trong mô tả đều đối chiếu được với nguồn công khai (kiểm chứng 07/12/2026,
link trong khối nguồn; tất cả trả HTTP 200). Tên riêng trong video là bản Việt hóa của
các bị can/nạn nhân trong hồ sơ — ghi rõ ở khối "ghi chú đối chiếu tên".
Mốc chương = câu thoại đầu mỗi hồi trong timeline thành phẩm (package.act_start_times,
làm tròn như package.mmss).

    py -3 .work/_make_desc_t35.py            # kiểm + sao lưu + ghi
    py -3 .work/_make_desc_t35.py --check    # chỉ kiểm
"""
import json
import shutil
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
W = R / ".work"
P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
sys.path.insert(0, str(W))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _ja_scan_cn_only import CN2JP  # noqa: E402

LIMIT = 5000
HIGGS = "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio"
BACKUP = W / "_cu" / "t35_desc_20261207"


def mmss(t):
    total = int(t + 0.5)
    return f"{total // 60:02d}:{total % 60:02d}"


def chapters(name):
    tl = json.loads((W / name).read_text(encoding="utf-8"))
    st = {}
    for it in tl["items"]:
        a = it.get("act")
        if a and a not in st:
            st[a] = it["start"]
    return [mmss(st[a]) for a in sorted(st)]


CH = {"vi": chapters("timeline_s_t35.json"),
      "en": chapters("timeline_s_EN_t35.json"),
      "ja": chapters("timeline_s_JA_t35.json")}
for k, v in CH.items():
    print(f"[timeline {k}] " + " ".join(v))

SRC = {
    "vlex": "https://vlex.hk/vid/hksar-v-chan-man-862567353",
    "abc": "https://abcnews.com/International/story?id=81992&page=1",
    "scmp1": "https://www.scmp.com/article/329296/gang-did-not-plan-kill-woman",
    "scmp2": "https://www.scmp.com/article/410629/hello-kitty-killers-fight-convictions",
    "scmp3": "https://www.scmp.com/article/434497/appeals-door-shuts-hello-kitty-killers",
    "scmp4": "https://www.scmp.com/article/447538/sentencing-last-hello-kitty-killers",
    "wiki": "https://en.wikipedia.org/wiki/Hello_Kitty_murder_case",
    "cc": "https://crimecases.in/post/fan-man-yee-and-the-hello-kitty-case",
    "hot": "http://tongdai111.vn/",
}

# ---------------------------------------------------------------- VI
VI = f"""Hồ Sơ Vụ Án Hello Kitty — Tâm Lý Bầy Đàn & Bước Thang Phi Nhân Hóa Nạn Nhân Tại Hồng Kông (1999) | Amber eyes

Tháng 3/1999, Phàn Mẫn Nghi — nhân viên nhà hàng gần hai mươi ba tuổi và mẹ đơn thân của một đứa trẻ — bị bắt cóc tại ở Lai Yiu, Kwai Chung, rồi bị giam giữ gần một tháng trong căn hộ tầng ba số 31 đường Granville, Tiêm Sa Chủy. Căn hộ lộ ra khi thiếu nữ vị thành niên A Phương — bị lôi kéo vào vụ trộm ví của Trần Văn Nhạc — tự bước vào đồn cảnh sát Cửu Long. Trong đó, bên cạnh hài cốt, cảnh sát tìm thấy một con thú nhồi bông Hello Kitty hình nàng tiên cá: hộp sọ của nạn nhân được khâu vào bên trong.

Ba người đàn ông — Trần Văn Nhạc (34), Lương Thắng Tổ (27) và Lương Vĩ Luân (21) — cùng chịu trách nhiệm bắt giữ, hành hạt và phân rã thi thể. Mở đầu là một món nợ vài nghìn đô la Hồng Kông trong thế giới tín dụng đen của băng Hòa Thắng Hòa. Phiên xét xử kéo dài sáu tuần, bắt đầu ngày 20/10/2000. Ngày 21/11/2000, bồi thẩm đoàn bác bỏ tội giết người có chủ đích nhưng kết tội các bị cáo về tội ngộ sát trong tình tiết tăng nặng, cùng giam giữ trái pháp luật và ngăn cản việc chôn cất thi thể hợp pháp. Ngày 6/12/2000, Thẩm phán Peter Nguyễn tuyên tù chung thân cho cả ba, với thời hạn tối thiểu 20 năm trước khi xét ân xá.

Amber eyes giải phẫu hồ sơ qua Hệ sinh thái 10 chỉ dấu tâm lý & hành vi:
1. ẢNH HƯỞNG XÃ HỘI: vụ án chấn động Hồng Kông; đường Granville trở thành một địa chỉ của tội ác trong ký ức đô thị.
2. VẬT HÓA NẠN NHÂN: nạn nhân bị gọi bằng danh từ và bị tước nhân phẩm trước khi bị hại — bước mở đầu của phi nhân hóa.
3. CHIA NGĂN NHẬN THỨC: kẻ phạm tội sống hai cuộc đời tách biệt — bảo kê quán bar về nhà, bên trong căn hộ là một thế giới khác.
4. KẺ YẾU BỊ DÙNG: một tay bảo kê và một thiếu nữ vị thành niên cùng tham gia — mô hình "người yếu thế bị lôi kéo".
5. ÁP LỨC NHÓM & TƯ DUY NHẤT QUYẾN: đàn em không dám phản kháng vì sợ chính nhóm sẽ trừng phạt mình.
6. TRÌNH TỰ TĂNG CƯỜNG: từ bắt giữ → đòi nợ → tra tấn → giết; mỗi bước đều được chuẩn hoá như việc làm bình thường.
7. BẤT ĐỒNG CẢM: tiếng van xin yếu ớt không còn chạm được tới lương tâm của nhóm.
8. NHÂN CHỨNG VỊ THÀNH NIÊN: cô bé 14 tuổi bị đẩy vào vụ, rồi phải tự khai về chính những gì mình đã làm.
9. RANH GIỚI PHÁP LÝ: tuyệt án giết người nhưng vẫn tù chung thân — bản án phản ánh giới hạn của bằng chứng còn lại.
10. BÀI HỌC 3 CẢNH BÁO ĐỎ: (1) tín dụng đen là cửa ngõ của bạo lực; (2) im lặng của cư dân là tiếp tay cho tội ác; (3) một lời khai kịp thời có thể cứu cả một vụ án.

⏱ MỐC CHƯƠNG
00:00 Intro
{CH['vi'][0]} Hồi 1 · Bóng tối sau ánh đèn Tiêm Sa Chủy và lời thú nhận của nhân chứng 14 tuổi
{CH['vi'][1]} Hồi 2 · Món nợ nhỏ thành cạm bẫy kiểm soát cưỡng chế và băng đảng Hòa Thắng Hòa
{CH['vi'][2]} Hồi 3 · Leo thang phi nhân hóa nạn nhân và sụp đổ cái tôi trong nhóm
{CH['vi'][3]} Hồi 4 · Phiên tòa 2000, phiên tái thẩm 2004 và bản án của tòa
{CH['vi'][4]} Hồi 5 · Dư chấn đô thị, hiệu ứng người ngoài cuộc và 3 bài học sinh tồn

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; mang tính giáo dục, phân tích dưới góc nhìn tâm lý học tội phạm, không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Dựa trên tư liệu công khai (hồ sơ tòa án, báo chí). Khung tâm lý học giải thích hành vi, không phải chẩn đoán lâm sàng; kênh không nhằm kết tội, bôi nhọ hay cổ suý ai.
• Cú, Sói, Cáo, Cừu là nhân vật minh hoạ; lời Điều tra viên, Chuyên gia, Nhân chứng được dựng lại từ tư liệu. Giọng đọc, hình ảnh, âm nhạc tạo bằng công cụ AI.

📚 NGUỒN THAM KHẢO
Đối chiếu với bản án Tòa án Tối cao Hồng Kông và hồ sơ báo chí:

▸ Hồ sơ tòa án
• Tòa án Tối cao Hồng Kông — HKSAR v Chan Man Lok and Another (CACC 522/2000), phán quyết 15/8/2003 — {SRC['vlex']}
▸ Bản án & kết án
• ABC News (6/12/2000) — Ba nghi can "Hello Kitty" bị tù chung thân — {SRC['abc']}
• South China Morning Post (18/10/2000) — Lời khai của nhân chứng A Phương tại tòa — {SRC['scmp1']}
• South China Morning Post (27/3/2003) — Ba nghi can kháng cáo tại Tòa Phúc thẩm — {SRC['scmp2']}
• South China Morning Post (13/11/2003) — Tòa Khúc Thịnh bác đơn kháng cáo cuối cùng — {SRC['scmp3']}
• South China Morning Post (9/3/2004) — Kết án 18 năm cho bị cáo cuối cùng — {SRC['scmp4']}
▸ Hồ sơ tổng hợp
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ Đường dây hỗ trợ
• Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7) — {SRC['hot']}

{HIGGS}

#AmberEyes #TrueCrime #HongKong #HelloKitty #TamLyToiPham #HoSoToiPham #CriminalPsychology #TsimShaTsui
"""

# ---------------------------------------------------------------- EN
EN = f"""The Hello Kitty Case — Gang Psychology & the Escalation of Dehumanization in Hong Kong (1999) | Amber eyes

In March 1999, Fan Man-yee — a 23-year-old nightclub hostess and the mother of a young son — was abducted from her flat in Lai Yiu, Kwai Chung, and held for almost a month in a third-floor flat at 31 Granville Road, Tsim Sha Tsui. The flat was exposed when a 14-year-old girl, A Fong, who had been drawn into the theft of Chan Man-lok's wallet, walked into a Yau Ma Tei police station on her own. Inside, investigators found a large Hello Kitty mermaid plush toy with the victim's skull sewn inside it.

Three men — Chan Man-lok (34), Leung Shing-cho (27) and Leung Wai-lun (21) — were charged with the abduction, the assault and the dismemberment. What set it off was a small debt of a few thousand Hong Kong dollars in the black-credit world of the Wo Shing Wo triad. The trial ran for six weeks from 20 October 2000. On 21 November 2000 the jury acquitted them of intentional murder but convicted them of manslaughter with aggravated circumstances, false imprisonment and preventing the lawful burial of a corpse. On 6 December 2000 Justice Peter Nguyen sentenced all three to life imprisonment, with no review for parole for twenty years.

Amber eyes dissects this dossier through 10 Core Psychological & Behavioral Indicators:
1. SOCIAL IMPACT: the case shook Hong Kong; Granville Road became an address of crime in the city's memory.
2. OBJECTIFICATION OF THE VICTIM: she was reduced to a label and stripped of her personhood before she was harmed — the opening step of dehumanization.
3. COMPARTMENTALIZATION: the offenders lived two lives — bouncer by day, a different world behind the flat's door.
4. THE WEAK USED AS AN ACCESSORY: a triad bouncer and a teenage girl took part together — the grooming of someone vulnerable.
5. GROUPTHINK & UNANIMITY PRESSURE: the younger men could not rebel, fearing punishment from their own group.
6. ESCALATION: abduction → debt collection → torture → killing, with every step normalised as routine.
7. EMPATHY COLLAPSE: a weak plea for help no longer reached the group's conscience.
8. THE TEENAGE WITNESS: a 14-year-old was pulled into the case and then had to testify about her own part in it.
9. THE LEGAL LIMIT: an acquittal on murder yet life sentences — the verdict mirrors how little forensic proof survived.
10. VICTIMOLOGY & 3 RED FLAGS: (1) black credit is a gateway to violence; (2) neighbours who stay silent are accomplices; (3) one timely statement can save a whole case.

⏱ CHAPTERS
00:00 Intro
{CH['en'][0]} Act 1 · The Neon Shadows of Tsim Sha Tsui & a 14-Year-Old Witness's Confession
{CH['en'][1]} Act 2 · A Small Debt Becomes a Coercive Trap & the Kowloon Gang
{CH['en'][2]} Act 3 · The Escalation of Dehumanization & the Collapse of the Self
{CH['en'][3]} Act 4 · The 2000 Trial, the 2004 Appeal & the Judgment of the Court
{CH['en'][4]} Act 5 · The Aftermath, the Bystander Effect & 3 Survival Lessons

⚠️ DISCLAIMER
• Not suitable for children; for education and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Based on public records (court filings, journalism). Psychological frameworks explain behavior, not a clinical diagnosis; no intent to defame or glorify anyone.
• Owl, Wolf, Fox and Sheep are illustrative characters; Investigator, Psychologist and Witness dialogue is reconstructed from records. Voice, visuals and music were made with AI tools.

📚 REFERENCES
Cross-checked against the Hong Kong Court of Appeal judgment and news archives:

▸ Court record
• Hong Kong Court of Appeal — HKSAR v Chan Man Lok and Another (CACC 522/2000), judgment of 15 August 2003 — {SRC['vlex']}
▸ Verdict & Sentencing
• ABC News (6 Dec 2000) — Life for the "Hello Kitty" trio — {SRC['abc']}
• South China Morning Post (18 Oct 2000) — The witness A Fong takes the stand — {SRC['scmp1']}
• South China Morning Post (27 Mar 2003) — The trio fight their convictions at the Appeal Court — {SRC['scmp2']}
• South China Morning Post (13 Nov 2003) — The Court of Final Appeal shuts the door — {SRC['scmp3']}
• South China Morning Post (9 Mar 2004) — Sentencing for the last of the Hello Kitty killers — {SRC['scmp4']}
▸ Case files
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ Support Hotlines
• National Child Protection Hotline 111 (Vietnam, free 24/7) — {SRC['hot']}

{HIGGS}

#AmberEyes #TrueCrime #HongKong #HelloKitty #CriminalPsychology #HoSoToiPham #TsimShaTsui
"""

# ---------------------------------------------------------------- JA
JA = f"""第35話：ハローキティ事件 — 群衆心理と非人間化のエスカレーション（香港・1999年） | Amber eyes

1999年3月、23歳のナイトクラブホステスで、小さな子どもの母親でもある Fan Man-yee（范敏儀）は、葵涌の麗都マンションから拉致され、尖沙咀グランビルロード31号3階のアパートへ連れ込まれました。そこで約1か月間、監禁されました。事件が表面化したのは、Chan Man-lok（陳文楽）の財布を盗む件に関与していた14歳の少女 A Fong（劉明芳）が、油麻地警察署に自分で出頭したことです。遺体が見つかった部屋には、大きなハローキティの人魚ぬいぐるみがあり、そのぬいぐるみの中に被害者の頭蓋骨が縫われていました。

三人の男 — Chan Man-lok（34歳）、Leung Shing-cho（27歳）、Leung Wai-lun（21歳） — は拉致、拷問、遺体の分割に関与しました。引き金になったのは、Wo Shing Wo（ワ・シン・ワー）三合会の闇金融における、数千香港ドルに及ぶ小さな借金でした。裁判は2000年10月20日から6週間続き、11月21日に陪審団は故意殺人を無罪としつつ加重情状殺人、不法拘禁、遺体の合法埋葬の阻止で有罪と判定しました。12月6日、Peter Nguyen判事は三人全員に終身刑、20年の経過措置を課しました。

Amber eyes独自の「10の心理・行動指標（§A2c）」で本事件を徹底解剖します：
1. 社会的衝撃：事件は香港社会に大きな衝撃を与え、グランビルロードは都市の記憶に残る犯罪場所となった。
2. 被害者の対象化：被害者は害を加えられる前に名前を失い、存在を剥ぎ取られた — 非人間化の最初の段階。
3. 心の区画化：加害者は二面性を持ち、夜の仕事と白日の生活を切り離していた。
4. 弱い者の利用：組織の幹部と未成年の少女が連携し、支配される側が巻き込まれた。
5. 集団圧力と画一性：従兄弟に反発できなかった理由は、自分たちの集団に罰せられる恐怖だった。
6. エスカレーション：拉致、借金取り立て、拷問、殺害へ。すべてが通常業務として感覚化された。
7. 共感の崩壊：弱い叫び声は集団の良心に届かなくなった。
8. 未成年の証人：14歳の少女は事件に巻き込まれ、自分の行為を証言する立場に立った。
9. 法の限界：殺人は無罪となりながら終身刑 — 残る証拠の限界を判決が示している。
10. 被害者学と3つのレッドフラッグ：①闇金融は暴力への入口 ②沈黙する隣人は共犯 ③適時の証言は一件の事件を救う。

⏱ チャプター
00:00 Intro
{CH['ja'][0]} 第1幕 · 尖沙咀のネオンと影、14歳の証人の告白
{CH['ja'][1]} 第2幕 · 小さな借金と強制統制の罠、九龍西のグループ
{CH['ja'][2]} 第3幕 · 非人間化のエスカレーションと自己の崩壊
{CH['ja'][3]} 第4幕 · 2000年の裁判、2004年の再審と判決
{CH['ja'][4]} 第5幕 · 残る爪跡、傍観者効果、そして3つの生き残り教訓

⚠️ ご注意
• お子様向けの視聴には適していません。犯罪心理学の視点からの教育・分析を目的としており、医療・心理・法律上の助言に代わるものではありません。
• 公開資料（裁判記録・報道資料）に基づいています。心理学の枠組みは行動を説明するためのものであり、臨床診断ではありません。当チャンネルは特定の個人を誹謗中傷、断罪、または美化する意図はありません。
• フクロウ、オオカミ、キツネ、ヒツジは解説用の架空のキャラクターです。捜査官、専門家、証言者の発言は公開資料をもとに再構成したものです。音声、画像、音楽はAIツールを使用して制作されています。

📚 参考文献・出典
香港の控訴法院の判決および報道記録と照合しています：

▸ 裁判記録
• 香港控訴法院 — HKSAR v Chan Man Lok and Another（CACC 522/2000、2003年8月15日判決）— {SRC['vlex']}
▸ 判決と量刑
• ABC News（2000年12月6日）— 「ハローキティ」判決で3名に終身刑 — {SRC['abc']}
• South China Morning Post（2000年10月18日）— 証人 A Fong の法廷証言 — {SRC['scmp1']}
• South China Morning Post（2003年3月27日）— 控訴法院で3名が有罪を争う — {SRC['scmp2']}
• South China Morning Post（2003年11月13日）— 最高裁が上訴を却下 — {SRC['scmp3']}
• South China Morning Post（2004年3月9日）— 最後の被告の執行 — {SRC['scmp4']}
▸ 事件ファイル
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料）— {SRC['hot']}

{HIGGS}

#AmberEyes #TrueCrime #香港 #ハローキティ事件 #犯罪心理学 #事件ファイル
"""


# ---------------------------------------------------------------- khối nguồn riêng (package.py đọc)
SRC_VI = f"""Đối chiếu với bản án Tòa án Tối cao Hồng Kông và hồ sơ báo chí:

▸ Hồ sơ tòa án
• Tòa án Tối cao Hồng Kông — HKSAR v Chan Man Lok and Another (CACC 522/2000), phán quyết 15/8/2003 — {SRC['vlex']}
▸ Bản án & kết án
• ABC News (6/12/2000) — Ba nghi can "Hello Kitty" bị tù chung thân — {SRC['abc']}
• South China Morning Post (18/10/2000) — Lời khai của nhân chứng A Phương tại tòa — {SRC['scmp1']}
• South China Morning Post (27/3/2003) — Ba nghi can kháng cáo tại Tòa Phúc thẩm — {SRC['scmp2']}
• South China Morning Post (13/11/2003) — Tòa Khúc Thịnh bác đơn kháng cáo cuối cùng — {SRC['scmp3']}
• South China Morning Post (9/3/2004) — Kết án 18 năm cho bị cáo cuối cùng — {SRC['scmp4']}
▸ Hồ sơ tổng hợp
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ Đường dây hỗ trợ
• Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7) — {SRC['hot']}"""

SRC_EN = f"""Cross-checked against the Hong Kong Court of Appeal judgment and news archives:

▸ Court record
• Hong Kong Court of Appeal — HKSAR v Chan Man Lok and Another (CACC 522/2000), judgment of 15 August 2003 — {SRC['vlex']}
▸ Verdict & Sentencing
• ABC News (6 Dec 2000) — Life for the "Hello Kitty" trio — {SRC['abc']}
• South China Morning Post (18 Oct 2000) — The witness A Fong takes the stand — {SRC['scmp1']}
• South China Morning Post (27 Mar 2003) — The trio fight their convictions at the Appeal Court — {SRC['scmp2']}
• South China Morning Post (13 Nov 2003) — The Court of Final Appeal shuts the door — {SRC['scmp3']}
• South China Morning Post (9 Mar 2004) — Sentencing for the last of the Hello Kitty killers — {SRC['scmp4']}
▸ Case files
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ Support Hotlines
• National Child Protection Hotline 111 (Vietnam, free 24/7) — {SRC['hot']}"""

SRC_JA = f"""香港の控訴法院の判決および報道記録と照合しています：

▸ 裁判記録
• 香港控訴法院 — HKSAR v Chan Man Lok and Another（CACC 522/2000、2003年8月15日判決）— {SRC['vlex']}
▸ 判決と量刑
• ABC News（2000年12月6日）— 「ハローキティ」判決で3名に終身刑 — {SRC['abc']}
• South China Morning Post（2000年10月18日）— 証人 A Fong の法廷証言 — {SRC['scmp1']}
• South China Morning Post（2003年3月27日）— 控訴法院で3名が有罪を争う — {SRC['scmp2']}
• South China Morning Post（2003年11月13日）— 最高裁が上訴を却下 — {SRC['scmp3']}
• South China Morning Post（2004年3月9日）— 最後の被告の執行 — {SRC['scmp4']}
▸ 事件ファイル
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料）— {SRC['hot']}"""

TBL_VI = f"""| Câu | Dữ kiện | Nguồn | |
|---|---|---|---|
| `1.02#1` | Nạn nhân Phàn Mẫn Nghi, 23 tuổi, nhân viên nhà hàng, mẹ đơn thân | {SRC['wiki']} | ✅ |
| `1.02#2` | Bắt cóc ngày 17/3/1999 tại Lai Yiu, Kwai Chung | {SRC['wiki']} | ✅ |
| `1.04#1` | Nhân chứng A Phương (Lau Ming-fong) tự đến đồn cảnh sát Cửu Long năm 1999 | {SRC['scmp1']} | ✅ |
| `1.06#2` | Bầu trời được khâu vào thú nhồi bông Hello Kitty hình nàng tiên cá | {SRC['wiki']} | ✅ |
| `2.04#1` | Trần Văn Nhạc (Chan Man-lok) đòi nợ thuê, bảo kê quán bar, thuộc băng Hòa Thắng Hòa | {SRC['wiki']} | ✅ |
| `2.04#2` | Lương Thắng Tổ (Leung Shing-cho) và Lương Vĩ Luân (Leung Wai-lun) | {SRC['scmp2']} | ✅ |
| `2.07#1` | Món nợ vài nghìn đô la Hồng Kông | {SRC['scmp1']} | ✅ |
| `3.02#1` | Phi nhân hóa nạn nhân theo mô hình Bandura | https://en.wikipedia.org/wiki/Bandura%27s_social_cognitive_theory | ✅ |
| `4.04#1` | Phiên tòa bắt đầu 20/10/2000, kéo dài sáu tuần | {SRC['abc']} | ✅ |
| `4.05#1` | Ngày 21/11/2000 bồi thẩm đoàn bác bỏ tội giết người, kết tội ngộ sát | {SRC['scmp2']} | ✅ |
| `4.05#2` | Ngày 6/12/2000 Thẩm phán Peter Nguyễn tuyên tù chung thân, tối thiểu 20 năm | {SRC['abc']} | ✅ |
| `4.08#1` | Lương Thắng Tổ kháng cáo, bản án bị hủy, tái thẩm 2004, nhận tội ngộ sát, 18 năm tù | {SRC['scmp4']} | ✅ |
| `4.08#2` | Trần Văn Nhạc và Lương Vĩ Luân bị Tòa Khúc Thịnh bác đơn kháng cáo | {SRC['scmp3']} | ✅ |
"""

TBL_EN = f"""| Câu | Dữ kiện | Nguồn | |
|---|---|---|---|
| `1.02#1` | Fan Man-yee, 23, nightclub hostess, mother of a young son | {SRC['wiki']} | ✅ |
| `1.02#2` | Abducted 17 March 1999 from Lai Yiu, Kwai Chung | {SRC['wiki']} | ✅ |
| `1.04#1` | Witness A Fong (Lau Ming-fong) reported to Yau Ma Tei police | {SRC['scmp1']} | ✅ |
| `1.06#2` | The skull was sewn inside a Hello Kitty mermaid plush | {SRC['wiki']} | ✅ |
| `2.04#1` | Chan Man-lok, bouncer and debt collector tied to the Wo Shing Wo triad | {SRC['wiki']} | ✅ |
| `2.04#2` | Leung Shing-cho and Leung Wai-lun | {SRC['scmp2']} | ✅ |
| `2.07#1` | The triggering debt was a few thousand Hong Kong dollars | {SRC['scmp1']} | ✅ |
| `4.04#1` | Trial opened 20 October 2000 and ran six weeks | {SRC['abc']} | ✅ |
| `4.05#1` | On 21 November 2000 the jury acquitted of murder and convicted of manslaughter | {SRC['scmp2']} | ✅ |
| `4.05#2` | On 6 December 2000 Justice Peter Nguyen sentenced life, minimum 20 years | {SRC['abc']} | ✅ |
| `4.08#1` | Leung Shing-cho's conviction quashed, retrial 2004, 18 years after pleading guilty | {SRC['scmp4']} | ✅ |
| `4.08#2` | Chan Man-lok and Leung Wai-lun refused leave by the Court of Final Appeal | {SRC['scmp3']} | ✅ |
"""

TBL_JA = f"""| Câu | Dữ kiện | Nguồn | |
|---|---|---|---|
| `1.02#1` | 被害者 Fan Man-yee（樊敏儀）、23歳、 Royale ホステス、子の母 | {SRC['wiki']} | ✅ |
| `1.02#2` | 1999年3月17日、葵涌麗都で拉致 | {SRC['wiki']} | ✅ |
| `1.04#1` | 証人 A Fong（劉明芳）が油麻地警察署に出頭 | {SRC['scmp1']} | ✅ |
| `1.06#2` | 頭蓋骨がハローキティ人魚ぬいぐるみに縫 い 込 まれて いた | {SRC['wiki']} | ✅ |
| `2.04#1` | Chan Man-lok は和勝和の関係者で/security 担当と 借金 取り立て | {SRC['wiki']} | ✅ |
| `4.04#1` | 2000年10月20日開始、6週間の裁判 | {SRC['abc']} | ✅ |
| `4.05#1` | 11月21日、陪審 団 は 故意 殺人 を 無罪、加重 殺人 で 有罪 | {SRC['scmp2']} | ✅ |
| `4.05#2` | 12月6日、Peter Nguyen 判事 が 終身 刑、20年の 経過 措置 | {SRC['abc']} | ✅ |
| `4.08#1` | 2004年の再審で有罪を認め、18年 | {SRC['scmp4']} | ✅ |
| `4.08#2` | 最高裁が Chan Man-lok と Leung Wai-lun の上訴 を 却下 | {SRC['scmp3']} | ✅ |
"""

JOBS = [
    ("vi", VI, [P / "Tap35" / "mo_ta.txt",
                P / "Tap35" / "xuat_ban" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap35_EN" / "mo_ta_EN.txt",
                P / "Tap35_EN" / "description_EN.txt",
                P / "Tap35_EN" / "xuat_ban" / "description.txt",
                P / "Tap35_EN" / "xuat_ban" / "mo_ta.txt"]),
    ("ja", JA, [P / "Tap35_JA" / "mo_ta_JA.txt",
                P / "Tap35_JA" / "description_JA.txt",
                P / "Tap35_JA" / "xuat_ban" / "description.txt",
                P / "Tap35_JA" / "xuat_ban" / "mo_ta.txt"]),
]

SRC_FILES = [
    (P / "Tap35" / "nguon_mo_ta.txt", SRC_VI),
    (P / "Tap35" / "nguon_tham_khao.md", TBL_VI),
    (P / "Tap35" / "xuat_ban" / "nguon_tham_khao.md", TBL_VI),
    (P / "Tap35_EN" / "nguon_mo_ta_EN.txt", SRC_EN),
    (P / "Tap35_EN" / "nguon_tham_khao_EN.md", TBL_EN),
    (P / "Tap35_JA" / "nguon_mo_ta_JA.txt", SRC_JA),
    (P / "Tap35_JA" / "nguon_tham_khao_JA.md", TBL_JA),
]

SIMPLIFIED = set("罗爱这时说对为后发经过们认识记访许论译调课谁让边远连运达进选适"
                 "钟镇银钱铁错闻队阴阵际难离稳穷灵显惊术极权杀伤药检变儿军农"
                 "产业务员单厂历压厌厉卖齐齿龄龙买卖头鸟亿仅从众优伤价")
BAN = ("99%", "99 %", "ninety-nine", "mất bàn tay phải", "right hand")

check_only = "--check" in sys.argv
fail = False
for lang, txt, outs in JOBS:
    problems = []
    if len(txt) > LIMIT:
        problems.append(f"VƯỢT {LIMIT}: {len(txt)} ký tự")
    if "﻿" in txt or "\x00" in txt:
        problems.append("có BOM / NUL")
    if HIGGS not in txt:
        problems.append("thiếu ghi công Higgs")
    if txt.count("http") < 7:
        problems.append("thiếu link nguồn")
    for b in BAN:
        if b.lower() in txt.lower():
            problems.append(f"chứa dữ kiện chưa có nguồn: {b}")
    if lang == "ja":
        cn = sorted({c for c in txt if c in CN2JP})
        if cn:
            problems.append("chữ chỉ có trong tiếng Trung: " + "".join(cn))
        sim = sorted({c for c in txt if c in SIMPLIFIED})
        if sim:
            problems.append("chữ giản thể: " + "".join(sim))
        if "，" in txt or any("가" <= c <= "힣" for c in txt):
            problems.append("dấu phẩy Trung / chữ Hàn trong JA")
    for t in CH[lang]:
        if f"\n{t} " not in txt:
            problems.append(f"thiếu mốc chương {t}")
    print(f"[{'ĐẠT' if not problems else 'TRƯỢT'}] {lang.upper()}: {len(txt)} ký tự / {LIMIT}"
          + f" · chương {' '.join(CH[lang])}")
    for p in problems:
        print("   - " + p)
        fail = True
    if problems or check_only:
        continue
    for o in outs:
        if o.exists():
            dst = BACKUP / o.relative_to(P)
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():
                shutil.copy2(o, dst)
                print(f"   sao lưu {o.relative_to(R)} -> {dst.relative_to(R)}")
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(txt, encoding="utf-8", newline="\n")
        print(f"   -> {o.relative_to(R)}")

for o, txt in SRC_FILES:
    if check_only:
        print(f"[nguồn] {o.relative_to(R)} · {len(txt)} ký tự · {txt.count('http')} link")
        continue
    if o.exists():
        dst = BACKUP / o.relative_to(P)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(o, dst)
            print(f"   sao lưu {o.relative_to(R)} -> {dst.relative_to(R)}")
    o.parent.mkdir(parents=True, exist_ok=True)
    o.write_text(txt, encoding="utf-8", newline="\n")
    print(f"   -> {o.relative_to(R)}")

print("\nCHỈ KIỂM" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trước"))
sys.exit(1 if fail else 0)
