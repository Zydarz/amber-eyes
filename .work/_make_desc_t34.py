#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 34 — mô tả YouTube VI / EN / JA / KO theo khuôn Tập 27 (mo_ta*.txt bản 01/12/2026).

Khuôn: tiêu đề | Amber eyes · 2 đoạn mở · 10 chỉ dấu (§A2c) · MỐC CHƯƠNG · LƯU Ý ·
NGUỒN (nhóm ▸) + đường dây hỗ trợ · ghi công Higgs (QUY_TAC_AUDIO_HIGGS §2) · hashtag.

Dữ kiện chỉ lấy những gì đã đối chiếu nguồn công khai (06/12/2026, link ở khối nguồn).
KHÔNG đưa vào mô tả các chi tiết kịch bản chưa có nguồn (vd "99 %", "mất bàn tay phải").
Mốc chương = câu thoại đầu mỗi hồi trong timeline thành phẩm (package.act_start_times,
làm tròn như package.mmss). KO chưa có audio/video ⇒ mốc chương để trống, chặn đăng.

    py -3 .work/_make_desc_t34.py            # kiểm + sao lưu + ghi
    py -3 .work/_make_desc_t34.py --check    # chỉ kiểm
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
BACKUP = W / "_cu" / "t34_desc_20261206"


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


CH = {"vi": chapters("timeline_s_t34.json"),
      "en": chapters("timeline_s_EN_t34.json"),
      "ja": chapters("timeline_s_JA_t34.json")}
for k, v in CH.items():
    print(f"[timeline {k}] " + " ".join(v))

SRC = {
    "fbi": "https://www.fbi.gov/history/cases-and-criminals/unabomber",
    "fbi21": "https://www.fbi.gov/news/stories/the-words-of-a-killer-the-unabomber-case-25-years-later-040221",
    "lii": "https://www.law.cornell.edu/background/unabom/history.html",
    "doj": "https://www.justice.gov/archive/opa/pr/1996/Jun96/283crm.htm",
    "nyt": "https://www.nytimes.com/1998/05/05/us/judge-sentences-confessed-bomber-to-four-life-terms.html",
    "cnn": "http://www.cnn.com/US/9805/04/kaczynski.sentencing/index.html",
    "wapo": "https://www.washingtonpost.com/archive/politics/1995/09/19/industrial-society-and-its-future-part-1-of-10/c5646f84-a83c-4934-8923-b37d41d163d3/",
    "atl": "https://www.theatlantic.com/magazine/archive/2000/06/harvard-and-the-making-of-the-unabomber/378239/",
    "ll": "https://languagelog.ldc.upenn.edu/~myl/languagelog/archives/002762.html",
    "cong": "https://www.congress.gov/congressional-record/volume-144/issue-130/senate-section/article/S10986-3",
    "cbs": "https://www.cbsnews.com/news/a-friendship-forged-from-the-unabombers-violence/",
}

