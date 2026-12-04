#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh mo ta TikTok cho TAP 07 (VI / EN / JA) — 5 clip x 2 ban (Dai/Ngan) x 3 ngon ngu.

Chuan tham chieu: 02_SAN_XUAT/TIKTOK/Tap06{,_EN,_JA}/MoTa_{Dai,Ngan}_TK*.txt

Nguon su lieu (da DO tren file thanh pham, khong dung bo tron):
  - Loi thoai tung clip: 02_SAN_XUAT/TIKTOK/Tap07{,_EN,_JA}/timeline_tk{1..5}.json
  - Thoi luong tap YouTube: BaoCao_DungVideo_Tap07_20261109.md
      VI 1874,40 s = 31:14 -> "31 phut"   EN 1731,38 s = 28:51 -> "29-minute"
      JA 2035,97 s = 33:56 -> "34 phu"
  - Ho so vu an: 02_SAN_XUAT/Ho_So_Toi_Pham/Tap07/xuat_ban/mo_ta.txt (nguon da doi chieu)

Chay:  py -3 .work/_build_t07_mota.py
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
TK = ROOT / "02_SAN_XUAT" / "TIKTOK"

# --------------------------------------------------------------------------
# 1. HOOK (cau mo dau that cua tung clip, lay nguyen tu timeline)
# --------------------------------------------------------------------------
HOOK = {
    "vi": {
        1: "Không hung khí, không xô xát, cách xa năm mươi sáu cây số. Nhưng bản án ngộ sát lịch sử vẫn được tuyên.",
        2: "Hai ngày trước khi bạn trai qua đời, cô ta đã nhắn tin khóc lóc báo tin tang sự. Vở kịch đã dựng thì không thể để đổ bể.",
        3: "Ban ngày là nữ sinh gương mẫu làm từ thiện. Ban đêm, cô ta biến sinh mạng của bạn trai thành đạo cụ sân khấu.",
        4: "“Tớ đã nói chuyện điện thoại với anh ấy. Anh ấy sợ hãi bước ra khỏi xe, nhưng tớ đã bảo anh ấy hãy quay trở lại.”",
        5: "Màn hình điện thoại có thể biến thành chiếc bẫy đoạt mạng. Bốn tín hiệu cảnh báo đỏ bạn nhất định phải khắc cốt ghi tâm.",
    },
    "en": {
        1: "No weapon, no physical struggle, thirty-five miles apart. Yet a historic manslaughter verdict was handed down.",
        2: "Two days before he passed away, she texted friends grieving his death. Once scripted, the play could not fail.",
        3: "By day, a sweet high school girl doing charity. By night, she turned her boyfriend’s life into a theatrical stage prop.",
        4: "“I was on the phone with him. He got out of the car because he was scared, and I told him to get back in.”",
        5: "Your phone screen can become a lethal predatory trap. Four digital survival red flags you must never ignore.",
    },
    "ja": {
        1: "凶器もなく、争いもなく、56キロも離れていた。それでも歴史的な過失致死罪が宣告された。",
        2: "彼が息を引き取る2日も前に、彼女は友人に追悼メッセージを送っていた。開幕した悲劇を中止することは許されなかった。",
        3: "昼はボランティアに励む真面目な少女。夜は恋人の命を自らのスポットライトのための小道具に変えた。",
        4: "『彼が怖くなって車から出たんだけど、私が車に戻るように言ったの。』深夜に届いた戦慄の告白。",
        5: "スマートフォンの画面が命を奪う罠に変わる。決して見過ごしてはならない4つの警戒サイン。",
    },
}

