#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 32 — sinh mô tả YouTube (VI / EN / JA) theo khuôn Tập 31.

Vì sao có file này (thay cho `_make_desc_t32.py` cũ):
- Bản cũ (03/12/2026) chỉ 2006/2037/1083 ký tự, THIẾU khối "10 chỉ dấu tâm lý" của Tập 31,
  và để ô giữ chỗ nguồn ⇒ chặn đăng.
- Bản này: đủ 10 chỉ dấu (theo đúng nội dung kịch bản 240 câu), nguồn công khai ĐÃ đối chiếu,
  thêm dòng ghi công Higgs (QUY_TAC_AUDIO_HIGGS.md §2 — Tập 32 dùng Higgs).

Mốc chương: câu thoại ĐẦU TIÊN của mỗi hồi (đúng quy ước `package.act_start_times`),
đã kiểm chứng trên CHÍNH 3 file mp4 (`.work/_qc_chapter_t32.py` + montage_*.png):
tại mỗi mốc, badge vai đổi sang người nói đầu hồi mới.

Cổng: len(text) ≤ 5000 (đo trên file thật, A11 #86) · không BOM/NUL ·
JA không chứa chữ Hán chỉ có trong tiếng Trung (bộ CN2JP từ corpus thật).

    py -3 .work/_make_desc_t32_v2.py           # ghi file
    py -3 .work/_make_desc_t32_v2.py --check   # chỉ đo, không ghi
"""
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
sys.path.insert(0, str(Path(__file__).parent))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _ja_scan_cn_only import CN2JP  # noqa: E402  (bộ chữ Trung -> chữ Nhật, lấy từ corpus thật)

LIMIT = 5000
HIGGS = "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio"

VI = f"""Tập 32: Hồ Sơ Trương Tử Cường — Tướng Cướp Thế Kỷ & Tâm Lý Con Bạc Bệnh Lý Hồng Kông | Tâm lý học tội phạm: Giải mã 10 chỉ dấu tâm lý & 3 bài học an ninh | Amber eyes

Thập niên 1990, ngay trước thời điểm Hồng Kông trở về với Trung Quốc, chuỗi vụ cướp xe bọc thép chở tiền tại sân bay Khải Đức và bắt cóc tống tiền hai gia tộc hào môn giàu nhất Hồng Kông — con trai cả của Lý Gia Thành và Quách Bính Tương, Chủ tịch Tập đoàn Tân Hồng Cơ — đã rúng động cả châu Á, với tổng tiền chuộc được yêu cầu lên tới gần hai tỷ đô la Hồng Kông. Trương Tử Cường, kẻ tự xưng là Big Boss, bị bắt tại Quảng Đông tháng 1/1998 và thi hành án tử hình tại Quảng Châu cùng năm.

Amber eyes không khai thác yếu tố giật gân, mà tiếp cận hồ sơ này dưới lăng kính khoa học hành vi qua Hệ sinh thái 10 chỉ dấu tâm lý (§A2c):
1. ẢNH HƯỞNG XÃ HỘI: Cú sốc khi những gia tộc được coi là an toàn nhất Hồng Kông lại thành mục tiêu; truyền thông và nỗi sợ của dân chúng càng củng cố ảo tưởng "kẻ đặc biệt" của hắn.
2. VẬT HÓA NẠN NHÂN: Sự phi nhân hóa (Dehumanization) biến con người thành "món hàng béo bở" để đổi lấy tiền bạc và danh vọng.
3. NGƯỜI THÂN & CHIA NGĂN: Cơ chế Chia ngăn nhận thức (Compartmentalization) giúp hắn tin rằng tiền bạc và quan hệ luật pháp cũ vẫn cứu được tình thế — ngay cả khi đã sa lưới.
4. THÁI ĐỘ TRƯỚC BẢN ÁN: Vẫn ngang ngạnh đòi dẫn độ về Hồng Kông — nơi không áp dụng án tử hình — để thuê luật sư như năm 1995; ảo tưởng chỉ sụp đổ khi bằng chứng về vũ khí và chất nổ trên đại lục được đưa ra.
5. TỰ BÀO CHỮA: Tự huyễn hoặc là "nhân vật anh hùng dám thách thức trật tự tư bản" và hợp lý hóa rằng tỷ phú nên "chia sẻ" tài sản cho kẻ dám mạo hiểm tính mạng.
6. NGÒI NỔ & ĐIỂM GÃY: Tuổi thơ bần hàn và mặc cảm tự ti tạo nên cơ chế bù trừ cực đoan; điểm gãy năm 1995 — được trắng án ngay tại toà — bị hắn đọc là bằng chứng mình đứng trên cả luật pháp.
7. SIGNATURE VS. MO: MO là lên kế hoạch bắt cóc trên các cung đường di chuyển cố định của nạn nhân; Signature là nhu cầu bắt buộc đối phương phải quỳ gối thừa nhận sự thống trị tuyệt đối.
8. LEO THANG ẢO TƯỞNG: Từ cướp xe bọc thép (1990–1991) → trắng án 1995 → hai vụ bắt cóc 1996–1997 → âm mưu tàng trữ hơn 800 kg thuốc nổ; ngưỡng kích thích ngày càng cao, tiền chỉ còn là công cụ tạo cơn hưng phấn.
9. HÀO QUANG & ĐIỂM MÙ: Hiệu ứng Hào quang (Halo Effect) quanh hình tượng "Đại Phú Hào" cùng điểm mù an ninh của giới tài phiệt — đi lại trên cung đường cố định, không có cận vệ vũ trang 24/24 — đã tê liệt hệ thống cảnh báo.
10. NẠN NHÂN HỌC & 3 BÀI HỌC AN NINH: Sự mong manh của những người thừa kế không được bảo vệ; 3 bài học — nhận diện sớm nguy cơ nghiện cờ bạc và leo thang adrenaline; xây dựng quy trình bảo vệ chuyên nghiệp, xóa bỏ điểm mù thói quen; không kẽ hở tư pháp nào dung túng vĩnh viễn cho tội ác.

⏱ MỐC CHƯƠNG
00:00 Intro
00:23 Hồi 1 · Tướng cướp thế kỷ & màn thách thức tư pháp Khải Đức
08:52 Hồi 2 · Đòn cân não với gia tộc hào môn bậc nhất
16:12 Hồi 3 · Vòng xoáy bạc bệnh lý & phi vụ tống tiền thứ hai
23:05 Hồi 4 · Chuyên án 9810 & cú ngã tại đại lục
28:57 Hồi 5 · Phán quyết đầu cầu Quảng Châu & bài học về giới hạn an toàn

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; mang tính giáo dục, phân tích dưới góc nhìn tâm lý học tội phạm và không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Thông tin dựa trên tư liệu công khai — xem nguồn bên dưới. Kênh không nhằm kết tội, bôi nhọ hay cổ suý bất kỳ cá nhân nào. Khung tâm lý học dùng để giải thích hành vi, không phải chẩn đoán lâm sàng đối với người thật.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ, không phải người thật; lời thoại của Điều tra viên, Chuyên gia và Nhân chứng là lời dựng lại dựa trên tư liệu. Giọng đọc, hình ảnh và âm nhạc được tạo cho kênh bằng công cụ AI.

📚 NGUỒN THAM KHẢO & ĐỐI CHIẾU
▸ Toà án Hồng Kông — HCA 7228/1991 (vụ cướp Khải Đức, 167 triệu HKD) — https://vlex.hk/vid/the-republic-national-bank-862482350
▸ Toà án Hồng Kông — HCMP 4/1992 (phiên toà 1992) — https://vlex.hk/vid/the-queen-v-cheung-862484688
▸ Chính phủ Hồng Kông — phản hồi chính thức về vụ án (01/11/1998) — https://www.info.gov.hk/gia/general/199811/01/response.htm
▸ SCMP — trắng án năm 1995 (23/06/1995) — https://www.scmp.com/article/121996/kai-tak-case-man-goes-free
▸ SCMP — tiền chuộc 1,38 tỷ + 600 triệu HKD — https://www.scmp.com/article/321916/held-ransom
▸ Los Angeles Times — tuyên án tử hình & tranh luận tài phán (05/12/1998) — https://www.latimes.com/archives/la-xpm-1998-dec-05-mn-50749-story.html
▸ Wikipedia — Cheung Tze-keung — https://en.wikipedia.org/wiki/Cheung_Tze-keung

🆘 Nếu bạn biết một trẻ em đang bị bạo hành, hãy gọi Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí 24/7).

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #TamLyToiPham #TruongTuCuong #CheungTzeKeung #HongKong #KhaiDuc #PathologicalGambling #AnToanCaNhan
"""

EN = f"""Ep 32: The Cheung Tze-keung File — The Century's Master Robber & the Pathological Gambler Psychology of Hong Kong | Criminal Psychology: 10 Psychological Indicators & 3 Security Lessons | Amber eyes