# ---------------------------------------------------------------- VI
VI = f"""Hồ Sơ Ted Kaczynski (Unabomber) — Cơn Cuồng Nộ Trí Thức & Bước Đột Phá Của Giám Định Ngôn Ngữ Học Pháp Y | Amber eyes

Từ năm 1978, kẻ được FBI đặt mật danh UNABOM — theo hai nhóm mục tiêu đầu tiên là đại học (UNiversity) và hãng hàng không (Airline) — đã gửi hoặc đặt 16 quả bom trong 17 năm, làm 3 người thiệt mạng và 23 người bị thương. Hắn tự chế từng bộ phận từ vật liệu phế thải, không để lại dấu vết cho hơn 150 điều tra viên.

Bước ngoặt đến từ chính ngôn từ của hắn. Ngày 19/9/1995, bản tuyên ngôn 35.000 chữ "Industrial Society and Its Future" được đăng trên The Washington Post. David Kaczynski và vợ Linda Patrik nhận ra giọng văn của anh trai Ted — cựu giáo sư toán sống ẩn dật ở Montana — và trao cho FBI bài luận 23 trang Ted viết năm 1971. Nhà phân tích James Fitzgerald đối chiếu văn phong, trong đó có thành ngữ đảo trật tự "You can't eat your cake and have it too". Ngày 3/4/1996, Ted Kaczynski bị bắt tại căn chòi gần Lincoln — cột mốc của giám định ngôn ngữ học pháp y (Forensic Linguistics).

Amber eyes giải phẫu hồ sơ qua Hệ sinh thái 10 chỉ dấu tâm lý & hành vi:
1. ẢNH HƯỞNG XÃ HỘI: bưu kiện thành nỗi sợ chung của nước Mỹ; vụ án định hình lại sàng lọc bưu phẩm và an ninh hàng không.
2. VẬT HÓA NẠN NHÂN: người mở gói bom chỉ là "biểu tượng của hệ thống công nghệ", không phải con người có gia đình.
3. NGƯỜI THÂN & CHIA NGĂN: ẩn sĩ vô hại giữa rừng thông, đọc triết học trong chính căn chòi chế bom; chối bỏ gia đình mình.
4. THÁI ĐỘ TRƯỚC BẢN ÁN: không hối hận; từ chối bào chữa bằng lý do tâm thần vì sợ học thuyết bị coi là bệnh, rồi nhận tội toàn bộ.
5. TỰ BÀO CHỮA: tự nhận là "người giải phóng nhân loại khỏi xã hội công nghiệp", dùng ý thức hệ biện minh cho bạo lực.
6. NGÒI NỔ & ĐIỂM GÃY: vào Harvard năm 16 tuổi; 1959–1962 là một trong 22 sinh viên trong nghiên cứu gây căng thẳng của Henry Murray, bị chất vấn hạ nhục niềm tin.
7. SIGNATURE VS. MO: MO là bom thủ công từ gỗ, ống nước, phế liệu, mài sạch dấu vết; Signature là ký hiệu "FC" và khao khát được thế giới đọc tư tưởng — chính thứ làm lộ hắn.
8. LEO THANG ẢO TƯỞNG: từ đe dọa giới học thuật tới cái chết đầu tiên (Hugh Scrutton, 11/12/1985), 6 năm im lặng, rồi bom chết người 1994–1995 và tối hậu thư đòi đăng tuyên ngôn.
9. HÀO QUANG & ĐIỂM MÙ: trí tuệ thiên tài và vẻ ẩn sĩ che khuất mối nguy; vật chứng bế tắc 17 năm, văn phong mới là dấu vân tay không xóa được.
10. NẠN NHÂN HỌC & 3 CẢNH BÁO ĐỎ: (1) cô lập cực đoan kèm hận thù ý thức hệ; (2) bưu kiện bất thường — quá nhiều tem, không địa chỉ gửi, băng dính dày, mùi lạ; (3) lương tri trên lòng trung thành mù quáng với gia đình.

⏱ MỐC CHƯƠNG
00:00 Intro
{CH['vi'][0]} Hồi 1 · Khởi nguồn vụ việc và dấu vết đầu tiên
{CH['vi'][1]} Hồi 2 · Cuộc sống ẩn dật và cơ chế phân ngăn tâm trí
{CH['vi'][2]} Hồi 3 · Cuộc đấu trí và sự sụp đổ của ngụy biện
{CH['vi'][3]} Hồi 4 · Giám định ngôn ngữ học pháp y và bước ngoặt phá án
{CH['vi'][4]} Hồi 5 · Bản án và bài học cảnh báo đỏ sinh tồn

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; mang tính giáo dục, phân tích dưới góc nhìn tâm lý học tội phạm, không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Dựa trên tư liệu công khai (hồ sơ tòa án, báo chí). Khung tâm lý học giải thích hành vi, không phải chẩn đoán lâm sàng; kênh không nhằm kết tội, bôi nhọ hay cổ suý ai.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ; lời Điều tra viên, Chuyên gia, Nhân chứng được dựng lại từ tư liệu. Giọng đọc, hình ảnh, âm nhạc tạo bằng công cụ AI.

📚 NGUỒN THAM KHẢO
Đối chiếu với hồ sơ công khai của Hoa Kỳ và báo chí lớn:

▸ Cơ quan điều tra & tư pháp
• FBI — Unabomber (hồ sơ vụ án nổi tiếng) — {SRC['fbi']}
• FBI (2021) — The Words of a Killer: vai trò của văn phong trong phá án — {SRC['fbi21']}
• Bộ Tư pháp Hoa Kỳ (18/6/1996) — Cáo trạng tại Sacramento — {SRC['doj']}
▸ Bản án & báo chí
• The New York Times (5/5/1998) — Tuyên 4 án chung thân cộng 30 năm — {SRC['nyt']}
• The Washington Post (19/9/1995) — Bản tuyên ngôn được đăng — {SRC['wapo']}
▸ Tâm lý học & ngôn ngữ học pháp y
• The Atlantic (6/2000) — Harvard và nghiên cứu của Henry Murray — {SRC['atl']}
• Language Log (2006) — James Fitzgerald và thành ngữ "eat your cake" — {SRC['ll']}
▸ Đường dây hỗ trợ
• Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí, 24/7) — http://tongdai111.vn/

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #TamLyToiPham #TedKaczynski #Unabomber #ForensicLinguistics #HoSoToiPham #FBI
"""