# --------------------------------------------------------------------------
# 2. DONG CHI DAU TAM LY (tuong ung 10 chi dau A2c)
# --------------------------------------------------------------------------
MARK = {
    "vi": {
        1: "#1 · #4 — Dư chấn xã hội & Bản ngã ái kỷ sụp đổ.",
        2: "#6 · #8 — Ngòi nổ tâm lý & Quỹ đạo leo thang ảo tưởng.",
        3: "#3 · #7 — Chia ngăn tâm lý & Chữ ký tâm lý của kẻ thủ ác.",
        4: "#2 · #5 — Vật hóa nạn nhân & Hệ thống tự bào chữa.",
        5: "#10 — Nạn nhân học & 4 tín hiệu cảnh báo đỏ sinh tồn.",
    },
    "en": {
        1: "#1 · #4 — Societal Impact & Narcissistic Collapse.",
        2: "#6 · #8 — Psychological Tipping Point & the Escalation of Illusion.",
        3: "#3 · #7 — Compartmentalization & the Perpetrator’s Psychological Signature.",
        4: "#2 · #5 — Victim Objectification & the Neutralization System.",
        5: "#10 — Victimology & Four Survival Red Flags.",
    },
    "ja": {
        1: "#1 · #4 — 社会的衝撃と自己愛的自我の崩壊。",
        2: "#6 · #8 — 心理的トリガーと破綻点、妄想のエスカレーション。",
        3: "#3 · #7 — 心理的分離と加害者の心理的署名。",
        4: "#2 · #5 — 被害者の客体化と自己正当化の仕組み。",
        5: "#10 — 生存警戒シグナル（4つのレッドフラグ）。",
    },
}

MARK_PREFIX = {
    "vi": "Chỉ dấu tâm lý chuyên sâu:",
    "en": "In-depth Psychological Analysis: Markers",
    "ja": "深層心理学的プロファイリング：心理指標",
}

