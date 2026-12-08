#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build audio for Jensen Huang 8 TikTok clips (TK1..TK8) in VI, EN, JA using Higgs v3."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MD_PATH = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang" / "Kichban_Clip_JensenHuang.md"
OUT_BASE = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang" / "audio"

sys.path.insert(0, str(HERE))

TRANSLATIONS = {
    "TK1.01#1": (
        "He admitted to having an affair. But one sentence made the entire U.S. Congress suspicious.",
        "彼は不倫を認めました。しかし、ある一言がアメリカ議会全体の疑念を招いたのです。",
    ),
    "TK1.01#2": (
        "Jensen Huang, co-founder of Nvidia, sixty-three years old, has been married for forty years.",
        "エヌビディアの共同創業者、ジェンスン・フアン氏、六十三歳。結婚生活は四十年になります。",
    ),
    "TK1.01#3": (
        "On November eighth, he wrote, in our translation: I have been unfaithful to my wife.",
        "十一月八日、彼はこう綴りました。妻に対して不実であった、と。",
    ),
    "TK1.01#4": (
        "Before the Senate, he admitted a relationship with Alice Huang, a Chinese businesswoman, and testified he did not know she was married.",
        "上院の場で、彼は中国人実業家のアリス・フアン氏との関係を認め、彼女が既婚者とは知らなかったと証言しました。",
    ),
    "TK1.01#5": (
        "Meanwhile, according to the Wall Street Journal, her own husband introduced them. This report has not been confirmed.",
        "一方で、ウォール・ストリート・ジャーナルによると、二人を引き合わせたのは彼女の夫だったといいます。この報道は未確認です。",
    ),
    "TK1.01#6": (
        "One comment wrote: being close for months without knowing someone is married, is that even possible?",
        "あるコメントはこう書いています。何ヶ月も親密でいて、相手に夫がいると知らないなんてあり得るのか、と。",
    ),
    "TK1.01#7": (
        "Psychology shows that both possibilities can happen.",
        "心理学では、どちらの可能性も起こり得るとされています。",
    ),
    "TK1.01#8": (
        "Either he did not ask, because the answer would make him uncomfortable. Or memory rearranged itself in a less painful direction.",
        "答えを知れば不快になるから聞かなかったのか。あるいは、記憶がより傷つかない方向へ勝手に書き換わったのか。",
    ),
    "TK1.01#9": (
        "In both cases, the mechanism is the same: protecting one's self-image.",
        "どちらの場合も、メカニズムは同じです。自己イメージを守ること。",
    ),
    "TK1.01#10": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK2.01#1": (
        "Why would someone who has everything be willing to risk losing everything?",
        "すべてを手に入れた人が、なぜすべてを失うリスクを冒すのでしょうか。",
    ),
    "TK2.01#2": (
        "Jensen Huang, head of Nvidia, admitted to being unfaithful after forty years of marriage.",
        "エヌビディアのトップ、ジェンスン・フアン氏は、四十年の結婚生活の末に不倫を認めました。",
    ),
    "TK2.01#3": (
        "Psychologist Dacher Keltner calls this phenomenon the power paradox.",
        "心理学者のダッカー・ケルトナーは、この現象を「権力のパラドックス」と呼んでいます。",
    ),
    "TK2.01#4": (
        "Power often comes to those who listen well. But once they have power, people tend to act more on impulse.",
        "権力は人の話をよく聞く人に集まります。しかし一度権力を手にすると、人は衝動のままに行動しやすくなります。",
    ),
    "TK2.01#5": (
        "Because around them, very few people dare to say no.",
        "周囲に「ノー」と言える人が、ほとんどいなくなるからです。",
    ),
    "TK2.01#6": (
        "Added to that is the illusion of controllable risk: someone who has won many big bets easily underestimates the chance of losing the next one.",
        "さらに、リスクを制御できるという感覚が加わります。大きな賭けに勝ち続けた人ほど、次の負けを過小評価しやすいのです。",
    ),
    "TK2.01#7": (
        "One comment wrote: working over ten hours a day, with the whole world watching you, there must be lonely moments too.",
        "あるコメントはこう書いています。一日十数時間も働き、世界中から注目されていれば、孤独な瞬間もあるはずだ、と。",
    ),
    "TK2.01#8": (
        "That is the final factor: loneliness at the top. Whoever makes an icon feel seen as a human being holds immense appeal.",
        "それが最後の要因、頂点での孤独です。象徴的な存在を、一人の人間として見てくれる相手には、抗いがたい魅力があります。",
    ),
    "TK2.01#9": (
        "Explaining a behavior does not mean excusing it.",
        "行動を説明することは、それを正当化することではありません。",
    ),
    "TK2.01#10": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK3.01#1": (
        "There are things we do not know, because we never asked.",
        "私たちが知らないことは、そもそも尋ねなかったから知らないのです。",
    ),
    "TK3.01#2": (
        "Executives running major corporations are often very good at a skill called compartmentalization.",
        "大企業を率いる経営者は、「区画化」と呼ばれるスキルに長けていることがよくあります。",
    ),
    "TK3.01#3": (
        "One box is family. One box is the company. And another box is private.",
        "一つの箱は家族。一つの箱は会社。そしてもう一つは、プライベートな箱です。",
    ),
    "TK3.01#4": (
        "The skill that helps them focus intensely at work also helps them keep parts of their life from touching each other.",
        "仕事で高い集中力を発揮するそのスキルは、人生の異なる領域を互いに触れさせないためにも使われます。",
    ),
    "TK3.01#5": (
        "Along with it goes willful blindness: not asking questions whose answers might make you uncomfortable.",
        "それに伴うのが「意図的な無知」です。自分を不快にさせるかもしれない質問を、あえてしないことです。",
    ),
    "TK3.01#6": (
        "One comment wrote: there are things we don't want to know so we don't ask. Everyone has done that.",
        "あるコメントはこう書いています。知りたくないことがあるから聞かない。誰でも経験があるはずだ、と。",
    ),
    "TK3.01#7": (
        "Another replied: true, but in his position, a question left unasked can affect the entire company.",
        "別の人はこう返しました。その通りだが、彼の立場では、聞かなかった一つの質問が会社全体に影響し得る、と。",
    ),
    "TK3.01#8": (
        "Both have a point.",
        "どちらにも一理あります。",
    ),
    "TK3.01#9": (
        "When the person involved is a leader, a private choice is no longer purely a private matter.",
        "当事者がリーダーであるとき、私的な選択はもはや完全な私事ではなくなるのです。",
    ),
    "TK3.01#10": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK4.01#1": (
        "Genuine affection, or a door chosen in advance?",
        "本物の感情だったのか、それとも用意された扉だったのか。",
    ),
    "TK4.01#2": (
        "Alice Huang leads Megaspeed, an AI infrastructure company in Singapore, investigated by the U.S. and Singapore since October twenty twenty-five.",
        "アリス・フアン氏は、シンガポールのAIインフラ企業メガスピードを率いており、二〇二五年十月からアメリカとシンガポールの調査を受けています。",
    ),
    "TK4.01#3": (
        "According to the New York Times, a U.S. government memo accused her of working for Chinese intelligence. Mr. Huang says he does not believe it.",
        "ニューヨーク・タイムズによると、アメリカ政府の内部文書は彼女を中国情報機関の関係者だと非難しました。フアン氏はそれを信じていないと述べています。",
    ),
    "TK4.01#4": (
        "Because she has not spoken publicly, we can only examine two hypotheses, equally and fairly.",
        "彼女が公に発言していない以上、私たちは二つの仮説を公平に検討するしかありません。",
    ),
    "TK4.01#5": (
        "First hypothesis: genuine affection. Two people in the same industry, sharing the same professional language and Chinese cultural background.",
        "第一の仮説は、本物の感情です。同じ業界、同じ専門言語、同じ中華圏の文化的背景を共有していました。",
    ),
    "TK4.01#6": (
        "In psychology, similarity is one of the strongest factors creating attachment.",
        "心理学において、類似性は愛着を生み出す最も強い要因の一つです。",
    ),
    "TK4.01#7": (
        "Second hypothesis, if the allegation is true: those similarities were a door chosen in advance. The need to be understood, memories of home, trust in a mutual acquaintance.",
        "第二の仮説は、もし疑惑が事実なら、それらの共通点こそが選ばれた扉だったというものです。理解されたい欲求、故郷の記憶、知人の紹介への信頼。",
    ),
    "TK4.01#8": (
        "Currently there is no public evidence showing the second hypothesis is true.",
        "現時点で、第二の仮説が正しいと示す公開証拠はありません。",
    ),
    "TK4.01#9": (
        "One comment wrote: everyone calls her a spy, but nobody has reached a conclusion yet.",
        "あるコメントはこう書いています。みんな彼女をスパイと呼ぶが、まだ誰も結論を出していない、と。",
    ),
    "TK4.01#10": (
        "Two hypotheses lead to two completely different stories. Wait for the official conclusion, instead of choosing the story you want to believe in advance.",
        "二つの仮説は、まったく異なる二つの物語につながります。信じたい物語を先に選ぶのではなく、公式の結論を待つべきです。",
    ),
    "TK4.01#11": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK5.01#1": (
        "A secret kept for months. And three reasons why it broke open.",
        "何ヶ月も守られた秘密。そしてそれが露見した三つの理由。",
    ),
    "TK5.01#2": (
        "In late October, the press reported on the relationship between Jensen Huang and Alice Huang. On November eighth, he admitted it.",
        "十月下旬、報道各社がジェンスン・フアン氏とアリス・フアン氏の関係を報じました。十一月八日、彼は事実を認めました。",
    ),
    "TK5.01#3": (
        "First reason: he was not the only one under scrutiny. Alice and her company had already been under investigation.",
        "第一の理由。注目されていたのは彼だけではありませんでした。アリス氏と彼女の会社は、すでに調査対象となっていたのです。",
    ),
    "TK5.01#4": (
        "When one person is being watched, those close to them also come into view.",
        "一人が監視されていれば、その身近な人物も自然と浮かび上がります。",
    ),
    "TK5.01#5": (
        "Second reason: famous people have almost no shadows. One photo in Taipei was enough for the story to begin.",
        "第二の理由。著名人にはほとんど死角がありません。台北での一枚の写真が、物語の始まりには十分でした。",
    ),
    "TK5.01#6": (
        "Third reason: the boxes began to touch each other.",
        "第三の理由。分けられていた箱が、互いに触れ始めたのです。",
    ),
    "TK5.01#7": (
        "According to his testimony, this spring Alice asked his team to arrange a meeting to pitch an idea. The company decided not to hire.",
        "彼の証言によると、今年の春、アリス氏はアイデアを提案する会議を彼のチームに依頼しました。会社は採用しない決定を下しました。",
    ),
    "TK5.01#8": (
        "When private matters enter the boardroom, they are no longer one person's secret.",
        "私的な関係が会議室に入り込んだとき、それはもはや一人の秘密ではなくなるのです。",
    ),
    "TK5.01#9": (
        "One comment wrote: no secret box stays sealed forever.",
        "あるコメントはこう書いています。秘密の箱は、いつまでも閉じたままではいられない、と。",
    ),
    "TK5.01#10": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK6.01#1": (
        "Over one hundred thousand signatures demanding he be brought back. Why?",
        "十万筆以上の署名が彼の復帰を求めました。なぜでしょうか。",
    ),
    "TK6.01#2": (
        "On November twelfth, Nvidia's board accepted Jensen Huang's resignation. Eleven days later, he was brought back.",
        "十一月十二日、エヌビディアの取締役会はジェンスン・フアン氏の辞任を受け入れました。その十一日後、彼は復帰しました。",
    ),
    "TK6.01#3": (
        "He stepped down not mainly because of the affair, but due to three layers of concern: security, governance, and pressure from Congress.",
        "彼が退いた主な理由は不倫そのものではなく、安全保障、ガバナンス、そして議会からの圧力という三層の懸念でした。",
    ),
    "TK6.01#4": (
        "The petition Stand With Jensen gathered over one hundred thousand signatures, with several thousand self-identifying as employees. The numbers have not been verified.",
        "「ジェンスンと共に立つ」という署名運動は十万筆以上を集め、数千人が従業員を自称しました。この数字は未検証です。",
    ),
    "TK6.01#5": (
        "Why did employees want him back? First, they separate the private person from the leader they experience every day.",
        "なぜ従業員は彼の復帰を望んだのか。第一に、私生活の人物と、日々接しているリーダーを切り離して見ているからです。",
    ),
    "TK6.01#6": (
        "Second, their identity is tied to the founder. Losing him felt to many like losing a part of their own story.",
        "第二に、彼らのアイデンティティが創業者と結びついています。彼を失うことは、自分自身の物語の一部を失うように感じられたのです。",
    ),
    "TK6.01#7": (
        "Third, anxiety over uncertainty. According to Fortune, many employees hold stock grants, so the company's future is also their family's future.",
        "第三に、不確実性への不安です。フォーチュン誌によると、多くの従業員が株式報酬を持っており、会社の未来は家族の未来でもあります。",
    ),
    "TK6.01#8": (
        "Fourth, the halo effect: extraordinary achievements soften how people view mistakes in another area.",
        "第四に、ハロー効果です。並外れた実績は、別の領域での過ちに対する見方を和らげます。",
    ),
    "TK6.01#9": (
        "One comment wrote: let husband and wife settle their own matters, the company still needs its driver.",
        "あるコメントはこう書いています。夫婦の問題は夫婦で解決すればいい、会社には舵取りが必要だ、と。",
    ),
    "TK6.01#10": (
        "Another replied: the person at the top also needs to be judged by the same standard as ordinary employees.",
        "別の人はこう返しました。トップに立つ人も、一般の従業員と同じ基準で評価されるべきだ、と。",
    ),
    "TK6.01#11": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK7.01#1": (
        "You sold out your country. And what did the other side say?",
        "「あなたは自国を売り渡した」。では、反対側は何と言ったのでしょうか。",
    ),
    "TK7.01#2": (
        "Those were the words Senator Ruben Gallego said to Jensen Huang at the December third hearing, according to CNBC.",
        "これはCNBCによると、十二月三日の公聴会でルーベン・ガレゴ上院議員がジェンスン・フアン氏に投げかけた言葉です。",
    ),
    "TK7.01#3": (
        "Republican Senator Pete Ricketts said he has no credibility left, according to Newsweek. Mr. Huang denied violating national security.",
        "ニューズウィークによると、共和党のピート・リケッツ上院議員は、彼にはもはや信頼性がないと述べました。フアン氏は国家安全保障への違反を否定しています。",
    ),
    "TK7.01#4": (
        "Why was the criticism so fierce? Lawmakers view the story through the lens of national security and chip export controls.",
        "なぜ批判はこれほど激しかったのか。議員たちはこの問題を、国家安全保障と半導体輸出規制の枠組みで見ています。",
    ),
    "TK7.01#5": (
        "That concern has a real basis. And on the television stage, one short, sharp line travels farther than ten cautious ones.",
        "その懸念には確かな根拠があります。そしてテレビの舞台では、短く強い一言が、十の慎重な言葉よりも遠くまで届くのです。",
    ),
    "TK7.01#6": (
        "An opposing comment wrote: an ordinary employee caught in this would be gone permanently, why does a rich man get to come back?",
        "批判的なコメントはこう書いています。普通の社員なら永久解雇なのに、なぜ金持ちは戻れるのか、と。",
    ),
    "TK7.01#7": (
        "A supportive comment wrote: he admitted his mistake, apologized, and went to therapy, what more do you want?",
        "擁護するコメントはこう書いています。彼は過ちを認め、謝罪し、セラピーにも通った。これ以上何を求めるのか、と。",
    ),
    "TK7.01#8": (
        "Why did many people support him? An admission without shifting blame often softens the listener's anger.",
        "なぜ多くの人が彼を支持したのか。責任転嫁のない謝罪は、聞き手の怒りを和らげることが多いからです。",
    ),
    "TK7.01#9": (
        "And when someone we admire is questioned harshly, many people defend them even more strongly.",
        "そして尊敬する人物が厳しく追及されると、かえって強く擁護したくなる人も少なくありません。",
    ),
    "TK7.01#10": (
        "In truth, the two sides are asking two different questions. One side asks: did he pose a risk to security?",
        "実のところ、双方は異なる二つの問いを立てています。一方は、安全保障にリスクをもたらしたのかと問い、",
    ),
    "TK7.01#11": (
        "The other asks: does the company need him?",
        "もう一方は、会社は彼を必要としているのかと問うています。",
    ),
    "TK7.01#12": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
    "TK8.01#1": (
        "What will happen next to Jensen Huang?",
        "ジェンスン・フアン氏に、次に何が起こるのでしょうか。",
    ),
    "TK8.01#2": (
        "These are projections based on behavioral analysis, not news.",
        "これはニュースではなく、行動分析に基づく予測です。",
    ),
    "TK8.01#3": (
        "First scenario, most likely: he stays, but power is shared. Nvidia has created new chief compliance officer and chief security officer roles.",
        "第一のシナリオ、最も可能性が高いのは、彼が留任しつつ権限を分散する道です。エヌビディアは新たにコンプライアンス責任者とセキュリティ責任者の役職を設けました。",
    ),
    "TK8.01#4": (
        "Psychologically, that is how an organization builds the people who dare to say no, which it previously lacked.",
        "心理学的には、これまで組織に欠けていた「ノー」と言える存在を制度として作る方法です。",
    ),
    "TK8.01#5": (
        "Second scenario: if upcoming hearings uncover new information, the question of whether he should stay will return.",
        "第二のシナリオ。今後の公聴会で新たな情報が明らかになれば、留任すべきかという問いが再び浮上するでしょう。",
    ),
    "TK8.01#6": (
        "Third scenario: within one to two years, he chooses to step back into an advisory role, writing his own final chapter instead of letting others write it.",
        "第三のシナリオ。一、二年以内に自ら顧問的な立場へ退き、他人に書かせるのではなく自分で最終章を書く道を選ぶことです。",
    ),
    "TK8.01#7": (
        "For Alice, everything depends on the investigation's conclusion. Until then, she has not been found guilty of anything.",
        "アリス氏については、すべてが調査の結論次第です。それまでは、彼女が何かで有罪とされたわけではありません。",
    ),
    "TK8.01#8": (
        "One pinned comment wrote: wishing his family peace, let them heal their own private matters.",
        "固定されたコメントにはこうありました。彼のご家族に平穏が戻ることを願います。家庭の問題は彼ら自身で癒やさせてあげて、と。",
    ),
    "TK8.01#9": (
        "And another comment: no matter your position, always keep someone beside you who dares to tell you the truth.",
        "そして別のコメント。どんな立場にいても、自分に真実を言ってくれる人をそばに置くべきだ、と。",
    ),
    "TK8.01#10": (
        "Private boxes, when placed inside a position of power, sooner or later touch each other.",
        "私的な箱も、権力の座に置かれれば、遅かれ早かれ互いに触れ合うことになるのです。",
    ),
    "TK8.01#11": (
        "Full analysis on the Amber Eyes YouTube channel, link in bio.",
        "詳しい分析はYouTubeチャンネル、アンバー・アイズで。リンクはプロフィールにあります。",
    ),
}