# ---------------------------------------------------------------- EN
EN = f"""The Ted Kaczynski File (Unabomber) — Intellectual Rage & the Forensic Linguistics Breakthrough | Amber eyes

From 1978, the bomber the FBI code-named UNABOM — for his early UNiversity and Airline targets — mailed or planted 16 bombs over 17 years, killing 3 people and injuring 23. He handcrafted every part from scrap, leaving no trace for a task force of more than 150 investigators.

The breakthrough came from his own words. On September 19, 1995, his 35,000-word manifesto, "Industrial Society and Its Future", ran in The Washington Post. David Kaczynski and his wife Linda Patrik recognized the voice of his brother Ted — a former math professor living as a recluse in Montana — and gave the FBI a 23-page essay Ted wrote in 1971. Analyst James Fitzgerald compared the writing, including the inverted proverb "You can't eat your cake and have it too". On April 3, 1996, Ted Kaczynski was arrested at his cabin near Lincoln — a landmark for Forensic Linguistics.

Amber eyes dissects this dossier through the 10 Core Psychological & Behavioral Indicators (§A2c):
1. SOCIAL IMPACT: Parcels became a national fear; the case reshaped mail screening and aviation security.
2. OBJECTIFICATION OF VICTIMS: Whoever opened a package was a "symbol of the technological system", not a person with a family.
3. COMPARTMENTALIZATION: A harmless hermit among the pines, reading philosophy in the cabin where bombs were built; disowning his own family.
4. ATTITUDE TOWARD THE VERDICT: No remorse; he refused a mental-illness defense, fearing his ideas would be dismissed as illness, then pleaded guilty to all charges.
5. SELF-JUSTIFICATION: Posing as a "liberator of humanity from industrial society", using ideology to rationalize violence.
6. TRIGGER & BREAKING POINT: At Harvard from age 16; in 1959–1962 one of 22 students in Henry Murray's stress study, whose sessions attacked their beliefs.
7. SIGNATURE VS. MO: MO was handmade bombs of wood, pipe, and scrap, filed clean of traces; Signature was the "FC" mark and the hunger to be read — the very thing that exposed him.
8. ESCALATION: From threatening academics to the first death (Hugh Scrutton, December 11, 1985), six years of silence, then the lethal bombs of 1994–1995 and an ultimatum to publish.
9. HALO EFFECT & BLIND SPOTS: Genius and a hermit image masked the danger; 17 years of physical evidence failed, but his prose was a fingerprint he could not erase.
10. VICTIMOLOGY & 3 RED FLAGS: (1) extreme isolation with ideological hatred; (2) suspicious parcels — excess postage, no return address, heavy tape, odd odors; (3) conscience above blind family loyalty.

⏱ CHAPTERS
00:00 Intro
{CH['en'][0]} Act 1 · The Origins of the Case & the First Traces
{CH['en'][1]} Act 2 · A Hermit's Life & the Compartmentalized Mind
{CH['en'][2]} Act 3 · The Battle of Wits & the Collapse of Rationalization
{CH['en'][3]} Act 4 · Forensic Linguistics & the Turning Point
{CH['en'][4]} Act 5 · The Verdict & the Red-Flag Survival Lessons

⚠️ DISCLAIMER
• Not suitable for children; for education and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Based on public records (court filings, journalism). Psychological frameworks explain behavior, not a clinical diagnosis; no intent to defame, condemn, or glorify anyone.
• Owl, Wolf, Fox, Sheep, and Cat are illustrative characters; Investigator, Psychologist, and Witness dialogue is reconstructed from records. Voice, visuals, and music were made with AI tools.

📚 REFERENCES
Cross-checked against official U.S. records and major news archives:

▸ Investigation & Justice
• FBI — Unabomber (Famous Cases) — {SRC['fbi']}
• FBI (2021) — The Words of a Killer — {SRC['fbi21']}
• U.S. Department of Justice (June 18, 1996) — Sacramento indictment — {SRC['doj']}
▸ Verdict & Press
• The New York Times (May 5, 1998) — Four life terms plus 30 years — {SRC['nyt']}
• The Washington Post (Sept 19, 1995) — Publication of the manifesto — {SRC['wapo']}
▸ Psychology & Forensic Linguistics
• The Atlantic (June 2000) — Harvard and Henry Murray's study — {SRC['atl']}
• Language Log (2006) — James Fitzgerald and the "eat your cake" proverb — {SRC['ll']}
▸ Support Hotlines
• National Child Protection Hotline 111 (Vietnam, free 24/7) — http://tongdai111.vn/

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #TedKaczynski #Unabomber #ForensicLinguistics #FBI
"""

