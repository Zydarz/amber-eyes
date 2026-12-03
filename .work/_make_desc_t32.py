#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 32 — sinh mo_ta.txt (VI) / description.txt + mo_ta.txt (EN, JA).
Không dùng package.py (description_en cần CHU_CO_DINH_EN.md; description_ja lấy tiêu đề VN).
- Mốc chương: câu thoại đầu mỗi hồi trong timeline đo thật (mm:ss, làm tròn — T22).
- Tóm tắt = nguyên văn mục Đề tài / Chủ đề tâm lý của kịch bản (không thêm dữ kiện mới).
- NGUỒN: ô giữ chỗ — K1 chưa đối chiếu cho bản 240 câu, L2 cấm bịa nguồn.
Không ghi đè file đã có (dừng nếu tồn tại)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
W = R / ".work"; P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"

def mmss(t):
    s = int(t + 0.5); return f"{s // 60:02d}:{s % 60:02d}"

def starts(tl):
    out = {}
    for it in tl["items"]:
        out.setdefault(it["act"], it["start"])
    return out

ACTS = {
 "vi": ["Tướng cướp thế kỷ & màn thách thức tư pháp Khải Đức", "Đòn cân não với gia tộc hào môn bậc nhất",
        "Vòng xoáy bạc bệnh lý & phi vụ tống tiền thứ hai", "Chuyên án 9810 & cú ngã tại đại lục",
        "Phán quyết đầu cầu Quảng Châu & bài học về giới hạn an toàn"],
 "en": ["The Century's Master Robber & the Judicial Defiance at Kai Tak", "A Psychological Standoff with Asia's Wealthiest Dynasty",
        "The Pathological Gambling Spiral & the Second Extortion Plot", "Operation 9810 & the Downfall on the Mainland",
        "The Guangzhou Verdict & Lessons on Security Boundaries"],
 "ja": ["世紀の強盗王と啓徳空港の司法への挑戦", "香港最高峰の財閥一族との神経戦", "病的ギャンブルの渦と第二の恐喝事件",
        "「9810」特命捜査と本土での転落", "広州での審判と安全の限界に関する教訓"],
}

def chapters(lang, tl):
    st = starts(tl)
    head = {"vi": "Intro", "en": "Intro", "ja": "オープニング"}[lang]
    lab = {"vi": "Hồi", "en": "Act", "ja": "第{}幕"}[lang]
    rows = [f"00:00 {head}"]
    for a in sorted(st):
        name = ACTS[lang][a - 1]
        n = lab.format(a) if lang == "ja" else f"{lab} {a}"
        rows.append(f"{mmss(st[a])} {n} · {name}")
    return "\n".join(rows)

VI = """Tập 32: Hồ Sơ Trương Tử Cường — Tướng Cướp Thế Kỷ & Tâm Lý Con Bạc Bệnh Lý Hồng Kông | Tâm lý học tội phạm

Chuỗi vụ án cướp xe bọc thép chở tiền tại sân bay Khải Đức và bắt cóc tống tiền hai gia tộc hào môn giàu nhất Hồng Kông (con trai Lý Gia Thành và Quách Bính Tương) thu về gần hai tỷ đô la Hồng Kông do Trương Tử Cường thực hiện trong thập niên 1990; bị bắt tại Quảng Đông năm 1998 và thi hành án tử hình.

Amber eyes phân tích hồ sơ này dưới góc nhìn tâm lý học tội phạm: tâm lý con bạc bệnh lý (Pathological Gambling), sự thèm khát adrenaline và ảo tưởng quyền lực tối thượng (God Complex), chiến thuật tâm lý đối đầu hệ thống pháp luật và điểm mù tư pháp xuyên biên giới. Đây là khung lý thuyết giúp giải thích hành vi, không phải chẩn đoán lâm sàng đối với người thật.

⏱ MỐC CHƯƠNG
{chap}

⚠️ LƯU Ý
• Không phù hợp cho trẻ em; mang tính giáo dục, phân tích dưới góc nhìn tâm lý học tội phạm và không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Thông tin dựa trên tư liệu công khai — xem nguồn bên dưới. Kênh không nhằm kết tội, bôi nhọ hay cổ suý bất kỳ cá nhân nào.
• Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ, không phải người thật; lời thoại của Điều tra viên, Chuyên gia và Nhân chứng là lời dựng lại dựa trên tư liệu. Giọng đọc, hình ảnh và âm nhạc được tạo cho kênh bằng công cụ AI.

📚 NGUỒN THAM KHẢO
[CHƯA CÓ — phải bổ sung nguồn công khai đã kiểm chứng (hồ sơ toà án, báo chí) trước khi đăng; xem nguon_tham_khao.md]

🆘 Nếu bạn biết một trẻ em đang bị bạo hành, hãy gọi Tổng đài quốc gia bảo vệ trẻ em 111 (Việt Nam, miễn phí 24/7).

#AmberEyes #TrueCrime #CriminalPsychology #TruongTuCuong #CheungTzeKeung #HongKong #PathologicalGambling #TamLyToiPham #PhamVan #HoiTo
"""