# --------------------------------------------------------------------------
# 3. THE HO SO (3 doan, giong Tap06: cung mot noi dung cho ca 5 clip)
# --------------------------------------------------------------------------
BODY = {
    "vi": [
        "Sáng 13/7/2014, tại bãi đỗ xe Kmart ở Fairhaven, Massachusetts, cảnh sát phát hiện Conrad Roy III (18 tuổi) tử vong trong chiếc xe bán tải Ford F-250 của chính mình. Vừa mới nhận được bằng thuyền trưởng tàu kéo danh giá, Conrad vẫn phải vật lộn với những cơn trầm cảm nặng nề. Khi thám tử trích xuất điện thoại, họ đã khai quật hơn 20.000 tin nhắn văn bản — và ở đầu bên kia, cách đó 56 ki lô mét, là Michelle Carter, 17 tuổi, nữ sinh ở Plainville. Thay vì cứu giúp, cô ta đã biến nỗi đau của bạn trai thành một sân khấu ảo để thỏa mãn cơn khát bệnh lý được chú ý.",
        "Đêm 12/7/2014, khi Conrad hoảng sợ bước ra khỏi xe để tìm đường sống, Michelle đã lạnh lùng ra lệnh qua điện thoại: “Hãy quay trở lại xe ngay lập tức”. Trước đó, cô ta đã viết sẵn kịch bản bi kịch: ngày 10 và 11/7, khi Conrad vẫn còn sống bình thường cùng gia đình, cô ta đã gửi hàng loạt tin nhắn khóc lóc báo tang cho bạn cùng trường, phân vai cho từng người, và chỉ còn thiếu duy nhất một mắt xích — sự ra đi thật sự của chàng trai. Bản án ngộ sát không tự nguyện của Thẩm phán Lawrence Moniz tại Tòa án Thiếu niên Hạt Bristol đã tạo nên một tiền lệ kinh điển thời đại số: lời nói truyền từ xa cũng có thể cấu thành tội giết người.",
        "Hồ sơ đúc kết 4 tín hiệu cảnh báo đỏ sinh tồn — cô lập có hệ thống, kiểm soát cưỡng chế đội lốt quan tâm, tấn công lòng tự trọng và đảo ngược vị thế đạo đức, cùng thói quen nuôi dưỡng bóng tối thay vì tìm kiếm giải pháp y tế. Tháng 8/2017, Michelle Carter bị tuyên 2 năm rưỡi tù giam với 15 tháng phải chấp hành thực tế; vụ án này cũng thúc đẩy Đạo luật Conrad — dự luật hình sự hóa hành vi thao túng dẫn tới tự sát. Tư liệu lịch sử & phân tích tâm lý tội phạm; không thay thế tư vấn y khoa hay pháp lý.",
    ],
    "en": [
        "On the morning of July 13, 2014, at the Kmart parking lot in Fairhaven, Massachusetts, police found 18-year-old Conrad Roy dead inside his own Ford F-250 pickup. Fresh from earning his tugboat captain’s license, Conrad was still battling severe depression. When investigators extracted his phone, they unearthed more than 20,000 text messages — and at the other end of the line, 56 kilometers away in Plainville, sat 17-year-old Michelle Carter. Rather than call for help, she turned her boyfriend’s pain into a virtual stage to feed her pathological hunger for attention.",
        "On the night of July 12, 2014, frightened and stepping out of the truck in search of a way out, Conrad heard Michelle’s cold command through the receiver: “Get back in the truck right now.” She had already scripted the tragedy. On July 10 and 11, while Conrad was still alive and living normally with his family, Michelle sent a flood of grieving texts to her classmates, cast everyone in their roles, and the only thing missing from the play was the young man’s real death. Judge Lawrence Moniz’s historic involuntary manslaughter verdict in the Bristol County Juvenile Court created a defining precedent for the digital age: words spoken from far away can constitute homicide.",
        "The dossier distills four survival red flags — systematic isolation, coercive control disguised as devotion, weaponized guilt and moral inversion, and nurturing darkness over medical intervention. In August 2017 Michelle Carter was sentenced to two and a half years, with 15 months to be served. The case also propelled Conrad’s Law — a bill to criminalize coercive manipulation leading to suicide. Historical archive and criminal psychological analysis; not a substitute for medical or legal advice.",
    ],
    "ja": [
        "2014年7月13日の朝。マサチューセッツ州フェアヘイブンのKmart駐車場で、警察は18歳のコンラッド・ロイが、自分のフォードF-250のピックアップトラックの中で息絶えているのを見つけた。まもなくタグボートの船長免許を取得したばかりのコンラッドは、依然として深い鬱と闘っていた。捜査官が携帯電話の内部メモリをデジタル鑑識にかけると、2万通を超えるテキストメッセージが掘り起こされた。その反対側——56キロメートル以上離れたプレインビルに、17歳のミシェル・カーターがいた。彼女は助けを呼ぶのではなく、恋人の痛みを架空の舞台へと変え、異常な注目欲を満たすための装置にした。",
        "2014年7月12日の夜。車外へ出たコンラッドを怖がらせたその言葉を、ミシェルは受話器越しに冷たく命じた——「今すぐ車の中に戻りなさい」。それより前、彼女は悲劇の脚本を書き上げていた。7月10日と11日、コンラッドがまだ家族と平穏に暮らしていた頃、ミシェルは同級生たちに追悼のメッセージを送り、全員に役を割り当てていた。劇を完成させるために欠けていたのは、青年の実際の死だけだった。ブリストル郡少年裁判所でローレンス・モニーズ判事が下した歴史的な過失致死罪の判決は、遠隔地からの言葉にも犯罪の責任が成立しうるという先例を生んだ。デジタル時代における古典的かつ決定的な判例である。",
        "本件は4つの生存警戒シグナルを鮮明に示す。組織的な孤立化、気配りを装った強圧的支配、自尊心への攻撃と道徳的立場の逆転、そして医療的解決の拒絶と闇の助長。2017年8月、ミシェル・カーターには懲役2年半（実刑15か月）が言い渡され、この事件は自死を煽る操作を刑事罰の対象にする「コンラッド法」法案の推進力にもなった。歴史的資料と犯罪心理学の分析であり、医療や法的な助言に代わるものではない。",
    ],
}