In the 1990s, just before Hong Kong's handover, armored cash-truck robberies at Kai Tak Airport and the ransom kidnappings of Hong Kong's two wealthiest families — Li Ka-shing's eldest son Victor Li and Sun Hung Kai Properties chairman Walter Kwok — shook all of Asia, with ransoms demanded approaching two billion Hong Kong dollars. Cheung Tze-keung, who called himself "Big Boss", was arrested in Guangdong in January 1998 and executed in Guangzhou that year.

Amber eyes does not sensationalize; it dissects this dossier through behavioral science and the 10-Indicator Psychological Ecosystem (§A2c):
1. SOCIAL IMPACT: The shock of seeing Hong Kong's "safest" families become targets; media attention and public fear only reinforced his delusion of being exceptional.
2. OBJECTIFICATION OF VICTIMS: Dehumanization turning a human being into a "prize" to be traded for money and fame.
3. FAMILY & COMPARTMENTALIZATION: Cognitive compartmentalization let him believe money and old legal connections could still rescue him — even after his arrest.
4. ATTITUDE TOWARD VERDICT: Still defiant, he demanded extradition to Hong Kong, where the death penalty does not apply, hoping to hire lawyers as in 1995; the illusion collapsed only when mainland evidence of arms and explosives appeared.
5. SELF-JUSTIFICATION: Casting himself as a "hero daring to challenge the capitalist order" and rationalizing that billionaires owed "a share" to those willing to risk their lives.
6. TRIGGERS & BREAKING POINTS: A childhood in poverty and deep insecurity built an extreme compensatory mechanism; he read the 1995 acquittal as proof that he stood above the law.
7. SIGNATURE VS. MO: MO was planning kidnappings along the victims' fixed daily routes; Signature was the compulsion to make the other side kneel and acknowledge his absolute dominance.
8. ESCALATION OF DELUSION: From armored-truck robberies (1990–1991) → the 1995 acquittal → two kidnappings (1996–1997) → a plot to stockpile over 800 kg of explosives; his stimulation threshold kept rising and money became just a tool for the next rush.
9. HALO EFFECT & BLIND SPOTS: The Halo Effect around the "Big Spender" image, plus the security blind spots of the tycoon class — fixed daily routes, no round-the-clock armed protection — paralyzed the warning system.
10. VICTIMOLOGY & 3 SECURITY LESSONS: The vulnerability of unprotected heirs; 3 lessons — recognize early the danger of pathological gambling and adrenaline escalation; build professional protection and remove routine blind spots; no legal loophole shields crime forever.