EN = """Ep 32: The Cheung Tze-keung File — The Century's Master Robber & the Pathological Gambler Psychology of Hong Kong | Criminal Psychology

The string of armored cash truck robberies at Kai Tak Airport and the ransom kidnappings of Hong Kong's two wealthiest tycoon families (the sons of Li Ka-shing and Walter Kwok), netting nearly two billion Hong Kong dollars by Cheung Tze-keung in the 1990s; arrested in Guangdong in 1998 and executed.

Amber eyes examines this case through criminal psychology: pathological gambling, adrenaline craving and the God Complex (illusion of supreme power), psychological warfare against the legal system, and cross-border jurisdictional blind spots. This is a theoretical framework for explaining behavior, not a clinical diagnosis of a real person.

⏱ CHAPTERS
{chap}

⚠️ DISCLAIMER
• Not suitable for children; intended for educational and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Information is based on public records (see sources below). This channel does not intend to accuse, defame, or glorify any individual.
• Owl, Wolf, Fox, Sheep, and Cat are illustrative characters, not real people; dialogue for the Investigator, Expert, and Witnesses is reconstructed from public records. Voiceover, visuals, and music were created for this channel with AI tools.

📚 SOURCES
[PENDING — add verified public sources (court records, news archives) before publishing]

🆘 If you know a child experiencing abuse or neglect, contact your local child protection helpline (Vietnam: 111, free 24/7).

#AmberEyes #TrueCrime #CriminalPsychology #CheungTzeKeung #HongKong #PathologicalGambling #HistoryOfCrime
"""

JA = """第32話：張子強事件 — 世紀の強盗王と香港における病的ギャンブラーの心理 | 犯罪心理学

1990年代に張子強（チャン・ジーキョン）が実行した啓徳空港での現金輸送車強奪事件および香港最高峰の財閥一族（李嘉誠の長男および郭炳湘）に対する連続誘拐・身代金強要事件（総獲得額約20億香港ドル）と、1998年の広東省での逮捕および死刑執行に至る全記録。

Amber eyesは本事件を犯罪心理学の観点から読み解きます：病的ギャンブル依存（Pathological Gambling）、アドレナリン渇望と全能感の妄想（God Complex）、法制度に挑む心理戦術、および越境司法の盲点。これは行動を説明するための理論的枠組みであり、実在の人物に対する臨床診断ではありません。

⏱ 目次（チャプター）
{chap}

⚠️ ご視聴にあたっての注意事項
• 本動画はお子様向けではありません。
• 本動画は教育目的および犯罪心理学の観点からの分析・解説コンテンツであり、医学的、心理学的、または法的なアドバイスに代わるものではありません。
• 公開記録（裁判資料、報道記録等）に基づいて制作されています。動画内の心理分析はチャンネル独自の見解・考察であり、特定の個人に対する臨床的診断ではありません。特定の個人を告発、中傷、または美化する意図は一切ありません。
• 登場するキャラクター（フクロウ、オオカミ、キツネ、羊、猫）は演出用の架空のキャラクターです。捜査官、心理学者、証人の発言は公開記録に基づいて構成されたドラマタイズです。音声、画像、音楽はAIツールを活用して制作されています。

📚 参考資料・出典
[未確認 — 公開記録（裁判資料・報道記録）の出典リンクを検証のうえ追加してください]

🆘 児童虐待に関する相談窓口
もし虐待を受けている子ども、または虐待の疑いがある子どもに気づいた場合は、児童相談所虐待対応ダイヤル「189（いちはやく）」（通話料無料・24時間対応）へご連絡ください。緊急の場合は110番または119番通報を行ってください。

#AmberEyes #TrueCrime #犯罪心理学 #張子強 #香港 #病的ギャンブル
"""

JOBS = (("vi", "timeline_s_t32.json", VI, [P / "Tap32" / "mo_ta.txt"]),
        ("en", "timeline_s_EN_t32.json", EN, [P / "Tap32_EN" / "description.txt", P / "Tap32_EN" / "mo_ta.txt"]),
        ("ja", "timeline_s_JA_t32.json", JA, [P / "Tap32_JA" / "description.txt", P / "Tap32_JA" / "mo_ta.txt"]))
for lang, tlf, tpl, outs in JOBS:
    for o in outs:
        if o.exists():
            sys.exit(f"DỪNG: {o} đã tồn tại — không ghi đè")
    tl = json.loads((W / tlf).read_text(encoding="utf-8"))
    txt = tpl.format(chap=chapters(lang, tl))
    for o in outs:
        o.write_text(txt, encoding="utf-8", newline="\n")
    print(lang, len(txt), "ký tự (≤ 5000)" if len(txt) <= 5000 else "VƯỢT 5000!", [str(o.relative_to(R)) for o in outs])