# --------------------------------------------------------------------------
# 4. CTA + HASHTAG (thoi luong tap do tu file thanh pham)
# --------------------------------------------------------------------------
CTA_LONG = {
    "vi": "📺 Xem trọn vẹn tập phim tài liệu 31 phút được phân tích chuyên sâu tại link trong bio kênh Amber Eyes.",
    "en": "📺 Watch the full 29-minute investigative documentary via the link in bio.",
    "ja": "📺 YouTubeにて34分の完全版ドキュメンタリーを公開中 — プロフィールのリンクからご覧ください。",
}
FOLLOW = {
    "vi": "👉 Follow kênh để đồng hành cùng những hồ sơ tâm lý tội phạm chấn động tiếp theo.",
    "en": "👉 Follow Amber Eyes for rigorous criminal psychological profiling.",
    "ja": "👉 アンバー・アイズをフォローして、深層心理の解明を共に見届けてください。",
}
CTA_SHORT = {
    "vi": "📺 Xem trọn vẹn tập phim tài liệu 31 phút tại link trong bio.",
    "en": "📺 Full 29-minute documentary streaming now via our bio link.",
    "ja": "📺 YouTubeで34分の完全版ドキュメンタリーを公開中 — プロフィールのリンクからご覧ください。",
}
FOLLOW_SHORT = {
    "vi": "👉 Nhấn follow @ambereyes.vn để bước vào tâm trí kẻ thủ ác.",
    "en": "👉 Follow @ambereyes.official to venture into the psychology of extreme crime.",
    "ja": "👉 アンバー・アイズをフォローして、深層心理の解明を共に見届けてください。",
}
TAGS_LONG = {
    "vi": "#tamlytoipham #ambereyes #michellecarter #conradroy #hosoanchuyen #khampha #kienthuc #toiphamcothat #podcastvietnam #truecrime #phapluat #tamlyhoc",
    "en": "#truecrime #michellecarter #conradroy #psychology #digitalforensics #crimedocumentary #textingcase #podcast",
    "ja": "#犯罪心理学 #アンバーアイズ #実話 #事件 #ドキュメンタリー #ミシェルカーター #デジタル心理 #プロファイリング #海外事件 #歴史",
}
TAGS_SHORT = {
    "vi": "#tamlytoipham #ambereyes #michellecarter #conradroy #hosoanchuyen #khampha #kienthuc #toiphamcothat #podcastvietnam #truecrime",
    "en": "#truecrime #michellecarter #conradroy #psychology #digitalforensics #crimedocumentary",
    "ja": "#犯罪心理学 #アンバーアイズ #実話 #事件 #ドキュメンタリー #ミシェルカーター",
}

TITLE = {
    "vi": "TẬP 07 · BẢN ÁN GIẾT NGƯỜI BẰNG TIN NHẮN",
    "en": "EPISODE 07 · MANSLAUGHTER BY TEXT MESSAGE",
    "ja": "第07話 · テキストメッセージによる過失致死罪の判決",
}
SUB_TITLE = {
    "vi": "Tập 07 · Bản án giết người bằng tin nhắn — chỉ dấu tâm lý {mark}: {name}",
    "en": "Episode 07 · Manslaughter by Text Message — Psychological Markers {mark}: {name}",
    "ja": "第07話 · テキストによる過失致死罪 — 心理指標 {mark}: {name}",
}
CRED_SHORT = {
    "vi": "Hồ sơ tâm lý tội phạm có thật về Michelle Carter & Conrad Roy dựa trên hồ sơ tòa án Massachusetts và pháp y số.",
    "en": "Authentic criminal psychological breakdown based on Massachusetts court records and digital forensics.",
    "ja": "マサチューセッツ州裁判記録とデジタル鑑識に基づく犯罪心理学ドキュメンタリー。",
}
TEASER_SHORT = {
    "en": {
        1: "Forensic extraction of 20,000 text messages, one cold verbal order, and the historic manslaughter verdict that followed.",
        2: "She scripted the tragedy two days early — then the terror of exposure made finishing it non-negotiable.",
        3: "A daytime charity volunteer, a nighttime architect of a private tragedy — and a trial that exposed her craving for the grieving-girlfriend role.",
        4: "The confession text sent to a classmate — “I told him to get back in.” The prosecution’s smoking gun.",
        5: "The Gift of Fear, distilled into four digital warning signs: isolation, control disguised as care, moral inversion, and darkness over help.",
    },
    "ja": {
        1: "2万通のテキストのデジタル鑑識。冷たく響いた一聲の命令。そしてそれに続いた歴史的な過失致死罪の判決。",
        2: "2日早く書き上げられた悲劇の脚本。発覚を恐れる心が、幕切れを強制した。",
        3: "昼は自発的なボランティア。夜は、所有する悲劇の設計者だった。法廷は、彼女が切望していた悲劇のヒロイン役を暴いた。",
        4: "友人に送られた告白の文——「彼に車に戻るよう指示した」。検察の切り札となった一通。",
        5: "『恐怖という名の贈り物』から導かれた4つのデジタル生存警戒シグナル。孤立化、気配りを装った支配、道徳的立場の逆転、そして闇の助長。",
    },
}

