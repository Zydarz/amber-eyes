#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tập 36 — sinh description/mo_ta cho EN/JA (theo tiền lệ _make_desc_t32.py).
package.py: description_en() cần Tap36_EN/CHU_CO_DINH_EN.md (tập này không có);
description_ja lấy tiêu đề VN. Nên sinh mô tả riêng:
- Mốc chương: câu đầu mỗi hồi trong timeline ĐÃ CĂN LẠI bằng ASR (mm:ss làm tròn, T22).
- Tiêu đề/đề tài: nguyên văn kịch bản EN/JA của tập (không thêm dữ kiện mới, L2).
- NGUỒN: giữ chỗ [PENDING] trung thực — chưa có link đã kiểm chứng, người dùng bổ sung.
Dừng nếu file đích đã tồn tại (không ghi đè).
Dùng: py -3 .work/_t36_make_desc_enja.py en|ja
"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
W = R / ".work"; P = R / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def mmss(t):
    s = int(t + 0.5); return f"{s // 60:02d}:{s % 60:02d}"

def chapters(lang, tl):
    st = {}
    for it in tl["items"]:
        st.setdefault(it["act"], it["start"])
    if lang == "en":
        acts = ["The Tuscan Hills Phantom and the First Alarm",
                "The Moonless Night Signature and the Voyeuristic Underworld",
                "Psychological Duel and the Collapse of the Narcissist",
                "The Snack Buddies and the Accomplice's Remorse",
                "Generational Trauma and Red Alert Survival Principles"]
        rows = ["00:00 Intro"] + [f"{mmss(st[a])} Act {a} · {acts[a-1]}" for a in sorted(st)]
    else:
        acts = ["トスカーナの丘の亡霊と最初の警鐘", "新月の夜の署名と覗き魔の暗部",
                "心理戦の法廷と自己愛の崩壊", "おやつ仲間たちと共犯者の後悔メカニズム",
                "世代を超えた傷痕とレッドアラートの生存則"]
        rows = ["00:00 オープニング"] + [f"{mmss(st[a])} 第{a}幕 · {acts[a-1]}" for a in sorted(st)]
    return "\n".join(rows)

EN = """Ep 36: The Monster of Florence — The Tuscan Hills Nightmare & Behavioral Geographic Profiling | Criminal Psychology

Amber Eyes examines the Monster of Florence case — a series of attacks on couples in secluded cars around the Florentine hills, Italy (1968–1985) — through criminal psychology: geographic profiling, the moonless-night signature, voyeuristic underworld (Guardoni), cognitive compartmentalization, and the accomplice's remorse mechanism (Pentito). This is a theoretical framework for explaining behavior, not a clinical diagnosis of a real person.

⏱ CHAPTERS
{chap}

⚠️ DISCLAIMER
• Not suitable for children; intended for educational and criminal psychology analysis, not a substitute for medical, psychological, or legal advice.
• Information is based on public records (see sources below). This channel does not intend to accuse, defame, or glorify any individual.
• Owl, Wolf, Fox, Sheep, and Cat are illustrative characters, not real people; dialogue for the Investigator, Psychologist, and Witnesses is reconstructed from public records. Voiceover, visuals, and music were created for this channel with AI tools.

📚 SOURCES
[PENDING — add verified public sources (court records, news archives) before publishing]

🆘 If you know a child experiencing abuse or neglect, contact your local child protection helpline (Vietnam: 111, free 24/7).

#AmberEyes #TrueCrime #CriminalPsychology #MonsterOfFlorence #Tuscany #GeographicProfiling #TamLyToiPham #HoSoVuAn
"""

JA = """第36話：フィレンツェの怪物事件 — トスカーナの丘の悪夢と地理的プロファイリング | 犯罪心理学

Amber eyesは、フィレンツェの怪物事件（1968年から1985年にかけてイタリアのフィレンツェ周辺の丘陵地帯で停車中の車内のカップルが襲われた事件）を犯罪心理学の観点から読み解きます：地理的プロファイリング、新月の夜の署名、覗き魔（グアルドーニ）の暗部、認知的区画化、そして共犯者の後悔メカニズム（ペンティート）。これは行動を説明するための理論的枠組みであり、実在の人物に対する臨床診断ではありません。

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

#AmberEyes #TrueCrime #犯罪心理学 #フィレンツェの怪物 #MonsterOfFlorence #地理的プロファイリング
"""

JOBS = {
    "en": ("timeline_s_EN_t36.json", EN, [P / "Tap36_EN" / "xuat_ban" / "description.txt", P / "Tap36_EN" / "xuat_ban" / "mo_ta.txt"]),
    "ja": ("timeline_s_JA_t36.json", JA, [P / "Tap36_JA" / "xuat_ban" / "description.txt", P / "Tap36_JA" / "xuat_ban" / "mo_ta.txt"]),
}
langs = sys.argv[1:] or ["en", "ja"]
for lang in langs:
    tlf, tpl, outs = JOBS[lang]
    for o in outs:
        if o.exists():
            sys.exit(f"DỪNG: {o} đã tồn tại — không ghi đè")
    tl = json.loads((W / tlf).read_text(encoding="utf-8"))
    txt = tpl.format(chap=chapters(lang, tl))
    for o in outs:
        o.write_text(txt, encoding="utf-8", newline="\n")
    print(lang, len(txt), "ký tự (≤ 5000)" if len(txt) <= 5000 else "VƯỢT 5000!", [str(o.relative_to(R)) for o in outs])
    print(chapters(lang, tl))