def parse_md():
    clips = {}
    cur = None
    for line in MD_PATH.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^###\s+(TK\d+)\s+", line)
        if m:
            cur = m.group(1)
            clips[cur] = []
            continue
        if cur and line.startswith("| `TK"):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) >= 5:
                sid = parts[1].strip("`")
                role = parts[2]
                vi_text = parts[3]
                clips[cur].append((sid, role, vi_text))
    return clips


def run_lang(lang: str, clips: dict):
    os.environ["AE_EP"] = "70"
    os.environ["AE_LANG"] = lang
    import importlib
    import generate_higgs_prod_jh as G
    importlib.reload(G)

    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write

    print(f"\n=== [TK {lang.upper()}] Loading Higgs Audio v3 ===", flush=True)
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")
    refs = {}
    for role, (w, t) in G.REF.items():
        refs[role] = (
            model.encode_reference_audio(str(w)),
            t.read_text(encoding="utf-8").strip(),
            w.name,
        )

    lang_out = OUT_BASE / lang
    wav_dir = lang_out / "wavs"
    wav_dir.mkdir(parents=True, exist_ok=True)

    for clip_id, items in clips.items():
        clip_wavs = []
        for sid, role, vi_text in items:
            if lang == "vi":
                text = vi_text
            elif lang == "en":
                text = TRANSLATIONS[sid][0]
            else:
                text = TRANSLATIONS[sid][1]

            dst = wav_dir / f"{sid.replace('#', '_')}.wav"
            if not dst.exists():
                codes, ref_text, ref_name = refs[role]
                seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|{lang}".encode()).hexdigest()[:8], 16)
                t0 = time.time()
                res = list(model.generate(
                    text=text, ref_audio_codes=codes, ref_text=ref_text,
                    temperature=0.8, top_p=0.95, seed=seed,
                    fade_in_ms=30.0, fade_out_ms=15.0,
                ))
                audio_write(str(dst), res[0].audio, res[0].sample_rate)
                G.trim_silence_tail(dst)
                print(f"  [{lang}] {sid} ({role}) -> {dst.name} {time.time()-t0:.1f}s", flush=True)
                del res
            clip_wavs.append(dst)

        # Concat with 0.35s silence between sentences and normalize to -16 LUFS
        concat_txt = lang_out / f"{clip_id}_concat.txt"
        sil_wav = lang_out / "_sil_035.wav"
        if not sil_wav.exists():
            subprocess.run([
                "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                "-t", "0.35", str(sil_wav)
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        lines = []
        for i, w in enumerate(clip_wavs):
            lines.append(f"file '{w.resolve()}'")
            if i < len(clip_wavs) - 1:
                lines.append(f"file '{sil_wav.resolve()}'")
        concat_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")

        out_mp3 = lang_out / f"{clip_id}_{lang.upper()}.mp3"
        subprocess.run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ar", "48000", "-b:a", "192k", str(out_mp3)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"  [{lang}] Built {out_mp3.name}", flush=True)


def main():
    clips = parse_md()
    total = sum(len(v) for v in clips.values())
    print(f"Parsed {len(clips)} clips, {total} sentences.", flush=True)
    for lang in ("vi", "en", "ja"):
        run_lang(lang, clips)
    print("\nALL DONE!", flush=True)


if __name__ == "__main__":
    main()