# ---------------------------------------------------------------- JA
JA = f"""第34話：テッド・カジンスキー事件ファイル（ユナボマー） — 知性の狂気と法言語学の突破口 | Amber eyes

1978年、シカゴのイリノイ大学キャンパスに関わる事件で、最初の手製爆弾が爆発しました。その後17年間、FBIが最初の標的である大学（UNiversity）と航空会社（Airline）から「UNABOM」と名付けた犯人は、16個の爆弾を郵送または設置し、3人が死亡、23人が負傷しました。犯人は廃材から部品を一つずつ手作りして痕跡を残さず、150人を超える捜査班は「見えない亡霊」を追い続けました。

突破口は、犯人自身の言葉でした。1995年9月19日、3万5000語の声明文「産業社会とその未来（Industrial Society and Its Future）」がワシントン・ポスト紙に全文掲載されます。デイヴィッド・カジンスキーと妻のリンダ・パトリックは、モンタナ州の山小屋で隠遁生活を送る元数学教授の兄テッドの文体だと気づき、テッドが1971年に書いた23ページの論文をFBIに提出しました。分析官ジェームズ・フィッツジェラルドは、語順が逆になった慣用句「You can't eat your cake and have it too」を含む文体を照合しました。1996年4月3日、テッド・カジンスキーはリンカーン近郊の山小屋で逮捕されます。この事件は法言語学（Forensic Linguistics）の金字塔となりました。

Amber eyes独自の「10の心理・行動指標（§A2c）」で本事件を徹底解剖します：
1. 社会的衝撃：郵便受けと小包がアメリカ全土の恐怖となり、郵便物の検査と航空保安のあり方を変えました。
2. 被害者の非人間化：小包を開けた人は「技術システムの象徴」にすぎず、配偶者や子ども、家族を持つ一人の人間として見られていませんでした。
3. 心の区画化：松林の中で無害な隠者として静かに暮らし、爆弾を作る同じ山小屋で哲学書を読む。そして自らの家族を拒絶しました。
4. 判決への態度：反省はなく、思想が病気の産物とみなされることを恐れて精神疾患による弁護を拒み、すべての罪状を認めました。
5. 自己正当化：「産業社会から人類を解放する者」を自任し、イデオロギーで暴力を正当化しました。
6. 心理的トリガーと臨界点：16歳でハーバード大学に入学した神童。1959年から1962年まで、心理学者ヘンリー・マレーのストレス研究に参加した22人の学生の一人で、個人の信念を攻撃される尋問を受けました。
7. シグネチャー vs. 手口（MO）：MOは木材やパイプ、廃材で作り痕跡を削り落とした手製爆弾。シグネチャーは「FC」の刻印と、自らの思想を世界に読ませたいという渇望であり、それこそが正体を暴きました。
8. 行動のエスカレーション：学者への威嚇から最初の死者（ヒュー・スクラットン、1985年12月11日）、6年間の沈黙を経て、1994〜1995年の致命的な爆弾と声明文掲載を求める最後通告へ。
9. ハロー効果と盲点：天才的な知性と自然を愛する隠者のイメージが危険を覆い隠しました。17年間の物証捜査は行き詰まり、消せなかった指紋は文体でした。
10. 被害者学と3つのレッドフラッグ：①イデオロギー的な憎悪を伴う極端な社会的孤立 ②不審な小包（過剰な切手、差出人住所なし、厚いテープ、異臭） ③家族への盲目的な忠誠より良心を優先すること。

⏱ チャプター
00:00 Intro
{CH['ja'][0]} 第1幕 · 事件の発端と最初の痕跡
{CH['ja'][1]} 第2幕 · 隠遁生活と心の区画化
{CH['ja'][2]} 第3幕 · 頭脳戦と自己正当化の崩壊
{CH['ja'][3]} 第4幕 · 法言語学と捜査の転換点
{CH['ja'][4]} 第5幕 · 判決と生存のためのレッドフラッグ

⚠️ ご注意
• 本コンテンツはお子様向けの視聴には適していません。
• 本動画は犯罪心理学の視点からの教育・分析を目的としており、
  医療・心理・法律上の助言に代わるものではありません。
• 情報は公開資料（裁判記録・報道資料等）に基づいています（下記の参考文献をご参照ください）。
  心理学の枠組みは行動を説明するためのものであり、臨床診断ではありません。
  当チャンネルは特定の個人を誹謗中傷、断罪、または美化する意図はありません。
• 登場するキャラクター（フクロウ、オオカミ、キツネ、ヒツジ、ネコ）は解説用の架空の人物であり、実在の人物ではありません。
  捜査官、専門家、証言者の発言は公開資料をもとに再構成したものです。
• 音声、映像、音楽はAIツールを使用して制作されています。

📚 参考文献・資料
本動画の日付、数値、判決はアメリカの公的記録および主要報道機関の資料と照合されています：

▸ 捜査機関・司法省
• FBI — ユナボマー事件 — {SRC['fbi']}
• FBI（2021年） — The Words of a Killer — {SRC['fbi21']}
• アメリカ司法省（1996年6月18日） — サクラメントでの起訴 — {SRC['doj']}
▸ 判決・報道
• ニューヨーク・タイムズ（1998年5月5日） — 終身刑4回と禁錮30年 — {SRC['nyt']}
• ワシントン・ポスト（1995年9月19日） — 声明文の掲載 — {SRC['wapo']}
▸ 心理学・法言語学
• アトランティック誌（2000年6月） — ハーバードとヘンリー・マレーの研究 — {SRC['atl']}
• Language Log（2006年） — ジェームズ・フィッツジェラルドと「eat your cake」の慣用句 — {SRC['ll']}
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料） — http://tongdai111.vn/

{HIGGS}

#AmberEyes #犯罪心理学 #事件ファイル #テッドカジンスキー #ユナボマー #法言語学 #FBI
"""

