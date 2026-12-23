# -*- coding: utf-8 -*-
"""Sinh MoTa_Dai_TK*.txt cho TikTok Tap09 / Tap10 / Tap11 (VI, EN, JA)
theo dung khuon Tap08 (18 dong, hook lay tu SPEC_AUDIO_CLIP cua tung tap;
khoi hashtag o cuoi lay nguyen van tu ban MoTa_Dai cu trong .work/_cu/mota_dai_t09_11_pre_20261218).

- Nguon su that duy nhat cho noi dung: file nay.
- Hook (dong 7) doc truc tiep tu SPEC_AUDIO_CLIP_TAPXX.json -> khong the lech clip.
- Hashtag (dong 18) doc tu ban luu cu cua tung clip/ngon ngu -> khop caption hien hanh.
- Truoc khi ghi: sao luu ban cu vao .work/_cu/mota_dai_t09_11_pre_20261218/.
- QC truoc khi ghi: 16 dong, du 3 y, <= 4000 ky tu, 0 tu cam V9/A9.2 (ban VI),
  khong co dau ba cham, khong co BOM, ghi CRLF (giong cac file Tap08/Tap09-11 hien co).

usage: py -3 .work/_tk_gen_mota_dai_091011.py
"""
import json
import pathlib
import re
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
WORK = ROOT / ".work"
BACKUP = WORK / "_cu" / "mota_dai_t09_11_pre_20261218"

BANNED_VI = [
    "máu", "thi thể", "sát hại", "đòn", "trói", "bầm", "đập",
    "đầu độc", "diệt cỏ", "bỏ đói", "móc áo", "hiếp", "cắt đầu",
    "vâng hãm", "hiếp dâm", "lột da", "ngắt tay", "bóp cổ", "trần trụi",
]