# --------------------------------------------------------------------------
# 5. DONG TEN CLIP -> marker "name" (phan con lai cua dong chi dau)
# --------------------------------------------------------------------------
MARK_NAME = {
    "vi": {k: v.split("— ", 1)[1].rstrip(".") for k, v in MARK["vi"].items()},
    "en": {k: v.split("— ", 1)[1].rstrip(".") for k, v in MARK["en"].items()},
    "ja": {k: v.split("— ", 1)[1].rstrip("。") for k, v in MARK["ja"].items()},
}

DIRS = {"vi": "Tap07", "en": "Tap07_EN", "ja": "Tap07_JA"}


def mark_parts(lang, k):
    """Tra ve (so, ten) cho dong chi dau: vi du '#1 · #4', 'Dư chấn xã hội & ...'"""
    raw = MARK[lang][k]
    if "—" in raw:
        left, right = raw.split("— ", 1)
    else:  # #10 — ...
        left, right = raw.split("— ", 1) if "— " in raw else ("", raw)
    return left.strip(), right.strip().rstrip(".").rstrip("。")


def build_dai(lang, k):
    nums, name = mark_parts(lang, k)
    lines = [f"{HOOK[lang][k]} 👁️", ""]
    lines.append(TITLE[lang])
    lines.append("")
    if lang == "vi":
        lines.append(f"{MARK_PREFIX[lang]} {nums} — {name}.")
    elif lang == "en":
        lines.append(f"{MARK_PREFIX[lang]} {nums} — {name}.")
    else:
        lines.append(f"{MARK_PREFIX[lang]} {nums} — {name}。")
    lines.append("")
    for i, p in enumerate(BODY[lang]):
        if i:
            lines.append("")
        lines.append(p)
    lines.append("")
    lines.append(CTA_LONG[lang])
    lines.append(FOLLOW[lang])
    lines.append("")
    lines.append(TAGS_LONG[lang])
    return "\n".join(lines) + "\n"


def build_ngan(lang, k):
    nums, name = mark_parts(lang, k)
    lines = [f"{HOOK[lang][k]} 👁️", ""]
    if lang == "vi":
        lines.append(SUB_TITLE[lang].format(mark=nums, name=name))
    elif lang == "en":
        lines.append(SUB_TITLE[lang].format(mark=nums, name=name))
    else:
        lines.append(SUB_TITLE[lang].format(mark=nums, name=name.rstrip("。")))
    lines.append(CRED_SHORT[lang])
    lines.append("")
    if lang in TEASER_SHORT:
        lines.append(TEASER_SHORT[lang][k])
        lines.append("")
    lines.append(CTA_SHORT[lang])
    if lang == "vi":
        lines.append(FOLLOW_SHORT[lang])
    elif lang == "en":
        lines.append(FOLLOW_SHORT[lang])
    else:
        lines.append(FOLLOW_SHORT[lang])
    lines.append("")
    lines.append(TAGS_SHORT[lang])
    return "\n".join(lines) + "\n"


def main():
    made = []
    for lang, dirname in DIRS.items():
        out = TK / dirname
        out.mkdir(parents=True, exist_ok=True)
        for k in range(1, 6):
            for kind, builder in (("MoTa_Dai", build_dai), ("MoTa_Ngan", build_ngan)):
                p = out / f"{kind}_TK{k}.txt"
                text = builder(lang, k)
                p.write_text(text, encoding="utf-8", newline="\n")
                made.append((str(p.relative_to(ROOT)), len(text)))
    for rel, n in made:
        print(f"{rel:<46} {n:>5} ky tu")
    print(f"\nTong {len(made)} file da ghi.")


if __name__ == "__main__":
    main()
