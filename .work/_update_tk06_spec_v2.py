#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật SPEC_AUDIO_CLIP_TAP06.json (VI, EN, JA) từ KE_HOACH_CLIP_TAP06.md bản 30/11/2026."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_VI = ROOT / "02_SAN_XUAT/TIKTOK/Tap06/KE_HOACH_CLIP_TAP06.md"

SPEC_VI = ROOT / "02_SAN_XUAT/TIKTOK/Tap06/SPEC_AUDIO_CLIP_TAP06.json"
SPEC_EN = ROOT / "02_SAN_XUAT/TIKTOK/Tap06_EN/SPEC_AUDIO_CLIP_TAP06.json"
SPEC_JA = ROOT / "02_SAN_XUAT/TIKTOK/Tap06_JA/SPEC_AUDIO_CLIP_TAP06.json"

EN_TEXTS = {
    "TK1.01#1": "Shaking hands with the First Lady, wearing a clown suit, and hiding twenty-nine grim secrets beneath the floorboards.",
    "TK1.01#2": "May 6, 1978, at a parade in Chicago.",
    "TK1.01#3": "A sharp, confident man shakes hands with First Lady Rosalynn Carter.",
    "TK1.01#4": "Pinned to his suit lapel is an S-shaped security badge issued by the United States Secret Service.",
    "TK1.01#5": "He was also seen as a generous neighbor who regularly dressed as Pogo the Clown for charity.",
    "TK1.01#6": "A predator's mask is not woven from isolation, but from social status and the halo of respectability.",
    "TK1.01#7": "Putting on clown makeup or shaking hands with politicians served two vital purposes in Gacy's mind.",
    "TK1.01#8": "It acted like self-hypnosis, convincing him he was a great citizen standing above the law.",
    "TK1.01#9": "No one suspected a thing, until the stench of decay rose from beneath his house.",
    "TK1.01#10": "Watch the full Episode 6 dossier on Amber Eyes at the link in bio.",

    "TK2.01#1": "A pair of handcuffs and a magic trick. A deadly trap that claimed thirty-three lives.",
    "TK2.01#2": "The case file draws a sharp line between John Wayne Gacy's modus operandi and his psychological signature.",
    "TK2.01#3": "For his modus operandi, he constantly adapted his tactics to overpower his targets with ease.",
    "TK2.01#4": "He lured young victims with promises of high-paying work, then offered alcohol or cannabis to dull their resistance.",
    "TK2.01#5": "Next, he invited them to play a handcuff magic trick, fooling them into locking their own wrists.",
    "TK2.01#6": "By contrast, his psychological signature remained rigid and never changed.",
    "TK2.01#7": "He kept class rings, wallets, and driver's licenses to feed his delusional hunger.",
    "TK2.01#8": "Most chillingly, he buried the bodies beneath his own floorboards so he could walk above them every day.",
    "TK2.01#9": "It was not a hiding place, but an underground kingdom affirming his absolute power over life and death.",
    "TK2.01#10": "Explore the full psychological breakdown of John Wayne Gacy in Episode 6, link in bio.",

    "TK3.01#1": "The killer taps on the police cruiser window, offers them beer, and declares: You won't find a thing.",
    "TK3.01#2": "Two unmarked police cars tailed Gacy's Oldsmobile from early morning until midnight.",
    "TK3.01#3": "In the freezing winter night, he calmly pulled over and invited the officers into a diner for dinner.",
    "TK3.01#4": "He laughed, bought them beer, and said: I know you guys are just doing your job, but it's useless.",
    "TK3.01#5": "Taunting investigators is an extreme expression of power compensation.",
    "TK3.01#6": "Being tailed by an entire police unit did not frighten Gacy; it triggered an intense rush of excitement.",
    "TK3.01#7": "He viewed law enforcement as an audience admiring his superior intellect.",
    "TK3.01#8": "By manipulating his pursuers' emotions, he lulled himself into believing he was untouchable.",
    "TK3.01#9": "Yet that very arrogance became the spark that drove police to tear his house apart.",
    "TK3.01#10": "Watch this breathless battle of wits in Episode 6 on YouTube, link in bio.",

    "TK4.01#1": "Eating dinner and sleeping soundly right above twenty-six bodies. The chilling compartmentalization of a malignant mind.",
    "TK4.01#2": "After just a few scoops of the shovel, the detective's hand struck cloth and human bone in the damp soil.",
    "TK4.01#3": "Directly beneath the living room where he hosted friends and the bedroom where he slept lay a mass grave.",
    "TK4.01#4": "A total of twenty-six bodies were found packed into the crawlspace beneath the house.",
    "TK4.01#5": "How could a killer live peacefully for years directly above a graveyard of his own making?",
    "TK4.01#6": "The answer lies in extreme cognitive compartmentalization within a psychopathic brain.",
    "TK4.01#7": "Gacy built two sealed drawers in his mind that were never allowed to intersect.",
    "TK4.01#8": "After ending a life below, he washed up, went upstairs for dinner, and slept as if nothing had happened.",
    "TK4.01#9": "A cold mental wall completely separated the good neighbor from the monster.",
    "TK4.01#10": "Watch the detailed analysis of compartmentalization in Episode 6 at the link in bio.",

    "TK5.01#1": "He murdered thirty-three people, yet in court he claimed to be the thirty-fourth victim.",
    "TK5.01#2": "On March 12, 1980, the jury completely rejected Gacy's insanity defense.",
    "TK5.01#3": "He was convicted on all thirty-three counts of murder and sentenced to death.",
    "TK5.01#4": "Through fourteen years on death row at Menard, he never offered a single apology.",
    "TK5.01#5": "Instead, he painted over two thousand portraits of Pogo the Clown to auction off for profit.",
    "TK5.01#6": "Calling himself the thirty-fourth victim was the peak of pathological self-pity.",
    "TK5.01#7": "To a psychopath, losing privilege and freedom is the tragedy, never the lives he destroyed.",
    "TK5.01#8": "At midnight on May 10, 1994, at Stateville Correctional Center, his execution was carried out.",
    "TK5.01#9": "Until his final breath, he stubbornly refused to bow before justice.",
    "TK5.01#10": "Watch the complete John Wayne Gacy dossier on the Amber Eyes YouTube channel, link in bio.",
}