# ---------------------------------------------------------------------------
# NOI DUNG THEO TAP × NGON NGU
# theme: 6 chu de theo clip (TK1..TK6), bam sat 10 chi dau / noi dung clip
# ---------------------------------------------------------------------------
EPISODES = {
    "Tap09": {
        "code": "09",
        "VI": {
            "dir": "Tap09",
            "title": "NGHỆ THUẬT XÓA BỎ BẢN NGÃ",
            "case": "Charles Manson & Thảm kịch Helter Skelter (Los Angeles, 1969)",
            "minutes": 28,
            "label": "CHỦ ĐỀ:",
            "case_label": "VỤ ÁN:",
            "summary_label": "TÓM TẮT PHÂN TÍCH:",
            "insight_intro": "Dưới lăng kính của tâm lý học tội phạm và khoa học hành vi, clip này bóc tách bản chất của:",
            "cta": "📺 XEM TRỌN VẸN HỒ SƠ {minutes} PHÚT TRÊN KÊNH YOUTUBE AMBER EYES (LINK TRONG BIO).",
            "header": "HỒ SƠ TẬP {code}: {title} — CLIP {cid}",
            "paragraph": (
                "Cái chết của nữ diễn viên Sharon Tate cùng bốn nạn nhân khác tại số 10050 Đại lộ Cielo Drive "
                "rạng sáng ngày 9 tháng 8 năm 1969 là một trong những thảm kịch gây chấn động lịch sử tư pháp Mỹ. "
                "Điểm rùng mình và khó hiểu nhất của vụ án này không chỉ nằm ở những dòng chữ nguệch ngoạc trên tường, "
                "mà nằm ở chính danh tính những kẻ thực thi: những thanh niên trẻ từng hát ca đoàn, từng là hoa khôi "
                "trung học, bị một kẻ chưa từng chạm vào hung khí — Charles Manson — thao túng để biến thành công cụ "
                "của ảo tưởng Helter Skelter."
            ),
            "bullets": [
                "Cơ chế thao túng tâm lý và kiểm soát cưỡng chế đã xóa trắng bản ngã của những thanh niên trẻ có học thức.",
                "Cách ảo tưởng Helter Skelter, âm nhạc và sự cô lập địa lý biến lời ca ngây thơ thành công cụ của bạo lực.",
                "Bài học thức tỉnh sâu sắc về ranh giới sinh tồn giữa lòng trung thành mù quáng và sự tỉnh táo của lương tri.",
            ],
            "themes": {
                "TK1": "Chữ ký tâm lý tại hiện trường & Mệnh lệnh cuồng tín từ xa",
                "TK2": "Hiệu ứng Hào quang & Điểm mù xã hội",
                "TK3": "Quỹ đạo leo thang ảo tưởng & Tập dượt kiểm soát vô hình",
                "TK4": "Cỗ máy tẩy não 3 bước & Sự xóa bỏ bản ngã",
                "TK5": "Sự thức tỉnh lương tri & Nạn nhân học",
                "TK6": "Thái độ trước bản án & Ái kỷ bệnh lý",
            },
        },
        "EN": {
            "dir": "Tap09_EN",
            "title": "THE ART OF EGO ERASURE",
            "case": "Charles Manson & The 1969 Helter Skelter Murders (Los Angeles)",
            "minutes": 28,
            "label": "THEME:",
            "case_label": "CASE FILE:",
            "summary_label": "ANALYSIS SUMMARY:",
            "insight_intro": "Key Psychological Insights Explored:",
            "cta": "📺 WATCH THE FULL {minutes}-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).",
            "header": "DOSSIER EPISODE {code}: {title} — CLIP {cid}",
            "paragraph": (
                "The 1969 Cielo Drive murders remain one of the most chilling milestones in modern criminal history. "
                "The most disturbing enigma was not merely the scrawled words left on the walls, but the identity of "
                "those who carried out the crimes: ordinary young people who had sung in church choirs and been crowned "
                "homecoming queens, manipulated by a man who never touched a weapon — Charles Manson — into instruments "
                "of the Helter Skelter delusion."
            ),
            "bullets": [
                "Coercive control mechanisms that systematically erased the identities of educated young followers.",
                "How the Helter Skelter delusion, music, and geographic isolation turned naive idealism into instruments of violence.",
                "Vital behavioral insights on the boundary between blind loyalty and an awake moral conscience.",
            ],
            "themes": {
                "TK1": "Crime Scene Signature & The Fanatical Command from Afar",
                "TK2": "The Halo Effect & Social Blind Spots",
                "TK3": "Escalation of Delusion & Rehearsing Invisible Control",
                "TK4": "The 3-Step Brainwashing Machine & Ego Erasure",
                "TK5": "Awakening of Conscience & Victimology",
                "TK6": "Attitude Before the Verdict & Pathological Narcissism",
            },
        },
        "JA": {
            "dir": "Tap09_JA",
            "title": "自我消滅の技術",
            "case": "チャールズ・マンソンと1969年ヘルター・スケルター事件（ロサンゼルス）",
            "minutes": 28,
            "label": "テーマ：",
            "case_label": "事件名：",
            "summary_label": "分析概要：",
            "insight_intro": "心理学的分析の焦点：",
            "cta": "📺 YouTube「Amber Eyes」にて{minutes}分の本編完全解説を公開中（プロフィールリンクより）。",
            "header": "事件簿 第{code}話：{title} — クリップ {cid}",
            "paragraph": (
                "1969年8月、ロサンゼルスのシエロ・ドライブ10050番地で起きた惨劇は、現代犯罪史に残る最も戦慄すべき"
                "出来事の一つです。この事件の恐ろしさは壁に残された殴り書きだけではなく、実行した者たちの素性にあります。"
                "教会の聖歌隊で歌い、ミス・ハイスクールにも選ばれた普通の若者たちが、凶器に一度も触れていない男"
                "チャールズ・マンソンに操られ、ヘルター・スケルターの妄想を実現する道具へと変えられていったのです。"
            ),
            "bullets": [
                "高学歴の若者たちの自我を組織的に消去していった強制的支配とマインドコントロールの仕組み。",
                "ヘルター・スケルターの妄想、音楽、地理的隔離が純粋な理想を暴力の道具へと変えた過程。",
                "盲目的な忠誠と覚醒した良心の境界線を守るための重要な心理学的洞察。",
            ],
            "themes": {
                "TK1": "現場に残された心理的シグネチャーと遠隔からの狂信的命令",
                "TK2": "ハロー効果と社会的死角",
                "TK3": "妄想のエスカレーションと見えざる支配の予行演習",
                "TK4": "3段階の洗脳装置と自我の消去",
                "TK5": "良心の覚醒と被害者学",
                "TK6": "判決への態度と病的自己愛",
            },
        },
    },
    "Tap10": {
        "code": "10",
        "VI": {
            "dir": "Tap10",
            "title": "CHIẾC HỘP GỖ DƯỚI GẦM GIƯỜNG",
            "case": "Hồ sơ Colleen Stan & vợ chồng Hooker (Red Bluff, California, 1977–1984)",
            "minutes": 34,
            "label": "CHỦ ĐỀ:",
            "case_label": "VỤ ÁN:",
            "summary_label": "TÓM TẮT PHÂN TÍCH:",
            "insight_intro": "Dưới lăng kính của tâm lý học tội phạm và khoa học hành vi, clip này bóc tách bản chất của:",
            "cta": "📺 XEM TRỌN VẸN HỒ SƠ {minutes} PHÚT TRÊN KÊNH YOUTUBE AMBER EYES (LINK TRONG BIO).",
            "header": "HỒ SƠ TẬP {code}: {title} — CLIP {cid}",
            "paragraph": (
                "Năm 1977, Colleen Stan — một phụ nữ trẻ hai mươi tuổi — bước lên chiếc xe van của một cặp vợ chồng "
                "trông có vẻ vô hại. Điểm rùng mình và khó hiểu nhất của hồ sơ này không chỉ nằm ở bảy năm giam giữ "
                "trong bóng tối, mà nằm ở chỗ nạn nhân từng đứng trước cánh cửa mở toang nhưng lại tự nguyện quay về "
                "chiếc hộp gỗ. Đằng sau chiếc hộp trùm đầu cách âm và tổ chức ngầm \"The Company\" hư cấu là một chuỗi "
                "thao túng tâm lý: Hiệu ứng Hào quang, nỗi sợ vô hình, sự bất lực tập nhiễm và gắn kết chấn thương."
            ),
            "bullets": [
                "Cơ chế dựng bẫy Hiệu ứng Hào quang bằng vỏ bọc một gia đình trẻ vô hại.",
                "Cách bóng ma tổ chức ngầm \"The Company\", chiếc hộp gỗ cách âm và sự bất lực tập nhiễm khóa chặt ý chí bỏ trốn của nạn nhân.",
                "Bài học thức tỉnh về ranh giới sinh tồn trước những kẻ thao túng tâm lý bằng nỗi sợ và sự lệ thuộc.",
            ],
            "themes": {
                "TK1": "Hiệu ứng Hào quang & Điểm mù xã hội",
                "TK2": "Chữ ký vs Thủ đoạn MO & Kiểm soát cưỡng chế",
                "TK3": "Hệ thống tự bào chữa & Nỗi sợ vô hình",
                "TK4": "Sự bất lực tập nhiễm & Gắn kết chấn thương",
                "TK5": "Điểm gãy tâm lý & Sự thức tỉnh của người đồng phạm",
                "TK6": "Nạn nhân học & Sự phá tan xiềng xích tâm trí",
            },
        },
        "EN": {
            "dir": "Tap10_EN",
            "title": "THE WOODEN BOX UNDER THE BED",
            "case": "The Colleen Stan Case & The Hooker Couple (Red Bluff, California, 1977–1984)",
            "minutes": 34,
            "label": "THEME:",
            "case_label": "CASE FILE:",
            "summary_label": "ANALYSIS SUMMARY:",
            "insight_intro": "Key Psychological Insights Explored:",
            "cta": "📺 WATCH THE FULL {minutes}-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).",
            "header": "DOSSIER EPISODE {code}: {title} — CLIP {cid}",
            "paragraph": (
                "In 1977, Colleen Stan — a twenty-year-old woman — climbed into a van driven by a young couple who looked "
                "completely harmless. The most chilling enigma of this case lies not only in seven years of captivity in "
                "the dark, but in the fact that the victim once stood before an open door and voluntarily returned to the "
                "wooden box. Behind the soundproof headbox and the fictional underground syndicate \"The Company\" lay a "
                "masterclass in psychological manipulation: the Halo Effect, invisible fear, learned helplessness, and "
                "trauma bonding."
            ),
            "bullets": [
                "How a harmless young family facade constructs a perfect Halo Effect trap.",
                "How the phantom syndicate \"The Company,\" the soundproof wooden box, and learned helplessness locked the victim's will to flee.",
                "Vital lessons on the boundaries of survival against manipulators who weaponize fear and dependency.",
            ],
            "themes": {
                "TK1": "The Halo Effect & Social Blind Spots",
                "TK2": "Signature vs. Modus Operandi & Coercive Control",
                "TK3": "Techniques of Neutralization & Invisible Fear",
                "TK4": "Learned Helplessness & Trauma Bonding",
                "TK5": "Psychological Breaking Point & An Accomplice's Awakening",
                "TK6": "Victimology & Shattering the Mental Chains",
            },
        },
        "JA": {
            "dir": "Tap10_JA",
            "title": "ベッドの下の木箱",
            "case": "コリーン・スタン事件とフッカー夫妻（カリフォルニア州レッドブラフ、1977–1984）",
            "minutes": 34,
            "label": "テーマ：",
            "case_label": "事件名：",
            "summary_label": "分析概要：",
            "insight_intro": "心理学的分析の焦点：",
            "cta": "📺 YouTube「Amber Eyes」にて{minutes}分の本編完全解説を公開中（プロフィールリンクより）。",
            "header": "事件簿 第{code}話：{title} — クリップ {cid}",
            "paragraph": (
                "1977年、20歳のコリーン・スタンは、どこにでもいる無害な若夫婦のワゴン車に乗り込みました。この事件の"
                "最も戦慄すべき点は、闇の中で過ごした七年間の監禁だけでなく、被害者が開け放たれた扉の前で自ら木箱へ"
                "戻っていった事実にあります。防音ヘッドボックスと架空の地下組織「ザ・カンパニー」の背後には、"
                "ハロー効果、見えざる恐怖、学習性無力感、そしてトラウマ・ボンディングという心理操作の連鎖が"
                "隠されていたのです。"
            ),
            "bullets": [
                "無害な若夫婦という仮面が作り出す完璧なハロー効果の罠。",
                "架空の組織「ザ・カンパニー」、防音の木箱、そして学習性無力感が被害者の逃走意志をどう封じ込めたか。",
                "恐怖と依存を武器にする支配者から身を守るための生存境界線の教訓。",
            ],
            "themes": {
                "TK1": "ハロー効果と社会的死角",
                "TK2": "シグネチャー対手口（MO）と強制的支配",
                "TK3": "自己正当化システムと見えざる恐怖",
                "TK4": "学習性無力感とトラウマ・ボンディング",
                "TK5": "心理的限界点と共犯者の覚醒",
                "TK6": "被害者学と心の鎖の解放",
            },
        },
    },
    "Tap11": {
        "code": "11",
        "VI": {
            "dir": "Tap11",
            "title": "CẶP ĐÔI KEN & BARBIE",
            "case": "Paul Bernardo & Karla Homolka (Ontario, Canada, 1987–1995)",
            "minutes": 39,
            "label": "CHỦ ĐỀ:",
            "case_label": "VỤ ÁN:",
            "summary_label": "TÓM TẮT PHÂN TÍCH:",
            "insight_intro": "Dưới lăng kính của tâm lý học tội phạm và khoa học hành vi, clip này bóc tách bản chất của:",
            "cta": "📺 XEM TRỌN VẸN HỒ SƠ {minutes} PHÚT TRÊN KÊNH YOUTUBE AMBER EYES (LINK TRONG BIO).",
            "header": "HỒ SƠ TẬP {code}: {title} — CLIP {cid}",
            "paragraph": (
                "Đầu thập niên 1990, ngôi nhà màu hồng số 57 Đại lộ Bayview Drive tại Port Dalhousie (Ontario) là hình ảnh "
                "mẫu mực của một cặp vợ chồng trẻ xinh đẹp như búp bê Ken & Barbie. Điểm rùng mình và khó hiểu nhất của "
                "hồ sơ này không chỉ nằm ở chuỗi tội ác kéo dài suốt nhiều năm, mà nằm ở chỗ cả một cộng đồng — và cả hệ "
                "thống tư pháp — đã bị đánh lừa bởi vẻ ngoài hào nhoáng: từ Hiệu ứng Hào quang và Điểm mù Ngoại ô, cho "
                "đến bản \"Thỏa thuận với Quỷ dữ\" cùng 6 cuốn băng giấu trên trần nhà."
            ),
            "bullets": [
                "Cơ chế Hiệu ứng Hào quang và Điểm mù Ngoại ô khiến cả cộng đồng mất cảnh giác trước một vỏ bọc hoàn hảo.",
                "Cách Hội chứng Điên cuồng đôi (Folie à Deux) và cơ chế vật hóa biến hai cá nhân lệch lạc thành một buồng cộng hưởng tội ác.",
                "Bài học pháp lý và ranh giới sinh tồn trước chiến thuật đóng vai nạn nhân để thao túng lòng thương hại.",
            ],
            "themes": {
                "TK1": "Hiệu ứng Hào quang & Điểm mù Ngoại ô",
                "TK2": "Quỹ đạo leo thang hành vi — 4 nấc thang tội ác",
                "TK3": "Hội chứng Điên cuồng đôi (Folie à Deux) & Cơ chế vật hóa",
                "TK4": "Điểm gãy tâm lý & Sự sụp đổ của liên minh cộng sinh",
                "TK5": "Hệ thống tự bào chữa & Chiến thuật đóng vai nạn nhân",
                "TK6": "Thái độ trước bản án & Cái giá của sự cả tin",
            },
        },
        "EN": {
            "dir": "Tap11_EN",
            "title": "THE KEN & BARBIE KILLERS",
            "case": "Paul Bernardo & Karla Homolka (Ontario, Canada, 1987–1995)",
            "minutes": 39,
            "label": "THEME:",
            "case_label": "CASE FILE:",
            "summary_label": "ANALYSIS SUMMARY:",
            "insight_intro": "Key Psychological Insights Explored:",
            "cta": "📺 WATCH THE FULL {minutes}-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).",
            "header": "DOSSIER EPISODE {code}: {title} — CLIP {cid}",
            "paragraph": (
                "In the early 1990s, the pink house at 57 Bayview Drive in Port Dalhousie, Ontario, seemed the "
                "picture-perfect home of a glamorous young couple known as the real-life Ken and Barbie. The most "
                "chilling enigma of this case lies not only in a string of crimes spanning years, but in how an entire "
                "community — and even the justice system — was deceived by a glamorous facade: from the Halo Effect and "
                "the Suburban Blind Spot to the notorious \"Deal with the Devil\" and six videotapes hidden in the ceiling."
            ),
            "bullets": [
                "How the Halo Effect and the Suburban Blind Spot lulled an entire community into missing a perfect facade.",
                "How Folie à Deux and the mechanism of objectification turned two warped personalities into an echo chamber of crime.",
                "Vital legal and survival lessons against the manipulative tactic of playing the victim to exploit sympathy.",
            ],
            "themes": {
                "TK1": "The Halo Effect & The Suburban Blind Spot",
                "TK2": "Escalation Trajectory — 4 Stages of Crime",
                "TK3": "Folie à Deux & The Objectification Mechanism",
                "TK4": "Psychological Breaking Point & Collapse of the Symbiotic Alliance",
                "TK5": "Techniques of Neutralization & Victim-Playing Manipulation",
                "TK6": "Attitude Before the Verdict & The Price of Blind Trust",
            },
        },
        "JA": {
            "dir": "Tap11_JA",
            "title": "ケン＆バービー連続殺人事件",
            "case": "ポール・ベルナルドとカーラ・ホモルカ（カナダ・オンタリオ州、1987–1995）",
            "minutes": 39,
            "label": "テーマ：",
            "case_label": "事件名：",
            "summary_label": "分析概要：",
            "insight_intro": "心理学的分析の焦点：",
            "cta": "📺 YouTube「Amber Eyes」にて{minutes}分の本編完全解説を公開中（プロフィールリンクより）。",
            "header": "事件簿 第{code}話：{title} — クリップ {cid}",
            "paragraph": (
                "1990年代初頭、オンタリオ州ポート・ダルハウジーのピンク色の家は、まるで現実のケンとバービーのような"
                "若く美しい夫婦の理想の住まいとして見えていました。この事件の最も戦慄すべき点は、長年にわたる一連の"
                "犯罪だけでなく、地域社会も司法制度すらも華やかな外見に欺かれてしまったことにあります。ハロー効果と"
                "郊外の死角から、悪名高き「悪魔との取引」、そして天井裏に隠された6本のビデオテープまで。"
            ),
            "bullets": [
                "ハロー効果と郊外の死角が、完璧な仮面の裏の危険をいかに見逃させたか。",
                "共有妄想（フォリー・ア・ドゥ）と対象化のメカニズムが、歪んだ二人の人格を犯罪の共鳴室へと変えた過程。",
                "被害者を演じて同情を操る戦術に対する、法的・心理学的な教訓と生存の境界線。",
            ],
            "themes": {
                "TK1": "ハロー効果と郊外の死角",
                "TK2": "エスカレーション軌道 — 4段階の凶行",
                "TK3": "共有妄想（フォリー・ア・ドゥ）と対象化のメカニズム",
                "TK4": "心理的限界点と共生同盟の崩壊",
                "TK5": "自己正当化システムと被害者を演じる心理操作",
                "TK6": "判決への態度と盲信の代償",
            },
        },
    },
}


