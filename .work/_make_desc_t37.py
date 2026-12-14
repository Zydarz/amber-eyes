#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 37 — mô tả YouTube VI / EN / JA theo khuôn Tập 27 / Tập 35 (mô tả sinh bằng tay).

Khuôn: tiêu đề | Amber eyes · 2 đoạn mở · 10 chỉ dấu (§A2c, theo bảng đối chiếu K10 trong
`01_KICH_BAN/Ho_So_Toi_Pham/Tap37/NghienCuu_TamLy_BoSung_KichBan_Tap37.md`) · MỐC CHƯƠNG ·
LƯU Ý · NGUỒN (nhóm ▸) + đường dây hỗ trợ · ghi công Higgs · hashtag.

Mọi dữ kiện đối chiếu được với nguồn công khai (kiểm chứng 14/12/2026; link trong khối nguồn
trả HTTP 200). Mốc chương = câu thoại đầu mỗi hồi trong timeline thành phẩm (bản native
đã căn lại theo .srt, 12/12/2026).

Cổng: len(text) ≤ 5000 (đo trên file thật, A11 #86) · không BOM/NUL · có ghi công Higgs ·
≥ 5 link nguồn · đủ 5 mốc chương · JA không chứa chữ chỉ có trong tiếng Trung / chữ giản thể.

    py -3 .work/_make_desc_t37.py            # kiểm + sao lưu + ghi
    py -3 .work/_make_desc_t37.py --check    # chỉ kiểm, không ghi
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
BACKUP = W / "_cu" / "t37_desc_20261214"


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


CH = {"vi": chapters("timeline_s_t37.json"),
      "en": chapters("timeline_s_EN_t37.json"),
      "ja": chapters("timeline_s_JA_t37.json")}

ACT = {
    "vi": [
        "Hồi 1 · Khởi nguồn cơn ác mộng & điểm mù thôn dã bị phớt lờ",
        "Hồi 2 · Vỏ bọc nguỵ trang, cuộc nhậu đêm & sự bàng quan",
        "Hồi 3 · Cánh cửa khóa chặt, cuồng nộ chuyển hướng & hành vi tàn sát",
        "Hồi 4 · Đấu trí trong phòng thẩm vấn, nước mắt tại toà & cơ chế hối hận",
        "Hồi 5 · Bản án tử hình & 3 bài học cảnh báo đỏ sinh tồn",
    ],
    "en": [
        "Act 1 · Where the Nightmare Began & the Ignored Alarm",
        "Act 2 · The Drinking Night & Fatal Bystanderness",
        "Act 3 · The Locked Skylight, Displaced Rage & Overkill",
        "Act 4 · The Interrogation Duel & Tears in Court",
        "Act 5 · The Death Sentence & Three Survival Red-Flag Lessons",
    ],
    "ja": [
        "第1幕 · 悪夢の始まり、田舎の死角と見過ごされた警報",
        "第2幕 · 平穏の仮面、酒席の夜と致命的な傍観",
        "第3幕 · 施錠された天窓、転嫁される怒りと過剰殺害",
        "第4幕 · 取調室の駆け引き、法廷の涙と後悔の構造",
        "第5幕 · 死刑判決と生存のための3つの危険信号",
    ],
}


def chap_block(lang, header, intro):
    times = CH[lang]
    assert len(times) == len(ACT[lang]), (lang, times)
    rows = [f"{intro}"] + [f"{t} {a}" for t, a in zip(times, ACT[lang])]
    return header + "\n" + "\n".join(rows)


# ------------------------------------------------------------------ nguồn
SRC_VI = """Đối chiếu với hồ sơ Tòa án nhân dân thành phố Đồng Nai, Cáo trạng của VKS và báo chí:

▸ Bản án & kết án
• Nhân Dân (6/10/2026) — Tuyên án tử hình — https://nhandan.vn/tuyen-an-tu-hinh-doi-voi-bi-cao-sat-hai-3-nguoi-o-dong-nai-post993232.html
• VnExpress (6/10/2026) — Tòa tuyên án tử hình — https://ngoisao.vnexpress.net/toa-tuyen-an-tu-hinh-ke-sat-hai-ba-me-con-o-dong-nai-5129031.html
• Bảo vệ pháp luật (9/12/2026) — Tuyên án tử hình — https://baovephapluat.vn/phap-dinh/toa-tuyen-an/tuyen-an-tu-hinh-ke-sat-hai-3-me-con-o-dong-nai-207655.html
▸ Hồ sơ tổng hợp
• Wikipedia — Vụ giết người ở Đồng Nai 2026 — https://vi.wikipedia.org/wiki/V%E1%BB%A5_gi%E1%BA%BFt_ng%C6%B0%E1%BB%9Di_%E1%BB%9F_%C4%90%E1%BB%93ng_Nai_2026
▸ Đường dây hỗ trợ
• Tổng đài bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7) — http://tongdai111.vn/"""

SRC_EN = """▸ Verdict & sentencing
• Nhan Dan (6 Oct 2026) — Death sentence — https://nhandan.vn/tuyen-an-tu-hinh-doi-voi-bi-cao-sat-hai-3-nguoi-o-dong-nai-post993232.html
• VnExpress (6 Oct 2026) — Death sentence — https://ngoisao.vnexpress.net/toa-tuyen-an-tu-hinh-ke-sat-hai-ba-me-con-o-dong-nai-5129031.html
• Bao Ve Phap Luat (9 Dec 2026) — Death sentence — https://baovephapluat.vn/phap-dinh/toa-tuyen-an/tuyen-an-tu-hinh-ke-sat-hai-3-me-con-o-dong-nai-207655.html
▸ Case files
• Wikipedia — Vụ giết người ở Đồng Nai 2026 — https://vi.wikipedia.org/wiki/V%E1%BB%A5_gi%E1%BA%BFt_ng%C6%B0%E1%BB%9Di_%E1%BB%9F_%C4%90%E1%BB%93ng_Nai_2026
▸ Support hotlines
• National Child Protection Hotline 111 (Vietnam, free 24/7) — http://tongdai111.vn/"""

SRC_JA = """ドンナイ市裁判の記録、検察官の起訴状および報道資料と照合しています：

▸ 判決と量刑
• 人民日報（2026年10月6日）— ドンナイで3人を殺した被告に死刑 — https://nhandan.vn/tuyen-an-tu-hinh-doi-voi-bi-cao-sat-hai-3-nguoi-o-dong-nai-post993232.html
• VnExpress（2026年10月6日）— 母子3人を殺した犯人に死刑判决 — https://ngoisao.vnexpress.net/toa-tuyen-an-tu-hinh-ke-sat-hai-ba-me-con-o-dong-nai-5129031.html
• 法治報（2026年12月9日）— ドンナイの家族3人殺害犯に死刑 — https://baovephapluat.vn/phap-dinh/toa-tuyen-an/tuyen-an-tu-hinh-ke-sat-hai-3-me-con-o-dong-nai-207655.html
▸ 事件ファイル
• Wikipedia — Vụ giết người ở Đồng Nai 2026（時系列、起訴、専門家コメント）— https://vi.wikipedia.org/wiki/V%E1%BB%A5_gi%E1%BA%BFt_ng%C6%B0%E1%BB%9Di_%E1%BB%9F_%C4%90%E1%BB%93ng_Nai_2026
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料）— http://tongdai111.vn/"""

# ------------------------------------------------------------------ VI
VI = f"""Hồ Sơ Nguyễn Đức Anh — Tâm Lý Học Cuồng Yêu Hóa Sát Nhân, Cơn Cuồng Nộ Chuyển Hướng & Hành Vi Tàn Sát Overkill | Amber eyes

Rạng sáng 3/9/2026, tại ấp Bùi Chu, xã Bình Minh, thành phố Đồng Nai, Nguyễn Đức Anh — chàng trai 21 tuổi, ngụ phường Hố Nai — đã tấn công một gia đình hoàn toàn xa lạ. Ba người tử vong (mẹ và hai cháu); người chồng 40 tuổi thoát nạn với thương tật nặng sau khi giành được lối ra cầu cứu. Điều tra xác định hắn không quen biết, không có mâu thuẫn nào với gia đình nạn nhân: mục tiêu ban đầu là cô gái 17 tuổi đã chủ động chia tay hắn.

Chiều 2/9, sau cuộc nhậu cùng nhóm bạn tại phường Hố Nai, hắn khóc lóc đòi đi trả thù bạn gái cũ; một người bạn chở hắn tới ấp Bùi Chu để "đòi nợ", nhưng thấy bất thường nên kéo về phòng trọ. Rạng sáng hôm sau, hắn chuẩn bị dao, bịt mặt, một mình quay lại. Người bố của cô gái phát hiện hắn trên mái, khóa chặt cửa và gọi công an — mục tiêu trả thù bị chặn. Ngày 6/10/2026, Tòa án nhân dân thành phố Đồng Nai tuyên án tử hình về tội giết người, 6 năm tù về tội sử dụng trái phép vũ khí quân dụng, tổng hình phạt là tử hình, kèm bồi thường hơn 1,1 tỷ đồng.

Amber eyes giải phẫu hồ sơ qua 10 chỉ dấu tâm lý & hành vi (§A2c):
1. ẢNH HƯỞNG & SỰ QUAN TÂM XÃ HỘI: vụ án rúng động dư luận Đồng Nai và cả nước; phiên toà sơ thẩm diễn ra hơn một tháng sau — bạo lực tình cảm ở nhóm thanh thiếu niên thành hồi chuông cảnh báo.
2. CÁCH HUNG THỦ NHÌN NẠN NHÂN: mất nhân hóa hoàn toàn — bạn gái cũ bị coi như đồ sở hữu, gia đình hàng xóm chỉ là công cụ thay thế để trút cơn ức chế bị từ chối.
3. NHÌN NGƯỜI THÂN & CHIA NGĂN TÂM TRÍ: vỏ bọc thanh niên trầm tính, bình thường trước mặt gia đình; bên trong là kẻ tính toán máu lạnh — hai cuộc đời tách bạch.
4. THÁI ĐỘ TRƯỚC BẢN ÁN & TỐ TỤNG: lời khai rành rọt "có uống rượu nhưng không say, hoàn toàn không mất năng lực hành vi" — hắn không phạm tội trong trạng thái mất quyền kiểm soát; nước mắt tại toà và đơn kháng cáo xin giảm nhẹ bộc lộ bản năng sinh tồn, không phải ăn năn đồng cảm.
5. HỆ THỐNG TỰ BÀO CHỮA: đổ lỗi bạn gái lừa dối tình cảm; biện minh sang nhà hàng xóm chỉ để tìm đường sang nhà bạn gái; ngụy biện rằng bị tấn công trước nên là tự vệ.
6. NGÒI NỔ & ĐIỂM GÃY TÂM LÝ: ngòi nổ một là cô gái chủ động chia tay (7/2026); ngòi nổ hai là men rượu chiều 2/9; điểm gãy quyết định là cánh cửa giếng trời bị khóa chặt rạng sáng 3/9.
7. DẤU ẤN SIGNATURE VS. THỦ ĐOẠN MO: MO là bịt mặt, chuẩn bị dao kiếm, thám thính rồi đột nhập; Signature là hành vi Overkill — trạng thái trừng phạt quá mức, nơi nạn nhân chỉ là công cụ.
8. QUỸ ĐẠO LEO THANG ẢO TƯỞNG: từ kiểm soát ghen tuông → khóc lóc đe dọa trong cơn say → thám thính đêm → mang vũ khí đột nhập giết người hàng loạt.
9. HIỆU ỨNG HÀO QUANG & ĐIỂM MÙ XÃ HỘI: ba điểm mù chồng lấp — an ninh thôn dã (nhà không cài then), nhóm bạn ("say rượu nói nhảm"), và gia đình đối tượng không phát hiện hung khí tàng trữ.
10. NẠN NHÂN HỌC & 3 CẢNH BÁO ĐỎ: 3 bài học — (1) nhận diện kẻ cuồng yêu ái kỷ, tuyệt đối không bình thường hoá lời đe dọa khi say; (2) có quy trình chia tay an toàn để người bị từ chối không chọn bạo lực; (3) nâng cao ý thức phòng thủ — cửa đóng, then cài, vũ khí không để trong tầm tay.

{chap_block("vi", "⏱ MỐC CHƯƠNG", "00:00 Intro")}

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; giáo dục và phân tích dưới góc nhìn tâm lý học tội phạm, không thay thế tư vấn y khoa, tâm lý, pháp lý.
• Dựa trên tư liệu công khai (hồ sơ toà án, báo chí). Khung tâm lý học giải thích hành vi, không phải chẩn đoán lâm sàng; kênh không nhằm kết tội hay bôi nhọ ai.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ; lời Điều tra viên, Chuyên gia, Nhân chứng dựng lại từ tư liệu. Tên riêng trong video đã rút gọn. Giọng đọc, hình ảnh, âm nhạc tạo bằng AI.

📚 NGUỒN THAM KHẢO
{SRC_VI}

{HIGGS}

#AmberEyes #HoSoVuAn #NguyenDucAnh #TamLyToiPham"""

# ------------------------------------------------------------------ EN
EN = f"""Ep. 37: Displaced Rage — Nguyen Duc Anh & the Psychology of Narcissistic Injury | Overkill, Moral Injury & Survival Red Flags | Amber eyes

In the early hours of 3 September 2026, in Bui Chu hamlet, Binh Minh commune, Dong Nai province, Nguyen Duc Anh — 21, living in Ho Nai ward — attacked a family entirely unknown to him. Three people were killed (a mother and two children); the 40-year-old husband survived with severe injuries after fighting his way out. Investigators established that the offender had no acquaintance and no quarrel with the victims: his target was the 17-year-old girl who had left him a few months earlier.

Earlier, on the afternoon of 2 September, after drinking with friends in Ho Nai, he cried out for revenge; a friend drove him to Bui Chu under the pretence of collecting a debt, then took him back when he sensed something was wrong. In the small hours of the next day he prepared knives, covered his face and returned alone. The girl's father spotted him on the roof, locked the doors and called the police — the revenge target was blocked. On 6 October 2026 the Dong Nai City People's Court sentenced him to death for murder and six years for the illegal use of military weapons; the aggregate sentence is death, plus compensation of more than 1.1 billion VND.

Amber eyes dissects this dossier through 10 psychological indicators:
1. SOCIAL IMPACT: the case shook Dong Nai and the national press; the first-instance trial came less than a month later — violence inside a relationship became a public alarm for teenagers.
2. HOW THE OFFENDER SEES THE VICTIM: complete dehumanization — the former girlfriend as property, the neighbouring family reduced to a substitute target for blocked aggression.
3. FAMILY VIEW & COMPARTMENTALIZATION: a calm, ordinary young man at home; on the other side, a cold calculator — two separate lives.
4. ATTITUDE TO THE VERDICT: his statement was clear — he had been drinking but was not drunk and did not lose control. The tears in court and the appeal for a lighter sentence expose survival instinct, not remorse.
5. SELF-EXCULPATION SYSTEM: blaming the girlfriend for deceiving him; claiming the neighbouring house was only a route to her house; arguing that being attacked first made it self-defence.
6. TRIGGERS & BREAKING POINT: one was the breakup (July 2026), one was alcohol on the evening of 2 September; the decisive breaking point was the locked skylight door that night.
7. SIGNATURE VS. MO: the MO was the face covering, prepared knives, reconnaissance and forced entry; the signature was overkill — a punitive surplus in which victims became only instruments.
8. ESCALATION OF DELUSION: from possessive jealousy → crying threats while drunk → night reconnaissance → entering a home with weapons and murdering a family.
9. HALO EFFECT & BLIND SPOTS: three overlapping blind spots — rural security (doors left unlocked), the friends' blind spot ("drunk talk"), and the family's failure to spot a hidden weapon.
10. VICTIMOLOGY & 3 RED FLAGS: 3 lessons — (1) recognise narcissistic rage and never normalise a threat to kill, however drunk; (2) build a safe way to end a relationship, so the rejected person does not choose violence; (3) raise household security awareness — locked doors, a working latch, weapons out of reach.

{chap_block("en", "⏱ CHAPTERS", "00:00 Intro")}

⚠️ DISCLAIMER
• Not suitable for children; educational criminal-psychology analysis, not medical, psychological or legal advice.
• Based on public records (court filings, journalism). Psychological frameworks explain behavior, not clinical diagnosis; no intent to defame or glorify anyone.
• Owl, Wolf, Fox, Sheep and Cat are illustrative characters; Investigator, Psychologist and Witness dialogue is reconstructed from records. Voice, visuals, music: AI tools.

📚 REFERENCES
{SRC_EN}

{HIGGS}

#AmberEyes #NguyenDucAnh #DongNai #CriminalPsychology"""

# ------------------------------------------------------------------ JA
JA = f"""第37話 · 転嫁される怒り — グエン・ドゥック・アインと自己愛的傷害の犯罪心理学 | 過剰殺害・道徳的負傷・生存の危険信号 | Amber eyes

2026年9月3日の未明、ドンナイ省ビンミン村のブイ・チュー集落で、21歳の青年グエン・ドゥック・アイン（ホーナイ区居住）が、面識もない家族を襲った。3人が死亡（母親と2人の子ども）。40歳の夫は重傷を負いながらも外へ逃げて助けを求め、生き残った。捜査によると、この男は被害者の家族と面識も矛盾も一切なく、当初の標的は数か月前に自ら関係を絶った17歳の少女だった。

9月2日の午後、ホーナイで友人たちとの飲み会の後、彼は復讐を訴えて泣いた。友人は「借金を取りに行く」として彼をブイ・チューまで運んだが、様子がおかしいと宿に連れ戻した。翌未明、彼は刃物を用意し顔を隠し、一人で戻った。少女の父親が屋根で彼を発見し、戸締まりして警察を呼んだため、復讐の標的は遮断された。2026年10月6日、ドンナイ市裁判所は殺人罪に死刑、軍用武器の不正使用罪に6年の有期徒刑を言い渡し、合計刑は死刑。11億đồngを超える賠償金の命令も下された。

Amber eyes独自の「10の心理・行動指標（§A2c）」で本事件を徹底解剖します：
1. 社会的影響と関心：事件はドンナイ県と全国の世論を揺るがした。一審は1か月も満たない日程で開かれた。恋愛関係の中の暴力が、青少年への警報として社会に残った。
2. 被害者の見方：完全な非人間化。元交際相手は「物」として扱われ、隣の家族は、堰き止められた怒りをぶつける代わりの標的になった。
3. 家族への態度と心の区画化：家族の前では静かで普通の一、若者。中身は冷徹な計算人。二つの生活は完全に分離されていた。
4. 判決への態度と手続：法廷での供述は明快だった。酔っていないと強調し、行動の制御を失っていないと主張した。法廷の涙と減刑を求める申立ては、共感に基づく後悔ではなく生存本能を示している。
5. 自己正当化の仕組み：交際相手に裏切られたと責任転嫁し、隣の家へ入ったのは彼女の家への道筋だったと弁明し、先に攻撃されたから自己防衛だったと主張した。
6. 引き金と臨界点：引き金は二つ — 7月の別れと9月2日夜の飲酒。決定的な臨界点は、9月3日未明、施錠された天窓だった。
7. シグネチャーと手口（MO）：MOは顔隠し、刃物の準備、偵察、侵入。シグネチャーは過剰殺害 — 処罰の過剰であり、被害者は単なる道具に化された。
8. 妄想のエスカレーション：所有欲からの嫉妬 → 酔った夜の叫び → 夜の偵察 → 武器を携えた侵入と一家の殺害。
9. ハロー効果と社会的盲点：重なる三つの盲点 — 田舎の安全の盲点（鍵をかけない）、友人の盲点（「酔いの戯言」）、そして家族の盲点（隠し武器に気づかなかった）。
10. 被害者学と3つの危険信号：3つの教訓 — ①自己愛的怒りを識別し、酔っていても「殺す」という脅しを絶対に軽視しない ②別れの安全な手順を用意し、拒まれた側が暴力に走る必要のない環境を作る ③家庭の安全意識を高める — 扉の施錠、閂、武器の保管。

{chap_block("ja", "⏱ チャプター", "00:00 オープニング")}

⚠️ ご注意
• お子様向けの視聴には適していません。犯罪心理学の視点からの教育・分析を目的としており、医療・心理・法律上の助言に代わるものではありません。
• 公開資料（裁判記録・報道資料）に基づいています。心理学の枠組みは行動を説明するためのものであり、臨床診断ではありません。当チャンネルは特定の個人を誹謗中傷、断罪、または美化する意図はありません。
• フクロウ、オオカミ、キツネ、ヒツジ、ネコは解説用の架空のキャラクターです。捜査官、専門家、証言者の発言は公開資料をもとに再構成したものです。動画内の氏名は報道資料に合わせて省略しています。音声、画像、音楽はAIツールを使用して制作されています。

📚 参考文献・出典
{SRC_JA}

{HIGGS}

#AmberEyes #TrueCrime #犯罪心理学 #ドンナイ #グエン・ドゥック・アイン"""

JOBS = [
    ("vi", VI, [P / "Tap37" / "mo_ta.txt",
                P / "Tap37" / "xuat_ban" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap37_EN" / "mo_ta_EN.txt",
                P / "Tap37_EN" / "description_EN.txt",
                P / "Tap37_EN" / "xuat_ban" / "description.txt",
                P / "Tap37_EN" / "xuat_ban" / "mo_ta.txt"]),
    ("ja", JA, [P / "Tap37_JA" / "mo_ta_JA.txt",
                P / "Tap37_JA" / "description_JA.txt",
                P / "Tap37_JA" / "xuat_ban" / "description.txt",
                P / "Tap37_JA" / "xuat_ban" / "mo_ta.txt"]),
]

SRC_FILES = {
    "vi": (P / "Tap37" / "nguon_mo_ta.txt", SRC_VI),
    "en": (P / "Tap37_EN" / "nguon_mo_ta_EN.txt", SRC_EN),
    "ja": (P / "Tap37_JA" / "nguon_mo_ta_JA.txt", SRC_JA),
}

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
            # tên đầy đủ để không đè nhau giữa Tap37_EN và Tap37_JA
            shutil.copy2(o, BACKUP / ("__".join(o.relative_to(P).parts[:-1] + [o.name])))
    for o in outs:
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(txt, encoding="utf-8", newline="\n")
        print(f"   -> {o.relative_to(R)}")
    path, block = SRC_FILES[lang]
    if path.exists():
        shutil.copy2(path, BACKUP / f"{path.parent.name}_{path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(block, encoding="utf-8", newline="\n")
    print(f"   -> {path.relative_to(R)}")

print("\nCHƯA GHI (chỉ kiểm)" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trên trước"))
sys.exit(1 if fail else 0)