JA_TEXTS = {
    "TK1.01#1": "大統領夫人と握手を交わし、ピエロの衣装をまとい、床下に二十九の戦慄の秘密を隠していた。",
    "TK1.01#2": "一九七八年五月六日、シカゴのパレード会場。",
    "TK1.01#3": "身なりの整った自信に満ちた男が、ロザリン・カーター大統領夫人と握手を交わす。",
    "TK1.01#4": "スーツの襟元には、アメリカ合衆国シークレットサービスが発行したS字型の保安バッジが光っていた。",
    "TK1.01#5": "彼はまた、チャリティでピエロのポゴに扮する親切な隣人としても知られていた。",
    "TK1.01#6": "捕食者の仮面は孤独からではなく、社会的地位と名声のオーラから織り上げられる。",
    "TK1.01#7": "ピエロの化粧も政治家との握手も、ゲイシーの心の中では二つの決定的な役割を果たしていた。",
    "TK1.01#8": "それは自己催眠のように作用し、自分は法の上に立つ偉大な市民だと信じ込ませたのだ。",
    "TK1.01#9": "家の下から異臭が漂い始めるまで、誰一人として疑う者はいなかった。",
    "TK1.01#10": "アンバーアイズの第六話本編は、プロフィールのリンクからご覧いただけます。",

    "TK2.01#1": "一組の手錠と一つの手品。三十三人の命を奪った死の罠。",
    "TK2.01#2": "捜査資料は、ジョン・ウェイン・ゲイシーの犯行手口と心理的署名を明確に切り分けている。",
    "TK2.01#3": "犯行手口について、彼は標的を確実に制圧するため常に手法を変化させていた。",
    "TK2.01#4": "高収入の仕事で若い被害者を誘い出し、酒や大麻を勧めて抵抗力を奪った。",
    "TK2.01#5": "次に手錠を使った手品に誘い、被害者自身の手に手錠をかけさせて施錠した。",
    "TK2.01#6": "対照的に、心理的署名だけは決して変わることのない不変の痕跡だった。",
    "TK2.01#7": "彼は妄想的な飢えを満たすため、卒業指輪や財布、運転免許証を手元に残した。",
    "TK2.01#8": "最も異様だったのは、毎日その上を歩くために自宅の床下に遺体を埋めたことだ。",
    "TK2.01#9": "そこは隠蔽場所ではなく、生殺与奪の権を誇示する彼だけの地下王国だった。",
    "TK2.01#10": "ジョン・ウェイン・ゲイシーの心理分析全編は第六話で、リンクはプロフィールに。",

    "TK3.01#1": "犯人はパトカーの窓を叩き、ビールを勧めてこう言い放った。何も見つかりはしないよ。",
    "TK3.01#2": "二台の覆面パトカーが、早朝から深夜までゲイシーのオールズモビルを尾行し続けた。",
    "TK3.01#3": "凍える冬の夜、彼は平然と車を止め、捜査官たちをダイナーの夕食に誘った。",
    "TK3.01#4": "彼は大笑いしながらビールを奢り、仕事なのは分かるが無駄なことだと言い放った。",
    "TK3.01#5": "捜査官を挑発する行為は、権力補償メカニズムの極端な表れである。",
    "TK3.01#6": "警察部隊に尾行されてもゲイシーは恐れず、むしろ強烈な興奮を覚えていた。",
    "TK3.01#7": "彼は法執行官を、自分の優れた知性を称賛する観客のように見なしていたのだ。",
    "TK3.01#8": "追う側の感情を操ることで、自分は誰にも触れられない存在だと酔いしれていた。",
    "TK3.01#9": "だがその傲慢さこそが、警察に彼の家を徹底的に暴かせる引き金となった。",
    "TK3.01#10": "息詰まる心理戦の全貌はYouTube第六話で、プロフィールのリンクから。",

    "TK4.01#1": "二十六体の遺体の真上で夕食をとり、安らかに眠る。悪性精神が持つ戦慄の区画化。",
    "TK4.01#2": "シャベルを数回入れただけで、刑事の手は湿った土の中の布切れと人骨に触れた。",
    "TK4.01#3": "友人を招いた居間と毎晩眠る寝室のすぐ真下に、集団墓地が広がっていた。",
    "TK4.01#4": "家の床下空間から、合計二十六体の遺体が押し込められた状態で発見された。",
    "TK4.01#5": "なぜ殺人犯は、自ら作った墓場の上で何年も平穏に暮らすことができたのか。",
    "TK4.01#6": "その答えは、サイコパスの脳が持つ極端な認知の区画化にある。",
    "TK4.01#7": "ゲイシーは心の中に決して交わることのない二つの独立した引き出しを作った。",
    "TK4.01#8": "地下で犯行を終えると綺麗に体を洗い、上に戻って夕食をとり、何事もなかったかのように眠った。",
    "TK4.01#9": "冷酷な心の壁が、善良な隣人と怪物を完全に切り離していたのだ。",
    "TK4.01#10": "区画化メカニズムの詳細な解説は第六話で、プロフィールのリンクから。",

    "TK5.01#1": "三十三人を殺害しながら、法廷で彼は自らを三十四人目の被害者だと主張した。",
    "TK5.01#2": "一九八〇年三月十二日、陪審員はゲイシーの心神喪失の主張を完全に退けた。",
    "TK5.01#3": "彼は三十三件すべての殺人で有罪となり、最高刑である死刑を言い渡された。",
    "TK5.01#4": "メナード刑務所での十四年間の死刑執行待ちの間、彼は一度も謝罪の言葉を口にしなかった。",
    "TK5.01#5": "それどころか、ピエロのポゴの絵を二千枚以上描き、オークションで売って利益を得た。",
    "TK5.01#6": "自らを三十四人目の被害者と呼ぶ姿は、病的な自己憐憫の極みである。",
    "TK5.01#7": "サイコパスにとって悲劇なのは特権と自由を失うことであり、奪った命ではない。",
    "TK5.01#8": "一九九四年五月十日深夜、ステートビル矯正施設にて死刑が執行された。",
    "TK5.01#9": "最期の瞬間まで、彼は正義の前に屈することを頑なに拒み続けた。",
    "TK5.01#10": "ジョン・ウェイン・ゲイシーの完全ファイルはYouTubeアンバーアイズで、リンクはプロフィールに。",
}