⏱ CHAPTERS
00:00 Intro
00:23 Act 1 · The Century's Master Robber & the Judicial Defiance at Kai Tak
08:27 Act 2 · A Psychological Standoff with Asia's Wealthiest Dynasty
15:34 Act 3 · The Pathological Gambling Spiral & the Second Extortion Plot
22:02 Act 4 · Operation 9810 & the Downfall on the Mainland
27:24 Act 5 · The Guangzhou Verdict & Lessons on Security Boundaries

⚠️ DISCLAIMER
• Not suitable for children; intended for educational and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Information is based on public records (see sources below). This channel does not intend to accuse, defame, or glorify any individual. The psychological framework explains behavior; it is not a clinical diagnosis of a real person.
• Owl, Wolf, Fox, Sheep, and Cat are illustrative characters, not real people; dialogue for the Investigator, Expert, and Witnesses is reconstructed from public records. Voiceover, visuals, and music were created for this channel with AI tools.

📚 REFERENCES & VERIFICATION
▸ Hong Kong High Court — HCA 7228/1991 (Kai Tak heist, HK$167m) — https://vlex.hk/vid/the-republic-national-bank-862482350
▸ Hong Kong High Court — HCMP 4/1992 (the 1992 trial) — https://vlex.hk/vid/the-queen-v-cheung-862484688
▸ HKSAR Government — official response on the case (Nov 1, 1998) — https://www.info.gov.hk/gia/general/199811/01/response.htm
▸ SCMP — the 1995 acquittal (Jun 23, 1995) — https://www.scmp.com/article/121996/kai-tak-case-man-goes-free
▸ SCMP — ransoms of HK$1.38bn + HK$600m — https://www.scmp.com/article/321916/held-ransom
▸ Los Angeles Times — death sentence & jurisdiction debate (Dec 5, 1998) — https://www.latimes.com/archives/la-xpm-1998-dec-05-mn-50749-story.html
▸ Wikipedia — Cheung Tze-keung — https://en.wikipedia.org/wiki/Cheung_Tze-keung

