# -*- coding: utf-8 -*-
"""Sinh KE_HOACH_CLIP_TAP07_EN.md / _JA.md (bản 2, 04/12/2026) từ bảng VI bản 2.

Nguồn sự thật: 02_SAN_XUAT/TIKTOK/Tap07/KE_HOACH_CLIP_TAP07.md (VI). Giữ nguyên mọi cột trừ cột lời thoại.
Câu trích của Michelle Carter lấy NGUYÊN VĂN từ master EN/JA Tập 07 (4.03#3, 4.03#4) — K2.
usage: py -3 .work/_make_tk07_v2_plans_en_ja.py
"""
import pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
VI = TIK / "Tap07" / "KE_HOACH_CLIP_TAP07.md"

Q_EN = "“I was on the phone with him and he got out of the car because he was scared and I told him to get back in.”"
Q_JA = "『彼と電話で話していたとき、彼が怖くなって車から出たんだけど、私が車に戻るように言ったの。』"

EN = {
"TK1": [
 "No weapon, no struggle, thirty-five miles apart. Yet a historic manslaughter verdict was handed down.",
 "A seventeen-year-old girl stood before the court in a case that shook America.",
 "Digital forensics extracted her phone and unearthed more than twenty thousand text messages.",
 "When Conrad stepped out of the truck, he broke the chain of self-harm and reclaimed his chance to live.",
 "But Michelle ordered him over the phone: “Get back in,” then stayed silent and summoned no help.",
 "Judge Moniz declared: Michelle Carter is guilty of involuntary manslaughter.",
 "The ruling shattered the myth that words spoken from afar cannot amount to homicide.",
 "A phone screen is never a shield for a crime.",
 "But what drove a seventeen-year-old girl to do something so cold?",
 "Watch the full Episode Seven dossier from Amber Eyes — link in bio."],
"TK2": [
 "Two days before her boyfriend died, she was already texting her friends, grieving.",
 "On July tenth and eleventh, 2014, Michelle sent a flood of texts to classmates.",
 "She fabricated claims that Conrad had gone missing and might have taken his own life.",
 "In reality, Conrad Roy was alive and living normally with his family.",
 "Michelle had pre-written the tragic script; the only thing missing was his actual death.",
 "This is the precipitating stressor and psychological tipping point of the entire case.",
 "Having announced the news to her friends, Michelle was gripped by terror: being exposed as a liar.",
 "If Conrad changed his mind and chose to live, her tragic drama would turn into a laughingstock.",
 "Her narcissistic ego could not allow that, at any cost.",
 "Decode Michelle Carter's psychology in full in Episode Seven — link in bio."],
"TK3": [
 "By day, a model student doing charity. By night, she turned her boyfriend into a stage prop.",
 "At trial, prosecutors showed that Michelle had a strange obsession with the TV series Glee.",
 "The image of the show's lead in black, showered with millions of people's sympathy, was seared into her mind.",
 "She craved the status of the “grieving widow girlfriend,” comforted by an entire community.",
 "In front of her parents and teachers, Michelle kept the mask of a good daughter and devoted volunteer.",
 "But in her secret digital drawer, she demoted a human life to an expendable pawn.",
 "She numbed her conscience with the excuse that she was “helping” Conrad escape his pain.",
 "Right after Conrad died, Michelle stepped onto the center stage she had always craved.",
 "She relished every second of attention, building her reputation on the grief of the departed.",
 "Watch the full psychological dossier of this case — link in bio."],
"TK4": [
 Q_EN,
 "On the evening of September fifteenth, 2014, I suddenly received a long text from Michelle Carter.",
 "When I opened the screen, my whole body shook; I could not believe my eyes.",
 "Michelle wrote: “His death is my fault like honestly I could have stopped him.”",
 Q_EN,
 "I froze, realizing who the girl the whole school was pitying really was.",
 "That cold command over the phone extinguished the victim's last hope of survival.",
 "The confession text sent to Samantha became the prosecution's strongest piece of evidence.",
 "One confession text brought down her entire flawless act.",
 "The full story is in Episode Seven on the Amber Eyes YouTube channel — link in bio."],
"TK5": [
 "The girl who once coldly gave orders over the phone broke down in tears as she heard the verdict.",
 "In August 2017, Michelle Carter was sentenced to two and a half years, with fifteen months to serve.",
 "The moment the verdict came, the once proud teenager collapsed, trembling and sobbing.",
 "But those tears were not for Conrad Roy; they were the collapse of a narcissistic ego.",
 "She cried for her stolen future and a perfect image shattered in front of the public.",
 "The ruling set a historic legal precedent: words from afar can constitute a crime.",
 "The case fueled a bill named Conrad's Law, which would criminalize suicide coercion.",
 "A painful tragedy that sounded an alarm about psychological violence in the digital age.",
 "A place where invisible text messages can become a weapon sharper than a knife.",
 "Watch the full Michelle Carter and Conrad Roy dossier on Amber Eyes — link in bio."],
}
JA = {
"TK1": [
 "凶器もなく、争いもなく、56キロも離れていた。それでも歴史的な過失致死罪が宣告された。",
 "一人の17歳の少女が、アメリカを震撼させた事件の法廷に立った。",
 "デジタル鑑識がスマートフォンを解析し、2万通を超えるメッセージを掘り起こした。",
 "コンラッドが車から降りたとき、彼は自傷の連鎖を断ち切り、生きる機会を取り戻していた。",
 "だがミシェルは電話越しに命じた。『車に戻れ』。そして沈黙し、助けを呼ばなかった。",
 "モニーズ判事は宣告した。ミシェル・カーターは不随意過失致死罪で有罪。",
 "判決は、遠くからの言葉は殺人にならないという思い込みを打ち砕いた。",
 "スマートフォンの画面は、決して犯罪の盾にはならない。",
 "では、17歳の少女をここまで冷酷にさせたものは何だったのか。",
 "Amber Eyes第7話のファイル全編は、プロフィール欄のリンクから。"],
"TK2": [
 "恋人が亡くなる2日前、彼女はすでに友人へ追悼のメッセージを送っていた。",
 "2014年7月10日と11日、ミシェルは同級生に大量のメッセージを送った。",
 "彼女は、コンラッドが行方不明になり、自ら命を絶ったかもしれないと偽った。",
 "実際には、コンラッド・ロイは家族と普通に暮らしていた。",
 "ミシェルは悲劇の脚本を書き上げていた。足りないのは、彼の本当の死だけだった。",
 "これこそが事件全体を決定づけた、心理的引き金であり、破局の限界点だ。",
 "友人たちに知らせてしまったミシェルは、嘘つきと暴かれる恐怖に囚われた。",
 "コンラッドが思い直して生き続ければ、彼女の悲劇は笑いものになる。",
 "肥大した自己愛は、それをいかなる代償を払っても許さなかった。",
 "ミシェル・カーターの心理を、第7話で徹底解読。リンクはプロフィール欄から。"],
"TK3": [
 "昼は模範的なボランティア少女。夜は、恋人の命を舞台の小道具に変えた。",
 "法廷で検察は、ミシェルが『Glee』に異常な執着を抱いていたことを立証した。",
 "黒い喪服で数百万人の同情を浴びるヒロインの姿が、彼女の脳裏に焼き付いた。",
 "彼女は、地域中に慰められる『悲劇の未亡人ガールフレンド』の座を渇望した。",
 "両親や教師の前では、ミシェルは善良で勤勉なボランティアの娘を演じ続けた。",
 "だが秘密のデジタルの引き出しの中で、彼女は一つの命を使い捨ての駒に格下げしていた。",
 "彼女は、コンラッドを苦痛から『救っている』のだという詭弁で良心を麻痺させた。",
 "コンラッドが亡くなった直後、ミシェルは長年渇望した舞台の中央に歩み出た。",
 "彼女は注目を浴びる一秒一秒を味わい、亡き人の悲しみの上に評判を築いた。",
 "この事件の心理解剖ファイル全編は、プロフィール欄のリンクから。"],
"TK4": [
 Q_JA,
 "2014年9月15日の夜、私はミシェル・カーターから突然、長いメッセージを受け取りました。",
 "画面を開いた瞬間、目の前の言葉が信じられず、全身が激しく震えました。",
 "ミシェルはこう書いていました：『彼の死は私のせいなの、本当に私が止めることができたの。』",
 Q_JA,
 "学校中が同情していた彼女の正体に気づき、私は恐怖で凍りつきました。",
 "電話越しの冷たい命令が、被害者に残された最後の生きる希望を断ち切りました。",
 "サマンサに送られた自白メッセージは、検察にとって最も強力な証拠となりました。",
 "たった一通の自白メッセージが、彼女の完璧な芝居をすべて打ち壊した。",
 "完全版はYouTubeのAmber Eyes第7話で。リンクはプロフィール欄から。"],
"TK5": [
 "かつて電話越しに冷たく命じた少女は、判決を聞いて泣き崩れた。",
 "2017年8月、ミシェル・カーターに懲役2年半、うち15か月の実刑が言い渡された。",
 "判決の瞬間、傲慢だった少女は完全に崩れ落ち、震えながら泣きじゃくった。",
 "だがその涙はコンラッド・ロイのためではない。自己愛が崩壊した涙だった。",
 "彼女が泣いたのは、奪われた自分の未来と、公衆の前で砕け散った完璧な自己像のためだった。",
 "この判決は歴史的な司法判例を生んだ。遠くからの言葉も犯罪になり得る。",
 "この事件は、自殺の強要を犯罪化する『コンラッド法案』を後押しした。",
 "痛ましい悲劇は、デジタル時代の心理的暴力への警鐘を鳴らした。",
 "そこでは、目に見えないメッセージが、ナイフより鋭い凶器になり得る。",
 "ミシェル・カーターとコンラッド・ロイの全記録は、YouTubeのAmber Eyesで。リンクはプロフィール欄から。"],
}
TITLE = {
 "EN": {"TK1": "Crime Without a Touch and the Historic Verdict", "TK2": "The Pre-Written Tragedy and the Psychological Trigger",
        "TK3": "The Glee Obsession and the Grieving-Widow Role", "TK4": "The Fateful Confession Text", "TK5": "Tears at the Defense Table and the Historic Precedent"},
 "JA": {"TK1": "非接触の殺人罪と歴史的判決", "TK2": "事前に書かれた悲劇の脚本と破局の引き金",
        "TK3": "『Glee』への執着と悲劇の未亡人という役", "TK4": "運命を決めた自白メッセージ", "TK5": "被告席の涙と歴史的判例"},
}
HEAD = {
 "EN": ["# TIKTOK CLIP PLAN — EPISODE 07 · \"THE TEXT-MESSAGE MURDER CASE\"", "",
        "*Updated: 04/12/2026 · Status: **v2 script (concise, suspenseful), translated from the VI v2 table (30/11/2026, K1 fix 04/12/2026); awaiting TTS** (L4)*",
        "*Backup of v1: `.work/_cu/KE_HOACH_CLIP_TAP07_EN_v1_20261204.md`*",
        "*Source of truth: `02_SAN_XUAT/TIKTOK/Tap07/KE_HOACH_CLIP_TAP07.md` (VI). Generated by `.work/_make_tk07_v2_plans_en_ja.py`. Quotes of Michelle Carter are verbatim from the Episode 07 EN master (4.03#3, 4.03#4).*",
        "*K1: \"Conrad's Law\" is described as a **bill** (proposed 2019, refiled 2021 and 2025); no source found saying it has been enacted.*"],
 "JA": ["# TIKTOKクリップ制作計画 — 第07話 · 『死を招いたテキストメッセージ』", "",
        "*更新: 2026/12/04 · ステータス: **台本v2（簡潔・緊迫）。VI版v2（2026/11/30、K1修正 2026/12/04）から翻訳。音声合成待ち** (L4)*",
        "*v1のバックアップ: `.work/_cu/KE_HOACH_CLIP_TAP07_JA_v1_20261204.md`*",
        "*信頼できる情報源: `02_SAN_XUAT/TIKTOK/Tap07/KE_HOACH_CLIP_TAP07.md`（VI）。`.work/_make_tk07_v2_plans_en_ja.py` で生成。ミシェル・カーターの引用は第07話JAマスターの原文（4.03#3, 4.03#4）。*",
        "*K1: 「コンラッド法」は**法案**（2019年提出、2021年・2025年に再提出）として記述。成立を示す情報源は未確認。*"],
}
ROW = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|")
HEADRE = re.compile(r"^###\s*(TK\d)\s*[—–-]")
SUMRE = re.compile(r"^\|\s*\*\*(TK\d)\*\*\s*\|")
ANGLE = {
 "EN": {"TK1": "Crime without touch: 35 miles away, yet convicted of manslaughter", "TK2": "Pre-written tragedy: mourning texts two days before the death",
        "TK3": "Glee obsession and the grieving-widow role", "TK4": "The fateful confession text of September 15, 2014", "TK5": "Narcissistic collapse at the defense table and the Conrad's Law bill"},
 "JA": {"TK1": "非接触の犯罪：56キロ離れていても過失致死罪", "TK2": "事前に書かれた悲劇：死の2日前の追悼メッセージ",
        "TK3": "『Glee』への執着と悲劇の未亡人という役", "TK4": "2014年9月15日の運命を決めた自白メッセージ", "TK5": "被告席での自己愛の崩壊とコンラッド法案"},
}