def parse_md_vi():
    text = MD_VI.read_text(encoding="utf-8")
    clips = {}
    cur_clip = None
    for line in text.splitlines():
        m_h = re.match(r"^###\s+(TK\d+)\s+—\s+\"([^\"]+)\"", line)
        if m_h:
            cur_clip = m_h.group(1)
            clips[cur_clip] = {"title": m_h.group(2), "lines": []}
            continue
        if cur_clip and line.startswith("| `TK"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 9:
                cid = parts[0].strip("`")
                role = parts[1]
                emotion = parts[2]
                speed = float(parts[3])
                pause = float(parts[4])
                bg = parts[5].strip("`")
                motion = parts[6]
                speech = parts[7]
                clips[cur_clip]["lines"].append({
                    "id": cid,
                    "role": role,
                    "emotion": emotion,
                    "speed": speed,
                    "pause_after": pause,
                    "bg": bg,
                    "motion": motion,
                    "text": speech,
                })
    return clips

def update_spec(spec_path, lang, clips_vi, text_map=None):
    data = json.loads(spec_path.read_text(encoding="utf-8"))
    for cid, cinfo in clips_vi.items():
        if cid not in data["clips"]:
            data["clips"][cid] = {}
        new_lines = []
        for l in cinfo["lines"]:
            nl = dict(l)
            if text_map is not None:
                nl["text"] = text_map[l["id"]]
            new_lines.append(nl)
        data["clips"][cid]["lines"] = new_lines
    spec_path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Updated {spec_path} ({lang}): {sum(len(c['lines']) for c in clips_vi.values())} lines")

if __name__ == "__main__":
    clips_vi = parse_md_vi()
    assert sum(len(c["lines"]) for c in clips_vi.values()) == 50, "Expected 50 lines"
    update_spec(SPEC_VI, "VI", clips_vi, None)
    update_spec(SPEC_EN, "EN", clips_vi, EN_TEXTS)
    update_spec(SPEC_JA, "JA", clips_vi, JA_TEXTS)