# ---------------------------------------------------------------- KO
KO = f"""34화: 테드 카진스키 사건 파일(유나바머) — 지성의 광기와 법언어학의 돌파구 | Amber eyes

1978년, 시카고 일리노이 대학교 캠퍼스와 관련된 사건에서 첫 번째 사제 폭탄이 터졌습니다. 이후 17년 동안 FBI가 초기 표적인 대학(UNiversity)과 항공사(Airline)에서 따와 'UNABOM'이라 이름 붙인 범인은 16개의 폭탄을 우편으로 보내거나 설치해 3명을 숨지게 하고 23명을 다치게 했습니다. 범인은 폐자재로 부품을 하나하나 직접 만들어 흔적을 남기지 않았고, 150명이 넘는 수사팀은 '보이지 않는 유령'을 쫓았습니다.

돌파구는 범인 자신의 글이었습니다. 1995년 9월 19일, 3만 5천 단어 분량의 선언문 「산업사회와 그 미래(Industrial Society and Its Future)」가 워싱턴 포스트에 전문 게재됩니다. 데이비드 카진스키와 아내 린다 패트릭은 몬태나주 오두막에서 은둔하던 전직 수학 교수인 형 테드의 문체임을 알아차리고, 테드가 1971년에 쓴 23쪽 분량의 글을 FBI에 넘겼습니다. 분석관 제임스 피츠제럴드는 어순이 뒤바뀐 속담 "You can't eat your cake and have it too"를 포함한 문체를 대조했습니다. 1996년 4월 3일, 테드 카진스키는 링컨 인근 오두막에서 체포됩니다. 이 사건은 법언어학(Forensic Linguistics)의 이정표가 되었습니다.

Amber eyes는 '10가지 심리·행동 지표(§A2c)'로 이 사건을 해부합니다:
1. 사회적 영향: 우편함과 소포가 미국 전역의 공포가 되었고, 우편물 검색과 항공 보안의 방식이 바뀌었습니다.
2. 피해자의 대상화: 소포를 연 사람은 '기술 시스템의 상징'일 뿐, 배우자와 자녀, 가족이 있는 한 사람으로 여겨지지 않았습니다.
3. 마음의 구획화: 소나무 숲속에서 무해한 은둔자로 조용히 살며, 폭탄을 만드는 바로 그 오두막에서 철학책을 읽었습니다. 그리고 자신의 가족을 거부했습니다.
4. 판결에 대한 태도: 뉘우침은 없었습니다. 자신의 사상이 병의 산물로 취급될까 두려워 정신질환 변론을 거부했고, 모든 혐의를 인정했습니다.
5. 자기 합리화: '산업사회로부터 인류를 해방하는 자'를 자처하며 이데올로기로 폭력을 정당화했습니다.
6. 심리적 방아쇠와 임계점: 16세에 하버드에 입학한 신동. 1959년부터 1962년까지 심리학자 헨리 머리의 스트레스 연구에 참여한 22명의 학생 중 한 명으로, 개인의 신념을 공격당하는 심문을 받았습니다.
7. 시그니처 vs. 수법(MO): MO는 나무와 파이프, 폐자재로 만들고 흔적을 깎아낸 수제 폭탄. 시그니처는 'FC' 표식과 자신의 사상을 세상이 읽기를 바라는 갈망이었고, 바로 그것이 정체를 드러냈습니다.
8. 행동의 에스컬레이션: 학자에 대한 위협에서 첫 사망자(휴 스크러턴, 1985년 12월 11일), 6년간의 침묵, 그리고 1994~1995년의 치명적인 폭탄과 선언문 게재를 요구한 최후통첩으로.
9. 후광 효과와 사각지대: 천재적인 지성과 자연을 사랑하는 은둔자의 이미지가 위험을 가렸습니다. 17년간의 물증 수사는 막혔고, 지울 수 없던 지문은 문체였습니다.
10. 피해자학과 3가지 위험 신호: ① 이데올로기적 증오를 동반한 극단적 사회적 고립 ② 수상한 소포(과도한 우표, 발신인 주소 없음, 두꺼운 테이프, 이상한 냄새) ③ 가족에 대한 맹목적 충성보다 양심을 앞세우기.

⏱ 챕터(타임라인)
00:00 Intro
[측정 전] 제1막 · 사건의 발단과 첫 번째 흔적
[측정 전] 제2막 · 은둔 생활과 마음의 구획화
[측정 전] 제3막 · 두뇌 싸움과 자기 합리화의 붕괴
[측정 전] 제4막 · 법언어학과 수사의 전환점
[측정 전] 제5막 · 판결과 생존을 위한 위험 신호

⚠️ 시청 전 유의사항
• 본 콘텐츠는 청소년에게 적합하지 않을 수 있습니다.
• 본 영상은 범죄심리학 및 교육적 관점에서의 분석 콘텐츠이며, 의학적, 심리학적 또는 법률적 조언을 대신할 수 없습니다.
• 공식 공개 기록(법원 판결문, 수사 기록, 언론 보도)을 바탕으로 제작되었습니다.
  심리학적 틀은 행동을 설명하기 위한 것이며 임상 진단이 아닙니다.
  특정인을 비방하거나 단죄하려는 의도가 전혀 없습니다.
• 등장하는 올빼미(호스트), 늑대(수사관), 여우(심리학자), 양(증인), 고양이(시청자)는 연출을 위한 가상 캐릭터입니다.
• 본 영상의 음성, 시각 자료 및 음악은 AI 기술을 활용하여 제작되었습니다.

📚 참고자료 및 출처(References)
▸ 수사기관·법무부
• FBI — Unabomber — {SRC['fbi']}
• FBI (2021) — The Words of a Killer — {SRC['fbi21']}
• 미국 법무부 (1996.6.18) — 새크라멘토 기소 — {SRC['doj']}
▸ 판결·언론
• 뉴욕 타임스 (1998.5.5) — 종신형 4회와 징역 30년 — {SRC['nyt']}
• 워싱턴 포스트 (1995.9.19) — 선언문 게재 — {SRC['wapo']}
▸ 심리학·법언어학
• 디 애틀랜틱 (2000.6) — 하버드와 헨리 머리의 연구 — {SRC['atl']}
• Language Log (2006) — 제임스 피츠제럴드와 "eat your cake" 속담 — {SRC['ll']}

🆘 아동학대 예방 및 위기 상담전화
• 아동학대 신고전화: 112 (경찰청)
• 보건복지상담센터: 129
• 자살예방 상담전화: 109 (24시간 운영)

{HIGGS}

#AmberEyes #TrueCrime #범죄심리학 #테드카진스키 #유나바머 #법언어학 #실제사건 #사건파일
"""