🆘 If you know a child experiencing abuse or neglect, contact your local child protection helpline (Vietnam: 111, free 24/7).

{HIGGS}

#AmberEyes #TrueCrime #CriminalPsychology #CheungTzeKeung #HongKong #PathologicalGambling
"""

JA = f"""第32話：張子強事件 — 世紀の強盗王と香港における病的ギャンブラーの心理｜犯罪心理学：10の心理指標と3つの防犯の教訓｜Amber eyes

1990年代、香港返還の直前、啓徳空港での現金輸送車強奪事件と、香港最高峰の財閥一族（李嘉誠氏の長男、および新鴻基地産主席の郭炳湘氏）に対する誘拐・身代金強要事件がアジア全体を震撼させました。要求された身代金の総額は20億香港ドル近くに達します。自ら「ビッグ・ボス」と称した張子強（チャン・ジーキョン）は1998年1月に広東省で逮捕され、同年、広州で死刑が執行されました。

Amber eyesは扇情的な演出に頼らず、「10の心理・行動指標エコシステム（§A2c）」に基づき、行動科学の視点から本事件の深層を解剖します。
1. 社会的影響：香港で最も安全だと考えられていた一族が標的となった衝撃。報道の注目と市民の恐怖が、「自分は特別な存在だ」という彼の妄想をさらに強化しました。
2. 被害者のモノ化：人間を「換金できる商品」としてしか見ない非人間化（Dehumanization）。
3. 家族関係と区画化：認知の区画化（Compartmentalization）により、逮捕後も「金と古い人脈で状況を打開できる」と信じ続けた心理。
4. 判決への態度：死刑制度のない香港への移送を要求し、1995年と同様に弁護士を雇って切り抜けようとした。武器と爆発物に関する大陸側での証拠が示されて初めて、妄想は崩壊しました。
5. 自己正当化：自らを「資本秩序に挑む英雄」と位置づけ、資産家が危険を冒す自分に「取り分」を分けるのは当然だと合理化した。
6. 引き金と臨界点：貧困の幼年期と強い劣等感が極端な代償機制を形成。1995年の法廷での無罪判決を、「自分は法を超えている」という証拠と解釈した。
7. シグネチャーと手口（MO）：MOは被害者の決まった移動ルートを突く誘拐計画。シグネチャーは、相手を跪かせて絶対的支配を認めさせることへの執着。
8. 妄想のエスカレーション：現金輸送車強奪（1990〜1991年）→1995年の無罪→1996〜1997年の誘拐2件→800kg超の爆発物貯蔵計画。刺激の閾値は上がり続け、金は単なる「快感の道具」になった。
9. ハロー効果と盲点：「大富豪」のイメージに対するハロー効果と、富豪層の警備上の盲点（固定ルート、24時間体制の武装警護なし）が周囲の警戒を麻痺させた。
10. 被害者学と3つの防犯の教訓：警護されていない後継者の脆弱性。3つの教訓 — 病的ギャンブルとアドレナリン依存の危険を早期に察知すること／専門的な警護体制を築き、常習的な盲点をなくすこと／法の抜け穴が犯罪を永久に守ることはない。

