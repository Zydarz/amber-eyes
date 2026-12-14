#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 36 — mô tả YouTube VI / EN / JA theo khuôn Tập 27 / Tập 35 (mô tả sinh bằng tay).

Khuôn: tiêu đề | Amber eyes · 2 đoạn mở · 10 chỉ dấu (§A2c) · MỐC CHƯƠNG · LƯU Ý ·
NGUỒN (nhóm ▸) + đường dây hỗ trợ · ghi công Higgs (QUY_TAC_AUDIO_HIGGS §2) · hashtag.

Mọi dữ kiện trong mô tả đều đối chiếu được với nguồn công khai (kiểm chứng 14/12/2026:
link trong khối nguồn; Wikipedia/Britannica bị chặn bot nên kiểm bằng trình đọc).
Mốc chương = câu thoại đầu mỗi hồi trong timeline thành phẩm (đã căn lại bằng ASR 12/12/2026).

Cổng: len(text) ≤ 5000 (đo trên file thật, A11 #86) · không BOM/NUL · có ghi công Higgs ·
≥ 5 link nguồn · đủ 5 mốc chương · JA không chứa chữ chỉ có trong tiếng Trung / chữ giản thể.

    py -3 .work/_make_desc_t36.py            # kiểm + sao lưu + ghi
    py -3 .work/_make_desc_t36.py --check    # chỉ kiểm, không ghi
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
BACKUP = W / "_cu" / "t36_desc_20261214"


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


CH = {"vi": chapters("timeline_s_t36.json"),
      "en": chapters("timeline_s_EN_t36.json"),
      "ja": chapters("timeline_s_JA_t36.json")}

ACT = {
    "vi": [
        "Hồi 1 · Bóng ma trên đồi Tuscany & Tiếng chuông báo động đầu tiên",
        "Hồi 2 · Chữ ký tâm lý đêm không trăng & Thế giới ngầm rình mò",
        "Hồi 3 · Cuộc đấu trí tâm lý & Sự sụp đổ của kẻ ái kỷ",
        "Hồi 4 · Những người bạn ăn nhẹ & Cơ chế hối hận của kẻ đồng lõa",
        "Hồi 5 · Nỗi đau thế hệ & Những bài học cảnh báo đỏ sinh tồn",
    ],
    "en": [
        "Act 1 · The Tuscan Hills Phantom and the First Alarm",
        "Act 2 · The Moonless Night Signature and the Voyeuristic Underworld",
        "Act 3 · Psychological Duel and the Collapse of the Narcissist",
        "Act 4 · The Snack Buddies and the Accomplice's Remorse",
        "Act 5 · Generational Trauma and Red Alert Survival Principles",
    ],
    "ja": [
        "第1幕 · トスカーナの丘の亡霊と最初の警鐘",
        "第2幕 · 新月の夜の署名と覗き魔の暗部",
        "第3幕 · 心理戦の法廷と自己愛の崩壊",
        "第4幕 · おやつ仲間たちと共犯者の後悔メカニズム",
        "第5幕 · 世代を超えた傷痕とレッドアラートの生存則",
    ],
}


def chap_block(lang, header, intro):
    times = CH[lang]
    assert len(times) == len(ACT[lang]), (lang, times)
    rows = [f"{intro}"] + [f"{t} {a}" for t, a in zip(times, ACT[lang])]
    return header + "\n" + "\n".join(rows)


# ------------------------------------------------------------------ nguồn
SRC_VI = """Đối chiếu với hồ sơ tòa án Florence, bản án Tòa án Tối cao Ý và bài báo lưu trữ:

▸ Hồ sơ tòa án & bản án
• The Irish Times (14/2/1996) — Tòa Phúc thẩm tuyên vô tội — https://www.irishtimes.com/news/appeal-court-clears-man-of-murders-1.29985
• Skeptical Inquirer (9/2017) — "The Monster of Florence: Case Closed?" — https://skepticalinquirer.org/2017/09/the-monster-of-florence-case-closed-the-terrifying-story-of-the-most-infamous-ritual-murders-in-italian-history-part-2/
• AAFS (E62/2021) — "Is the Case Solved?" — https://www.aafs.org/sites/default/files/media/documents/AAFS-2021-E62.pdf
▸ Hồ sơ tổng hợp
• Wikipedia — Monster of Florence — https://en.wikipedia.org/wiki/Monster_of_Florence
▸ Đường dây hỗ trợ
• Tổng đài bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7) — http://tongdai111.vn/"""

SRC_EN = """▸ Court record & rulings
• The Irish Times (1996) — Appeal court clears Pacciani — https://www.irishtimes.com/news/appeal-court-clears-man-of-murders-1.29985
• Skeptical Inquirer (2017) — "The Monster of Florence: Case Closed?" — https://skepticalinquirer.org/2017/09/the-monster-of-florence-case-closed-the-terrifying-story-of-the-most-infamous-ritual-murders-in-italian-history-part-2/
• AAFS (E62/2021) — "Is the Case Solved?" — https://www.aafs.org/sites/default/files/media/documents/AAFS-2021-E62.pdf
▸ Case files
• Wikipedia — Monster of Florence — https://en.wikipedia.org/wiki/Monster_of_Florence
▸ Support hotlines
• National Child Protection Hotline 111 (Vietnam, free 24/7) — http://tongdai111.vn/"""

SRC_JA = """フィレンツェ裁判の記録、最高裁の判決および報道資料と照合しています：

▸ 裁判記録と判決
• The Irish Times（1996年2月14日）— 控訴法院、Paccianiの無罪判決 — https://www.irishtimes.com/news/appeal-court-clears-man-of-murders-1.29985
• Skeptical Inquirer（2017年9月）— 「The Monster of Florence: Case Closed?」— https://skepticalinquirer.org/2017/09/the-monster-of-florence-case-closed-the-terrifying-story-of-the-most-infamous-ritual-murders-in-italian-history-part-2/
• AAFS（E62/2021）— 「Is the Case Really Solved?」— https://www.aafs.org/sites/default/files/media/documents/AAFS-2021-E62.pdf
▸ 事件ファイル
• Wikipedia — Monster of Florence — https://en.wikipedia.org/wiki/Monster_of_Florence
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料）— http://tongdai111.vn/"""

# ------------------------------------------------------------------ VI
VI = f"""Quái Vật Florence — Cơn Ác Mộng Đồi Tuscany & Phân Tích Địa Lý Hành Vi | Amber eyes

Giữa những đồi thông vắng quanh Florence, tám vụ giết người xảy ra trong mười bảy năm (1968–1985) với mười sáu nạn nhân — phần lớn là các cặp tình nhân trẻ tìm chốn riêng tư trong xe đậu bên lối mòn. Khẩu súng lục cỡ hai mươi hai cùng vỏ đạn Winchester đóng dấu chữ H là dấu vết duy nhất nối các vụ án thành chuỗi; phần lớn xảy ra vào đêm không trăng, thường là đêm thứ Sáu, trước ngày nghỉ.

Pietro Pacciani — nông dân lao động từng mang tiền án — bị tuyên mười bốn án tù chung thân năm 1994 cho bảy vụ án; tháng 2/1996, Tòa án Phúc thẩm Florence tuyên vô tội vì thiếu bằng chứng và lỗi thu thập hồ sơ. Tháng 12/1996, Tòa án Tối cao hủy bản án vô tội, nhưng Pacciani đã chết năm 1998, trước khi phiên xét xử lại kịp diễn ra. Năm 2000, hai người trong nhóm "bạn ăn nhẹ" — Mario Vanni và Giancarlo Lotti — mới bị tuyên chung thân và 26 năm tù cho các vụ án 1982–1985; khẩu súng chưa từng được tìm thấy, không có ADN hay vân tay khớp ở hiện trường nào, và vụ án vẫn chưa đóng.

Amber eyes giải phẫu hồ sơ qua Hệ sinh thái 10 chỉ dấu tâm lý & hành vi:
1. ẢNH HƯỞNG XÃ HỘI: tám vụ án khiến cả vùng Florence đổi thói quen — tờ rơi "đừng làm tình trong xe" đến việc trẻ vị thành niên không còn chỗ khuất ở nhà.
2. VẬT HÓA NẠN NHÂN: kẻ thủ ác chọn đúng khoảnh khắc riêng tư nhất của các cặp đôi — hành vi như hình phạt biểu tượng, trút nỗi căm hờn phụ nữ và sự ghen tị với hạnh phúc của người khác.
3. CHIA NGĂN NHẬN THỨC: ban ngày là nông dân lạnh lùng hay hàng xóm hiền lành; khi đêm xuống, một bản thể khác trỗi dậy — cơ chế chia ngăn giúp hắn sống bình thản giữa cộng đồng gần hai thập kỷ.
4. ẢO TƯỞNG TOÀN NĂNG: bóng tối và địa hình đồi biến tội ác thành quyền đoán sống chết của kẻ khác; sự ngạo mạn ấy được củng cố bởi giả thuyết sai lầm của cơ quan điều tra.
5. TIỂU VĂN HÓA RÌNH MÒ (GUARDONI): hàng trăm gã đàn ông lái xe vào rừng chỉ để nhìn lén các cặp đôi — lớp bùn lầy che chắn kẻ thật, khiến hiện trường đầy rác và kẻ tình nghi giả.
6. ĐIỂM GÃY TÂM LÝ: vụ Scopeti năm 1985 — mức tàn bạo vượt quá ngưỡng chịu đựng tâm thần của kẻ đồng lõa, mở giai đoạn đối thẩm.
7. CƠ CHẾ HỐI HẬN CỦA KẺ TỐ GIÁC: Giancarlo Lotti khai báo sau nhiều năm im lặng — ảo tưởng an toàn sụp đổ khi người bảo vệ biến mất, chấn thương đạo đức tích luỹ thành ác mộng, bản năng sinh tồn mở lối thoát: ăn năn.
8. ĐỒNG PHẠM & TẮC NGHẼN MỤC TIÊU: trong nhóm "bạn ăn nhẹ", kẻ mạnh hơn chi phối kẻ yếu thế hơn; người bị lôi kéo vào thế giới ngầm rình mò lao vào tội ác khi bị dồn vào chân tường.
9. HOANG TƯỞNG TẬP THỂ & PHÂN RÃ NIỀM TIN: khi kẻ ác không bị bắt, nghi kỵ lan khắp xóm; dân làng nghi ngờ lẫn nhau, vùng đất từng thơ mộng hoá thành nơi bị bóng ma nghi kỵ ám ảnh.
10. NẠN NHÂN HỌC & 3 CẢNH BÁO ĐỎ: nạn nhân là các cặp đôi trẻ tin chiếc xe khóa kín là chốn an toàn; 3 cảnh báo đỏ — (1) bóng tối + cô đơn + đường vắng là điều kiện lý tưởng để săn mồi; (2) điểm mù "ai ở đây cũng an toàn" của cả xóm; (3) hồ sơ phân tích hành vi của FBI (Quantico) bị gác lại — khoa học hành vi chỉ có giá trị khi được tích hợp vào quy trình điều tra.

{chap_block("vi", "⏱ MỐC CHƯƠNG", "00:00 Intro")}

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; giáo dục và phân tích dưới góc nhìn tâm lý học tội phạm, không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Dựa trên tư liệu công khai (hồ sơ tòa án, báo chí). Khung tâm lý học giải thích hành vi, không phải chẩn đoán lâm sàng; kênh không nhằm kết tội, bôi nhọ hay cổ suý ai.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ; lời Điều tra viên, Chuyên gia và Nhân chứng được dựng lại từ tư liệu. Giọng đọc, hình ảnh, âm nhạc tạo bằng AI.

📚 NGUỒN THAM KHẢO
{SRC_VI}

{HIGGS}

#AmberEyes #MonsterOfFlorence #Tuscany #GeographicProfiling #TamLyToiPham #HoSoToiPham"""

# ------------------------------------------------------------------ EN
EN = f"""The Monster of Florence — The Tuscan Hills Nightmare & Geographic Profiling | Amber eyes

Across the wooded hills around Florence, eight double murders unfolded over seventeen years (1968–1985), leaving sixteen victims — mostly young couples seeking privacy in cars on remote tracks. A .22 handgun and Winchester cartridges stamped with the letter H on the case base were the only traces linking them into one series; most took place on moonless nights, often a Friday, before a non-working day.

Pietro Pacciani — a farm labourer with a violent past — was convicted in 1994 and given fourteen life sentences for seven of the double murders; in February 1996 the Florence Court of Appeal acquitted him for lack of evidence and sloppy police work. In December 1996 Italy's Supreme Court of Cassation annulled that acquittal, but Pacciani died in 1998 before the retrial. Only in 2000 were two of the "Snack Buddies" — Mario Vanni and Giancarlo Lotti — sentenced in final instance to life and 26 years for the 1982–1985 killings; the gun has never been found, no DNA or fingerprints have matched at a crime scene, and the case is still open.

Amber eyes dissects this dossier through 10 psychological indicators:
1. SOCIAL IMPACT: eight double murders rewired a whole province — from flyers telling couples not to make love in cars to teenagers with no private space at home.
2. OBJECTIFICATION OF THE VICTIM: the killer did not pick strangers but a couple's most private moment — symbolic punishment discharging resentment against women and jealousy of others' happiness.
3. COMPARTMENTALIZATION: by day a cold farmer or a friendly neighbour; at night, a different self took over — the split that let him live calmly among the community for two decades.
4. OMNIPOTENCE FANTASY: darkness and hill terrain turned murder into the power to decide other people's lives; that arrogance was reinforced by wrong investigative hypotheses.
5. THE VOYEURIC UNDERWORLD (GUARDONI): hundreds of men drove into the woods to watch couples — sludge shielding the real killer, filling every scene with litter and false suspects.
6. BREAKING POINTS: the Scopeti killings of 1985 — brutality beyond the accomplice's psychological threshold, opening the appellate phase.
7. THE REMORSE MECHANISM OF THE INFORMANT: Giancarlo Lotti confessed after years of silence — the protective illusion collapsed when the powerful protector vanished, moral injury became nightmares, and self-preservation opened the only exit: confession.
8. ACCOMPLICES & TARGET FRUSTRATION: inside the "Snack Buddies", the stronger dominated the weaker; the man pulled into the voyeuric underworld escalated into crime once cornered.
9. MASS PARANOIA & EROSION OF TRUST: with no arrest, suspicion spread through the villages; neighbours turned on neighbours, and poetic countryside became a place haunted by rumour.
10. VICTIMOLOGY & 3 RED FLAGS: the victims were young couples who believed a locked car was safe; 3 red flags — (1) darkness + solitude + an empty road is the ideal hunting ground; (2) the village-wide blind spot that "everyone here is safe"; (3) the FBI Behavioral Science Unit profile from Quantico was shelved locally — behavioral science pays off only when built into investigations.

{chap_block("en", "⏱ CHAPTERS", "00:00 Intro")}

⚠️ DISCLAIMER
• Not suitable for children; educational criminal-psychology analysis, not medical, psychological or legal advice.
• Based on public records (court filings, journalism). Psychological frameworks explain behavior, not clinical diagnosis; no intent to defame or glorify anyone.
• Owl, Wolf, Fox, Sheep and Cat are illustrative characters; Investigator, Psychologist and Witness dialogue is reconstructed from records. Voice, visuals, music made with AI tools.

📚 REFERENCES
{SRC_EN}

{HIGGS}

#AmberEyes #MonsterOfFlorence #Tuscany #CriminalPsychology"""

# ------------------------------------------------------------------ JA
JA = f"""第36話：フィレンツェの怪物事件 — トスカーナの丘の悪夢と地理的プロファイリング | Amber eyes

フィレンツェ周辺の丘の林では、17年間（1968〜1985）にわたって8件の二重殺人が起きました。犠牲者は16名。その大半は、遠い林道に停めた車の中で二人きりの時間を過ごそうとする若いカップルでした。口径.22のハンドガンと、ケース底に文字Hが刻まれたWinchesterの薬莢だけが、連続する犯行を一本につなぎました。ほとんどの事件は、休日前の、月の出ない夜に起きています。

Pietro Pacciani — 前科のある農業労働者 — は1994年に7件の二重殺人について14の終身刑を言い渡されました。しかし1996年2月、Firenzeの控訴法院は証拠不十分と捜査の不備を理由に無罪と判決。1996年12月、最高裁はこの無罪判決を破棄しましたが、Paccianiは1998年に死去し、再審は開かれませんでした。2000年に至って、ようやく「おやつ仲間」の2人 — Mario Vanni と Giancarlo Lotti — がそれぞれ終身刑と26年の刑期の確定判決を受けました（対象は1982〜1985年の事件）。凶器は一度も見つかっておらず、現場と一致したADNや指紋もありません。この事件は公式にもまだ閉じていません。

Amber eyes独自の「10の心理・行動指標（§A2c）」で本事件を徹底解剖します：
1. 社会的衝撃：8件の二重殺人は一帯の日常を変えた。「車内で恋愛をしない」という呼びかけから、自宅にも隠れ場所のない10代まで、事件は地域の暮らしに深く刻まれた。
2. 被害者の対象化：狙われたのは見知らぬ人ではなく、二人の最も私的な瞬間だった。行為は象徴的な罰として、女性への嫌悪と他人の幸せへの嫉妬をぶち撒いたものだった。
3. 心の区画化：昼は冷淡な農民か、和やかな隣人。夜になると別の自分が目を覚ます。この分断が、彼は20年近くも地域社会の中で平穏に暮らせた理由になる。
4. 全能の幻想：闇と丘の地形は、殺人を他人の生死を裁く力に変えた。その慢心は、調査側の誤った仮説によって強化され続けた。
5. 覗き魔の世界（GUARDONI）：数百人の男が森に潜り、カップルを盗み見していた。この層が真犯人を覆う泥濘となり、各現場にはゴミと無関係な目撃者が散らばった。
6. 臨界点：1985年のScopeti事件 — 共犯者の精神が耐えられる限界を超えた蛮行。控訴審の舞台がここから開けた。
7. 告発者の後悔のメカニズム：Giancarlo Lottiは長い沈黙の後に自供した — 守護者が消えた時点で「安全」という幻想が崩壊し、積み重なった道徳的負傷が悪夢に変わり、生存本能だけが出口を開いた：自首。
8. 共犯者と行き詰まった標的：「おやつ仲間」の中では、強い者が弱い者を支配した。覗き魔の世界へ引き込まれた男は、追い詰められたとき犯罪へ踏み込んだ。
9. 集団的な疑心暗鬼と信頼の崩壊：逮捕一出ないまま疑いが村中へ広がり、近所同士が疑い合うようになり、かつて詩的な丘陵はうわさにつつまれた土地へと変わった。
10. 被害者学と3つのレッドフラッグ：被害者は「閉ざされた車は安全な場所だ」と信じた若いカップルだった。3つの危険信号 — ①闇＋孤独＋無人の道は、殺し手にとって最も都合のよい狩り場 ②「ここはみんな安全」という村全体の死角 ③FBI行動科学チーム（Quantico）の人物profileは、文化的偏見を抱いた調査者によって長らく棚上げされていた — 行動科学は、捜査に組み込まれたときにだけ力になる。

{chap_block("ja", "⏱ チャプター", "00:00 オープニング")}

⚠️ ご注意
• お子様向けの視聴には適していません。犯罪心理学の視点からの教育・分析を目的としており、医療・心理・法律上の助言に代わるものではありません。
• 公開資料（裁判記録・報道資料）に基づいています。心理学の枠組みは行動を説明するためのものであり、臨床診断ではありません。当チャンネルは特定の個人を誹謗中傷、断罪、または美化する意図はありません。本事件は公判記録上も未解決であり、2000年の判決が最終的な結論ではありません。
• フクロウ、オオカミ、キツネ、ヒツジ、ネコは解説用の架空のキャラクターです。捜査官、専門家、証言者の発言は公開資料をもとに再構成したものです。音声、画像、音楽はAIツールを使用して制作されています。

📚 参考文献・出典
{SRC_JA}

{HIGGS}

#AmberEyes #TrueCrime #フィレンツェの怪物 #Tuscany #GeographicProfiling #犯罪心理学"""

JOBS = [
    ("vi", VI, [P / "Tap36" / "mo_ta.txt",
                P / "Tap36" / "xuat_ban" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap36_EN" / "mo_ta_EN.txt",
                P / "Tap36_EN" / "description_EN.txt",
                P / "Tap36_EN" / "xuat_ban" / "description.txt",
                P / "Tap36_EN" / "xuat_ban" / "mo_ta.txt"]),
    ("ja", JA, [P / "Tap36_JA" / "mo_ta_JA.txt",
                P / "Tap36_JA" / "description_JA.txt",
                P / "Tap36_JA" / "xuat_ban" / "description.txt",
                P / "Tap36_JA" / "xuat_ban" / "mo_ta.txt"]),
]

SRC_FILES = [
    (P / "Tap36" / "nguon_mo_ta.txt", SRC_VI),
    (P / "Tap36_EN" / "nguon_mo_ta_EN.txt", SRC_EN),
    (P / "Tap36_JA" / "nguon_mo_ta_JA.txt", SRC_JA),
]

SIMPLIFIED = set("罗爱这时说对为后发经过们认识记访许论译调课谁让边远连运达进选适"
                 "钟镇银钱铁错闻队阴阵际难离稳穷灵显惊术极权杀伤药检变儿军农"
                 "产业务员单厂历压厌厉卖齐齿龄龙买卖头鸟亿仅从众优伤价")

check_only = "--check" in sys.argv
fail = False
for lang, txt, outs in JOBS:
    problems = []
    if len(txt) > LIMIT:
        problems.append(f"VƯỢT {LIMIT}: {len(txt)} ký tự (dư {len(txt) - LIMIT})")
    if txt.startswith("\ufeff") or "\x00" in txt:
        problems.append("có BOM / byte NUL")
    if HIGGS not in txt:
        problems.append("thiếu ghi công Higgs")
    if txt.count("http") < 5:
        problems.append("thiếu link nguồn")
    for t in CH[lang]:
        if f"\n{t} " not in txt:
            problems.append(f"thiếu mốc chương {t}")
    if lang == "ja":
        cn = sorted({c for c in txt if c in CN2JP})
        if cn:
            problems.append("chữ chỉ có trong tiếng Trung: " + "".join(cn))
        sim = sorted({c for c in txt if c in SIMPLIFIED})
        if sim:
            problems.append("chữ giản thể: " + "".join(sim))
        if "，" in txt:
            problems.append(f"dấu phẩy Trung Quốc '，' {txt.count('，')} lần")
        if any("가" <= c <= "힣" for c in txt):
            problems.append("có chữ Hàn trong bản JA")
    status = "ĐẠT" if not problems else "TRƯỢT"
    print(f"[{status}] {lang.upper()}: {len(txt)} ký tự / {LIMIT} · chương {' '.join(CH[lang])}")
    for p in problems:
        print("   - " + p)
        fail = True
    if problems or check_only:
        continue
    BACKUP.mkdir(parents=True, exist_ok=True)
    for o in outs:
        if o.exists():
            # tên đầy đủ để không đè nhau giữa Tap36_EN và Tap36_JA
            shutil.copy2(o, BACKUP / ("__".join(o.relative_to(P).parts[:-1] + [o.name])))
    for o in outs:
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(txt, encoding="utf-8", newline="\n")
        print(f"   -> {o.relative_to(R)}")
    for path, block in SRC_FILES:
        if path.name.startswith("nguon_mo_ta") and (
                path.parent.name == "Tap36" and lang == "vi"
                or path.parent.name == "Tap36_EN" and lang == "en"
                or path.parent.name == "Tap36_JA" and lang == "ja"):
            if path.exists():
                shutil.copy2(path, BACKUP / f"{path.parent.name}_{path.name}")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(block, encoding="utf-8", newline="\n")
            print(f"   -> {path.relative_to(R)}")

print("\nCHƯA GHI (chỉ kiểm)" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trên trước"))
sys.exit(1 if fail else 0)