JOBS = (
    ("vi", VI, [P / "Tap34" / "mo_ta.txt", P / "Tap34" / "xuat_ban" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap34_EN" / "mo_ta_EN.txt", P / "Tap34_EN" / "xuat_ban" / "description.txt",
                P / "Tap34_EN" / "xuat_ban" / "mo_ta.txt"]),
    ("ja", JA, [P / "Tap34_JA" / "mo_ta_JA.txt", P / "Tap34_JA" / "xuat_ban" / "description.txt",
                P / "Tap34_JA" / "xuat_ban" / "mo_ta.txt"]),
    ("ko", KO, [P / "Tap34_KO" / "mo_ta_KO.txt"]),
)

SIMPLIFIED = set("罗爱这时说对为后发经过们认识记访许论译调课谁让边远连运达进选适"
                 "钟镇银钱铁错闻队阴阵际难离稳穷灵显惊术极权杀伤药检变儿军农"
                 "产业务员单厂历压厌厉卖齐齿龄龙买卖头鸟亿仅从众优伤价")
BAN = ("99%", "99 %", "ninety-nine", "right hand", "bàn tay phải", "ADX", "schizophren", "tâm thần phân liệt")

check_only = "--check" in sys.argv
fail = False
for lang, txt, outs in JOBS:
    problems = []
    if len(txt) > LIMIT:
        problems.append(f"VƯỢT {LIMIT}: {len(txt)} ký tự")
    if "\ufeff" in txt or "\x00" in txt:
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
    if lang in CH:
        for t in CH[lang]:
            if f"\n{t} " not in txt:
                problems.append(f"thiếu mốc chương {t}")
    print(f"[{'ĐẠT' if not problems else 'TRƯỢT'}] {lang.upper()}: {len(txt)} ký tự / {LIMIT}"
          + (f" · chương {' '.join(CH[lang])}" if lang in CH else " · chương: CHƯA ĐO (chưa có video KO)"))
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

print("\nCHỈ KIỂM" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trước"))
sys.exit(1 if fail else 0)