def load_hooks(ep_key, lang):
    """Doc hook = cau dau tien cua tung clip tu SPEC_AUDIO_CLIP_TAPXX.json."""
    d = EPISODES[ep_key][lang]
    p = TIK / d["dir"] / ("SPEC_AUDIO_CLIP_" + ep_key.upper() + ".json")
    data = json.loads(p.read_text(encoding="utf-8"))
    out = {}
    for cid in ("TK1", "TK2", "TK3", "TK4", "TK5", "TK6"):
        out[cid] = data["clips"][cid]["lines"][0]["text"].strip()
    return out


def load_hashtags(ep_key, lang, cid):
    """Doc dong hashtag cuoi cung cua ban MoTa_Dai cu (da duyet) trong BACKUP."""
    d = EPISODES[ep_key][lang]
    p = BACKUP / d["dir"] / f"MoTa_Dai_{cid}.txt"
    nonempty = [ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
    tags = [tok for tok in nonempty[-1].split() if tok.startswith("#")]
    if not tags or tags[0] != "#AmberEyes" or not (5 <= len(tags) <= 8):
        raise ValueError(f"hashtag cu khong hop le: {p} -> {nonempty[-1]!r}")
    return " ".join(tags)


def build_text(ep_key, lang, cid, hook, hashtags):
    d = EPISODES[ep_key][lang]
    sep = "" if lang == "JA" else " "
    lines = [
        d["header"].format(code=EPISODES[ep_key]["code"], title=d["title"], cid=cid),
        "",
        d["label"] + sep + d["themes"][cid],
        d["case_label"] + sep + d["case"],
        "",
        d["summary_label"],
        hook,
        "",
        d["paragraph"],
        "",
        d["insight_intro"],
    ]
    for i, b in enumerate(d["bullets"], 1):
        lines.append(f"{i}. {b}")
    lines += ["", d["cta"].format(minutes=d["minutes"]), "", hashtags]
    return "\n".join(lines) + "\n"


def validate(ep_key, lang, cid, text):
    errs = []
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 18:
        errs.append(f"so dong = {len(lines)} (can 18)")
    if not lines[17].startswith("#AmberEyes"):
        errs.append("dong 18 khong phai khoi hashtag bat dau bang #AmberEyes")
    n_tags = len([t for t in lines[17].split() if t.startswith("#")])
    if not (5 <= n_tags <= 8):
        errs.append(f"so hashtag = {n_tags} (can 5-8)")
    if lines[16] != "":
        errs.append("thieu dong trong truoc khoi hashtag")
    if "..." in text:
        errs.append("co dau ba cham")
    if len(text) > 4000:
        errs.append(f"do dai {len(text)} > 4000")
    if cid not in lines[0]:
        errs.append("dong 1 thieu ma clip")
    if EPISODES[ep_key]["code"] not in lines[0]:
        errs.append("dong 1 thieu so tap")
    if [lines[11].split(".")[0], lines[12].split(".")[0], lines[13].split(".")[0]] != ["1", "2", "3"]:
        errs.append("thieu du 3 y danh so")
    if lang == "VI":
        low = text.lower()
        for w in BANNED_VI:
            if w in low:
                errs.append(f"tu cam V9: {w!r}")
    for ln in lines:
        if ln != ln.rstrip():
            errs.append("co khoang trang cuoi dong")
            break
    return errs


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    all_ok = True
    plan = []
    for ep_key in ("Tap09", "Tap10", "Tap11"):
        for lang in ("VI", "EN", "JA"):
            d = EPISODES[ep_key][lang]
            hooks = load_hooks(ep_key, lang)
            for cid in ("TK1", "TK2", "TK3", "TK4", "TK5", "TK6"):
                hashtags = load_hashtags(ep_key, lang, cid)
                text = build_text(ep_key, lang, cid, hooks[cid], hashtags)
                errs = validate(ep_key, lang, cid, text)
                rel = pathlib.Path(d["dir"]) / f"MoTa_Dai_{cid}.txt"
                if errs:
                    all_ok = False
                    print(f"[LOI] {rel}: " + "; ".join(errs))
                plan.append((rel, text))

    if not all_ok:
        print("KHONG ghi file nao (co loi QC).")
        return 1

    # Sao luu ban cu (chi doc lap 1 lan; khong ghi de ban sao luu da co)
    for rel, _ in plan:
        src = TIK / rel
        dst = BACKUP / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)

    # Ghi file (CRLF, UTF-8 khong BOM)
    for rel, text in plan:
        out = TIK / rel
        with open(out, "w", encoding="utf-8", newline="\r\n") as f:
            f.write(text)

    # Bao cao do
    print("Da ghi 54 file MoTa_Dai (Tap09/10/11 × VI/EN/JA × TK1..TK6).")
    print("Ban sao luu cu:", BACKUP)
    by_group = {}
    for rel, text in plan:
        g = rel.parent.name
        by_group.setdefault(g, []).append((rel.name, len(text.rstrip("\n")), len(text.encode("utf-8"))))
    for g in sorted(by_group):
        rows = by_group[g]
        chars = [r[1] for r in rows]
        bytes_ = [r[2] for r in rows]
        print(f"- {g}: {len(rows)} file | chars {min(chars)}–{max(chars)} | bytes {min(bytes_)}–{max(bytes_)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