def build(lang, tr):
    src = VI.read_text(encoding="utf-8-sig").splitlines()
    out = list(HEAD[lang]) + ["", "---", ""]
    started = False
    cur = None
    for ln in src:
        if ln.startswith("## 3."):
            break
        if ln.startswith("## 0.") or ln.startswith("## 1."):
            started = True
        if not started:
            continue
        m = HEADRE.match(ln)
        if m:
            cur = m.group(1)
            n = cur[-1]
            ln = '### %s — "%s" (Part %s)' % (cur, TITLE[lang][cur], n) if lang == "EN" else "### %s — 『%s』 (Part %s)" % (cur, TITLE[lang][cur], n)
            out.append(ln); continue
        ms = SUMRE.match(ln)
        if ms:
            cs = [c.strip() for c in ln.strip().strip("|").split("|")]
            cs[2] = "**%s**" % ANGLE[lang][ms.group(1)]
            cs[3] = ""
            out.append("| " + " | ".join(cs[:5]) + " |"); continue
        mr = ROW.match(ln)
        if mr:
            cid, k = mr.group(1), int(mr.group(2))
            cs = [c.strip() for c in ln.strip().strip("|").split("|")]
            assert len(cs) == 9, ln[:60]
            cs[7] = tr[cid][k - 1]
            out.append("| " + " | ".join(cs) + " |"); continue
        out.append(ln)
    return "\n".join(out) + "\n"


for lang, tr, d, fn in (("EN", EN, "Tap07_EN", "KE_HOACH_CLIP_TAP07_EN.md"), ("JA", JA, "Tap07_JA", "KE_HOACH_CLIP_TAP07_JA.md")):
    for c in tr:
        assert len(tr[c]) == 10, (lang, c)
    txt = build(lang, tr)
    (TIK / d / fn).write_text(txt, encoding="utf-8", newline="\n")
    print(lang, "ghi", d + "/" + fn, "| dòng thoại:", len(ROW.findall("\n".join(l for l in txt.splitlines() if ROW.match(l)))) if False else sum(1 for l in txt.splitlines() if ROW.match(l)))