⏱ チャプター
00:00 オープニング
00:23 第1幕 · 世紀の強盗王と啓徳空港の司法への挑戦
10:21 第2幕 · 香港最高峰の財閥一族との神経戦
19:06 第3幕 · 病的ギャンブルの渦と第二の恐喝事件
27:14 第4幕 · 「9810」特命捜査と本土での転落
33:48 第5幕 · 広州での審判と安全の限界に関する教訓

⚠️ ご視聴にあたっての注意事項
• 本動画はお子様向けではありません。教育目的および犯罪心理学の観点からの分析・解説コンテンツであり、医学的、心理学的、または法的なアドバイスに代わるものではありません。
• 公開記録（裁判資料、報道記録等）に基づいて制作されています。特定の個人を告発、中傷、または美化する意図は一切ありません。動画内の心理分析は行動を説明するための理論的枠組みであり、実在の人物に対する臨床診断ではありません。
• 登場するキャラクター（フクロウ、オオカミ、キツネ、羊、猫）は演出用の架空のキャラクターです。捜査官、心理学者、証人の発言は公開記録に基づいて構成された再現です。音声、画像、音楽はAIツールを活用して制作されています。

📚 参考文献・照合資料
▸ 香港高等法院 — HCA 7228/1991（啓徳空港強奪事件、約1億6700万香港ドル）— https://vlex.hk/vid/the-republic-national-bank-862482350
▸ 香港高等法院 — HCMP 4/1992（1992年の公判）— https://vlex.hk/vid/the-queen-v-cheung-862484688
▸ 香港特別行政区政府 — 本件に関する公式回答（1998年11月1日）— https://www.info.gov.hk/gia/general/199811/01/response.htm
▸ SCMP — 1995年の無罪判決（1995年6月23日）— https://www.scmp.com/article/121996/kai-tak-case-man-goes-free
▸ SCMP — 身代金13億8000万＋6億香港ドル — https://www.scmp.com/article/321916/held-ransom
▸ Los Angeles Times — 死刑判決と管轄権をめぐる論争（1998年12月5日）— https://www.latimes.com/archives/la-xpm-1998-dec-05-mn-50749-story.html
▸ Wikipedia — Cheung Tze-keung — https://en.wikipedia.org/wiki/Cheung_Tze-keung

🆘 児童虐待に関する相談窓口
もし虐待を受けている子ども、または虐待の疑いがある子どもに気づいた場合は、児童相談所虐待対応ダイヤル「189（いちはやく）」（通話料無料・24時間対応）へご連絡ください。緊急の場合は110番または119番通報を行ってください。

{HIGGS}

#AmberEyes #TrueCrime #犯罪心理学 #張子強 #香港 #病的ギャンブル #防犯
"""

JOBS = (
    ("vi", VI, [P / "Tap32" / "mo_ta.txt"]),
    ("en", EN, [P / "Tap32_EN" / "mo_ta.txt", P / "Tap32_EN" / "description.txt"]),
    ("ja", JA, [P / "Tap32_JA" / "mo_ta.txt", P / "Tap32_JA" / "description.txt"]),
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
    status = "ĐẠT" if not problems else "TRƯỢT"
    print(f"[{status}] {lang.upper()}: {n} ký tự / {LIMIT}")
    for p in problems:
        print("   - " + p)
        fail = True
    if problems or check_only:
        continue
    for o in outs:
        o.write_text(txt, encoding="utf-8", newline="\n")
        print(f"   -> {o.relative_to(R)}")

print("\nCHƯA GHI (chỉ kiểm)" if check_only else ("\nĐÃ GHI" if not fail else "\nKHÔNG GHI — sửa lỗi trên trước"))
sys.exit(1 if fail else 0)
