# -*- coding: utf-8 -*-
"""Mô tả YouTube Tin nóng Jensen Huang (VI/EN/JA) -> xuat_ban/mo_ta.txt | description.txt. Mốc chương lấy từ timeline đo thật; trần 5000 ký tự. py -3 .work/jh_description.py"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT / ".work"
B = ROOT / "02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JensenHuang"
SRC = """https://techcrunch.com/2026/12/01/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/
https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html
https://ca.finance.yahoo.com/news/suspected-spy-husband-one-introduced-224123918.html
https://www.benzinga.com/markets/tech/26/12/63860872/jensen-alice-huang-senate-china
https://tbreak.com/nvidia-petition-jensen-huang-reinstate/
https://www.cbc.ca/news/business/nvidia-ceo-huang-calls-reinstatements-9.7423555
https://newsweek.com/nvidia-jensen-huang-senate-hearing-credibility-12780967
https://www.fortune.com/2024/08/27/nvidia-employees-stress-pressure-work-place-stock-grants-wealth"""
L = {
"": dict(file="mo_ta.txt", dir="TinNong_JensenHuang", suf="", tags="#AmberEyes #JensenHuang #Nvidia #TamLyHanhVi #TinNong #TamLyHoc",
 head="""Jensen Huang — Ba chiếc hộp, một bí mật và mười một ngày | Tin nóng: phân tích tâm lý hành vi | Amber eyes

Chủ tịch Nvidia Jensen Huang thừa nhận đã không chung thuỷ với vợ và có quan hệ với bà Alice Huang, một doanh nhân bị cáo buộc liên quan đến tình báo Trung Quốc. Ông từ chức rồi được hội đồng quản trị mời quay lại sau mười một ngày, trước khi ra điều trần tại Thượng viện Mỹ ngày 3/12/2026.

Video này KHÔNG phán xét ai. Amber Eyes đặt mình vào vị trí từng bên trong câu chuyện để trả lời: vì sao một người đứng đầu công nghệ chấp nhận rủi ro đó, điều gì khiến bà Alice có sức hút với ông, vì sao chuyện bị phát hiện, vì sao nhân viên đòi ông trở lại, vì sao nghị sĩ và dư luận phản ứng trái chiều, và những kịch bản có điều kiện có thể xảy ra tiếp theo.""",
 chap="⏱ MỐC CHƯƠNG", intro="Intro",
 acts=["Lời thừa nhận", "Ông Huang — người sống trong những chiếc hộp", "Bà Alice và người chồng — những câu hỏi chưa có lời đáp", "Mười một ngày — vì sao rời đi và vì sao được gọi về", "Phản ứng của xã hội — vì sao người chỉ trích, vì sao người ủng hộ", "Gia đình, sự phục hồi và những kịch bản phía trước"], hoi="Hồi",
 note="""⚠️ LƯU Ý
• Nội dung không phù hợp cho trẻ em.
• Đây là bản phân tích tâm lý hành vi mang tính giáo dục, không thay thế tư vấn y khoa, tâm lý hay pháp lý.
• Ông Huang chưa bị buộc tội hình sự. Việc bà Alice Huang liên quan đến tình báo chỉ là CÁO BUỘC chưa được chứng minh. Tin về vai trò của chồng bà là tin của báo chí, chưa được các bên xác nhận.
• Kênh không chẩn đoán tâm thần cho bất kỳ ai; các nhận định là khung lý thuyết và kịch bản có điều kiện, không phải kết luận.
• Các nhân vật Cú, Sói, Cáo, Cừu, Mèo là nhân vật minh hoạ. Lời của Người dân là bình luận mạng xã hội dựng lại để minh hoạ, không phải lời người thật.
• Giọng đọc, hình ảnh và âm nhạc được tạo bằng công cụ AI (nội dung tổng hợp / AIGC).""",
 srch="📚 NGUỒN THAM KHẢO (báo chí, tính đến 05/12/2026)"),
"_EN": dict(file="description.txt", dir="TinNong_JensenHuang_EN", suf="_EN", tags="#AmberEyes #JensenHuang #Nvidia #BehavioralPsychology #BreakingNews #Psychology",
 head="""Jensen Huang — Three Boxes, One Secret and Eleven Days | Breaking news: a behavioral psychology analysis | Amber eyes

Nvidia CEO Jensen Huang admitted he was unfaithful to his wife and had a relationship with Alice Huang, a businesswoman alleged to have links to Chinese intelligence. He resigned, was invited back by the board after eleven days, and then testified before the US Senate on December 3, 2026.

This video does NOT pass judgment. Amber Eyes steps into each party's position to ask: why would a tech leader accept this risk, what made Alice Huang compelling to him, why did the story come to light, why did employees demand his return, why did lawmakers and the public react so differently, and what conditional scenarios may come next.""",
 chap="⏱ CHAPTERS", intro="Intro",
 acts=["The Admission", "Mr. Huang — a man who lives inside boxes", "Alice and her husband — questions without answers", "Eleven days — why he left and why he was called back", "Society reacts — why some condemn, why some defend", "Family, recovery and the scenarios ahead"], hoi="Act",
 note="""⚠️ PLEASE NOTE
• Not suitable for children.
• Educational behavioral-psychology analysis; not a substitute for medical, psychological or legal advice.
• Mr. Huang has not been criminally charged. The claim that Alice Huang is linked to intelligence services is an ALLEGATION, not proven. Reports about her husband's role come from the press and are unconfirmed by the parties.
• The channel makes no psychiatric diagnosis of anyone; statements are theoretical frameworks and conditional scenarios, not conclusions.
• The Owl, Wolf, Fox, Sheep and Cat are illustrative characters. Viewer voices are reconstructed social-media-style comments for illustration, not real people.
• Voices, imagery and music were generated with AI tools (synthetic / AIGC content).""",
 srch="📚 SOURCES (press reports, as of Dec 5, 2026)"),
"_JA": dict(file="description.txt", dir="TinNong_JensenHuang_JA", suf="_JA", tags="#AmberEyes #ジェンセンフアン #Nvidia #行動心理学 #ニュース #心理学",
 head="""ジェンセン・フアン — 三つの箱、ひとつの秘密、そして十一日間｜速報：行動心理の分析｜Amber eyes

エヌビディアのCEO、ジェンセン・フアン氏は、妻への不貞と、中国の情報機関との関係を疑われる実業家アリス・フアン氏との関係を認めました。氏は辞任し、十一日後に取締役会から復帰を求められ、2026年12月3日に米上院の公聴会に臨みました。

この動画は誰も裁きません。Amber Eyesは関係者それぞれの立場に身を置き、なぜ氏はこのリスクを冒したのか、アリス氏のどこに惹かれたのか、なぜ発覚したのか、なぜ従業員は復帰を求めたのか、なぜ議員と世論の反応が割れたのか、そして今後起こりうる条件付きのシナリオを考えます。""",
 chap="⏱ チャプター", intro="イントロ",
 acts=["告白", "フアン氏 — 箱の中で生きる人", "アリス氏と夫 — 答えのない問い", "十一日間 — なぜ去り、なぜ呼び戻されたか", "社会の反応 — なぜ批判し、なぜ支持するのか", "家族、回復、そしてこれからのシナリオ"], hoi="第{}幕",
 note="""⚠️ ご注意
• お子様向けではありません。
• 教育目的の行動心理分析であり、医学的・心理学的・法的助言に代わるものではありません。
• フアン氏は刑事訴追されていません。アリス・フアン氏が情報機関と関係するという話は「疑惑」であり、証明されていません。夫の役割に関する報道は報道機関の情報で、当事者による確認はありません。
• 特定の人物への精神医学的診断は行いません。内容は理論的枠組みと条件付きシナリオであり、結論ではありません。
• フクロウ、オオカミ、キツネ、ヒツジ、ネコは演出用のキャラクターです。視聴者の声はSNS風コメントの再現で、実在の人物ではありません。
• 音声・画像・音楽はAIツールで作成しています（合成コンテンツ）。""",
 srch="📚 参考資料（報道、2026年12月5日時点）"),
}
def mmss(t): t = int(t + 0.5); return f"{t // 60:02d}:{t % 60:02d}"
for k, c in L.items():
    tl = json.load(open(W / f"timeline_s{c['suf']}_tJH.json", encoding="utf-8")); st = {}
    for i in tl["items"]: st.setdefault(i["act"], i["start"])
    lines = ["00:00 " + c["intro"]]
    for a, name in enumerate(c["acts"], 1):
        lab = c["hoi"].format(a) if "{}" in c["hoi"] else f"{c['hoi']} {a}"
        lines.append(f"{mmss(st[a])} {lab} · {name}")
    txt = f"{c['head']}\n\n{c['chap']}\n" + "\n".join(lines) + f"\n\n{c['note']}\n\n{c['srch']}\n{SRC}\n\n{c['tags']}\n"
    p = B / c["dir"] / "xuat_ban" / c["file"]; p.write_text(txt, encoding="utf-8", newline="\n")
    print(k or "vi", p.name, "ký tự:", len(txt), "(≤5000)", "OK" if len(txt) <= 5000 else "VƯỢT")
