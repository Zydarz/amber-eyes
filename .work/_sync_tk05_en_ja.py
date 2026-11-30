#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đồng bộ Tap05_EN và Tap05_JA sang bản 2 mới nhất (27/11/2026, 50 câu, 10 câu/clip) từ Tap05/SPEC_AUDIO_CLIP_TAP05.json."""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
BACKUP = WORK / "_cu"
BACKUP.mkdir(parents=True, exist_ok=True)

VI_SPEC_PATH = ROOT / "02_SAN_XUAT/TIKTOK/Tap05/SPEC_AUDIO_CLIP_TAP05.json"
EN_DIR = ROOT / "02_SAN_XUAT/TIKTOK/Tap05_EN"
JA_DIR = ROOT / "02_SAN_XUAT/TIKTOK/Tap05_JA"

# Sao lưu bản cũ trước khi ghi đè (L5)
for p in [
    EN_DIR / "SPEC_AUDIO_CLIP_TAP05.json",
    EN_DIR / "KE_HOACH_CLIP_TAP05_EN.md",
    JA_DIR / "SPEC_AUDIO_CLIP_TAP05.json",
    JA_DIR / "KE_HOACH_CLIP_TAP05_JA.md",
]:
    if p.exists():
        shutil.copy2(p, BACKUP / f"{p.stem}_cu_20261128{p.suffix}")

vi_spec = json.loads(VI_SPEC_PATH.read_text(encoding="utf-8"))

TRANSLATIONS = {
    "TK1.01#1": (
        "A serial killer wrote straight to the police: if I send a floppy disk, can you trace it?",
        "連続殺人鬼が警察に直接手紙を送った。「フロッピーディスクを使えば足がつくのか？」"
    ),
    "TK1.01#2": (
        "It sounds like a joke, but that was BTK's real question after thirty years in hiding.",
        "冗談のようだが、30年間逃亡を続けたBTKの実際の質問だった。"
    ),
    "TK1.01#3": (
        "Police immediately set a trap in the newspaper classifieds: \"Rex, it will be okay to send it.\"",
        "警察はすぐさま新聞の案内広告に罠を張った。「レックス、送っても大丈夫だ」と。"
    ),
    "TK1.01#4": (
        "Trusting his enemy's word, he mailed a purple Memorex floppy disk.",
        "敵の言葉を信じ込み、彼は紫色のメモレックス製フロッピーディスクを郵送した。"
    ),
    "TK1.01#5": (
        "He never realized every Word file quietly stores hidden metadata inside.",
        "すべてのWordファイルに、隠されたメタデータが記録されているとは夢にも思わなかった。"
    ),
    "TK1.01#6": (
        "Within minutes of checking, two lines appeared: \"Last modified by: Dennis.\"",
        "わずか数分の解析で、2行の文字が浮かび上がった。「最終更新者：デニス」。"
    ),
    "TK1.01#7": (
        "And the registered organization: \"Christ Lutheran Church.\"",
        "そして登録された組織名：「キリスト・ルーテル教会」。"
    ),
    "TK1.01#8": (
        "When arrested, he asked Lieutenant Landwehr in disbelief: \"Why did you guys lie to me?\"",
        "逮捕された彼は、ランドウェア警部補に呆然と尋ねた。「なぜ私に嘘をついたんだ？」"
    ),
    "TK1.01#9": (
        "The lieutenant answered calmly: \"Because we were trying to catch you.\"",
        "警部補は冷静に答えた。「お前を捕まえるためだ」。"
    ),
    "TK1.01#10": (
        "But how did he outsmart the FBI for thirty years? Watch the full episode, link in bio.",
        "では、なぜ彼は30年間もFBIを欺き続けられたのか？本編はプロフィールのリンクから。"
    ),

    "TK2.01#1": (
        "He got away with murder for thirty years, so why did he start taunting police again?",
        "30年間も逃げ切ったのに、なぜ殺人鬼は再び警察を挑発する手紙を書いたのか？"
    ),
    "TK2.01#2": (
        "All he had to do was stay silent, and he could have lived peacefully until the end.",
        "ただ黙っていさえすれば、一生平穏に暮らせたはずだった。"
    ),
    "TK2.01#3": (
        "But in early 2004, newspapers ran an anniversary piece suggesting BTK was probably dead.",
        "しかし2004年初頭、新聞が記念記事を掲載し、BTKはすでに死んだのだろうと報じた。"
    ),
    "TK2.01#4": (
        "To a malignant narcissist, being forgotten hurts far worse than prison.",
        "悪性自己愛者にとって、忘れ去られることは刑務所よりもはるかに耐え難い屈辱だった。"
    ),
    "TK2.01#5": (
        "He went furious that the world was forgetting the terror he had created.",
        "自分が作り出した恐怖を世界が忘れかけていることに、彼は激昂した。"
    ),
    "TK2.01#6": (
        "His addiction to attention forced him to break cover and write to prove he was alive.",
        "注目への渇望が彼に仮面を脱がせ、生存を誇示する手紙を送らせたのだ。"
    ),
    "TK2.01#7": (
        "In his mind, he invented a concept called \"Factor X\" to blame for all his crimes.",
        "頭の中で彼は「ファクターX」という概念を作り出し、すべての罪をそこに転嫁した。"
    ),
    "TK2.01#8": (
        "That way, he could commit atrocities while believing he was a completely innocent citizen.",
        "そうすることで、残虐な犯行を重ねながらも、自分は善良な市民だと信じ込んだ。"
    ),
    "TK2.01#9": (
        "His obsession with being remembered pushed him straight into his own trap.",
        "名前を記憶されたいという執着が、彼自身を破滅の罠へと突き落とした。"
    ),
    "TK2.01#10": (
        "Decode the full psychology of \"Factor X\" in Episode 5 on YouTube, link in bio.",
        "「ファクターX」の深層心理を徹底解説した第5話はYouTubeで。リンクはプロフィールに。"
    ),

    "TK3.01#1": (
        "This man taught your kids survival skills, held the church keys, and measured every lawn.",
        "この男は子供たちにサバイバルを教え、教会の鍵を預かり、隣人の芝生の長さまで測っていた。"
    ),
    "TK3.01#2": (
        "Dennis Rader was President of the Lutheran Church Council, trusted unconditionally by the congregation.",
        "デニス・レイダーはルーテル教会の評議会議長であり、教区民から絶大な信頼を得ていた。"
    ),
    "TK3.01#3": (
        "He was a Cub Scout leader, patiently teaching values to young boys every weekend.",
        "彼はカブスカウトの指導員として、毎週末子供たちに道徳を熱心に教えていた。"
    ),
    "TK3.01#4": (
        "As a city compliance officer, he was so strict he measured neighbors' lawns with a tape.",
        "市の秩序維持官としては、メジャーで隣人の芝生を測るほど厳格だった。"
    ),
    "TK3.01#5": (
        "People just laughed it off, thinking it was the disciplined habit of a former airman.",
        "周囲はただ笑い飛ばし、元軍人らしい几帳面な性格だと思い込んでいた。"
    ),
    "TK3.01#6": (
        "That is the Halo Effect: when someone wears morality, we go blind to the evil underneath.",
        "これこそがハロー効果だ。道徳の衣を纏えば、人はその裏の悪に盲目になる。"
    ),
    "TK3.01#7": (
        "Inside his head stood a concrete wall separating his family life from his hunting world.",
        "彼の頭の中には、家庭生活と狩りの世界を隔てる分厚いコンクリートの壁があった。"
    ),
    "TK3.01#8": (
        "His wife, kids, and church were the perfect shield hiding him from an entire town for thirty years.",
        "妻と子供、そして教会は、30年間も街全体の目を欺く完璧な盾となった。"
    ),
    "TK3.01#9": (
        "Nobody suspected a thing, until the day that mask shattered in front of his own family.",
        "誰も気づかなかった。家族の目の前で、その仮面が粉々に砕け散るその日までは。"
    ),
    "TK3.01#10": (
        "Watch the full psychological profile of Dennis Rader at the link in bio.",
        "デニス・レイダーの完全心理プロファイルは、プロフィールのリンクから。"
    ),

    "TK4.01#1": (
        "The father who walked you down the aisle turns out to be a killer hunted for thirty years.",
        "バージンロードで手を引いてくれた父が、30年間追われ続けた連続殺人鬼だったとしたら。"
    ),
    "TK4.01#2": (
        "Behind the offender's arrogance lies a tragedy crashing down on innocent loved ones.",
        "犯人の傲慢さの裏には、罪のない家族に降りかかる深い悲劇がある。"
    ),
    "TK4.01#3": (
        "Listen to the words of Kerri Rawson, the biological daughter of Dennis Rader.",
        "デニス・レイダーの実の娘、ケリ・ローソンの言葉に耳を傾けてみよう。"
    ),
    "TK4.01#4": (
        "The world saw a monster, but to me, he was the most devoted father.",
        "「世界中が彼を怪物と呼ぶけれど、私にとって彼は最高の父親でした」。"
    ),
    "TK4.01#5": (
        "He taught me to ride a bike, took me fishing, and proudly walked me down the aisle.",
        "「自転車の乗り方を教え、釣りに連れて行き、誇らしげに結婚式で手を引いてくれました」。"
    ),
    "TK4.01#6": (
        "When the FBI knocked and told me my dad was BTK, the ground collapsed beneath my feet.",
        "「FBIがドアを叩き、父がBTKだと告げた瞬間、足元の地面が崩れ落ちました」。"
    ),
    "TK4.01#7": (
        "The greatest pain was not fear, but the feeling of absolute betrayal.",
        "「一番辛かったのは恐怖ではなく、信頼を根底から裏切られたという絶望感でした」。"
    ),
    "TK4.01#8": (
        "How could I accept that the man who wished me goodnight destroyed dozens of families?",
        "「毎晩おやすみと言ってくれた人が、何十もの家族を破壊したなんて、どう受け入れればいいのでしょう」。"
    ),
    "TK4.01#9": (
        "It is a wound in my soul that will never heal for the rest of my life.",
        "「それは、私の残りの人生で決して癒えることのない心の傷です」。"
    ),
    "TK4.01#10": (
        "The full story behind the Rader family door is in Episode 5, link in bio.",
        "レイダー家の扉の向こうの真実は、第5話の本編で。リンクはプロフィールに。"
    ),

    "TK5.01#1": (
        "For someone addicted to being feared by the world, what punishment is worse than death?",
        "世界中から恐れられることに依存した男にとって、死よりも恐ろしい罰とは何か？"
    ),
    "TK5.01#2": (
        "August 18, 2005, inside a Wichita courtroom.",
        "2005年8月18日、ウィチタの法廷。"
    ),
    "TK5.01#3": (
        "Dennis Rader received ten consecutive life sentences, at least 175 years without parole.",
        "デニス・レイダーに10回連続の終身刑、仮釈放なしで最低175年の判決が下された。"
    ),
    "TK5.01#4": (
        "Before the bench, he showed no remorse, only endless self-pity.",
        "法廷で彼は一片の反省も見せず、ただ自己憐憫に浸り続けた。"
    ),
    "TK5.01#5": (
        "Today, in his eighties, he is locked in solitary confinement at El Dorado prison.",
        "現在、80歳を超えた彼は、エルドラド刑務所の独房に隔離されている。"
    ),
    "TK5.01#6": (
        "No press, no spotlight, completely cut off from the outside world.",
        "メディアも、スポットライトもない。外界から完全に遮断された空間。"
    ),
    "TK5.01#7": (
        "For a man who craved attention his entire life, absolute silence is the cruelest hell.",
        "生涯を通じて注目を渇望した男にとって、絶対的な沈黙こそが最も残酷な地獄なのだ。"
    ),
    "TK5.01#8": (
        "He fooled his neighbors, his family, and the police for thirty years.",
        "彼は30年間、隣人も、家族も、警察さえも欺き通した。"
    ),
    "TK5.01#9": (
        "Yet he could never defeat the narcissistic monster inside himself.",
        "だが、自分自身の内側に棲む自己愛という怪物にだけは、決して勝てなかった。"
    ),
    "TK5.01#10": (
        "Watch the full 30-year hunt for BTK on Amber Eyes YouTube, link in bio.",
        "30年に及ぶBTK追跡の全記録は、YouTubeのAmber Eyesで。リンクはプロフィールに。"
    ),
}

CLIP_META = {
    "TK1": ("The Floppy Disk Gambit", "フロッピーディスクの賭け"),
    "TK2": ("The 13-Year Silence Paradox", "13年間の沈黙という矛盾"),
    "TK3": ("The Perfect Neighbor in Park City", "パークシティの完璧な隣人"),
    "TK4": ("The Wedding Day Shock", "結婚式の日、崩れ落ちた信頼"),
    "TK5": ("A Punishment Worse Than Death", "死よりも恐ろしい罰"),
}

def build_spec(lang_code, idx):
    spec = json.loads(json.dumps(vi_spec))
    spec["_readme"] = f"TikTok Episode 05 ({lang_code}) Audio & Production Spec — synced 28/11/2026 from KE_HOACH_CLIP_TAP05.md (v2, 50 lines)."
    spec["_language"] = lang_code
    spec["_title"] = "THE PURPLE FLOPPY DISK & MALIGNANT NARCISSISM" if lang_code == "EN" else "紫のフロッピーディスクと悪性自己愛"
    for item in spec["_clips_summary"]:
        item["title"] = CLIP_META[item["clip"]][idx]
    for cid, cdata in spec["clips"].items():
        cdata["title"] = CLIP_META[cid][idx]
        for line in cdata["lines"]:
            line["text"] = TRANSLATIONS[line["id"]][idx]
    return spec

en_spec = build_spec("EN", 0)
ja_spec = build_spec("JA", 1)

(EN_DIR / "SPEC_AUDIO_CLIP_TAP05.json").write_text(json.dumps(en_spec, ensure_ascii=False, indent=1), encoding="utf-8")
(JA_DIR / "SPEC_AUDIO_CLIP_TAP05.json").write_text(json.dumps(ja_spec, ensure_ascii=False, indent=1), encoding="utf-8")

def write_md(path, title, spec):
    lines = [
        f"# {title}",
        "",
        "*Updated: 28/11/2026 · Synced with Tap05 v2 (50 lines, 10 lines/clip)*",
        "",
    ]
    for cid, cdata in spec["clips"].items():
        lines.append(f"## {cid} — {cdata['title']}")
        lines.append(f"*BGM: `{cdata['bgm']}`*")
        lines.append("")
        lines.append("| ID | Role | Emotion | Speed | Pause | BG | Motion | Text |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for l in cdata["lines"]:
            lines.append(f"| `{l['id']}` | {l['role']} | {l['emotion']} | {l['speed']} | {l['pause_after']} | `{l['bg']}` | {l['motion']} | {l['text']} |")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")

write_md(EN_DIR / "KE_HOACH_CLIP_TAP05_EN.md", "TIKTOK CLIP PLAN — EPISODE 05 (EN)", en_spec)
write_md(JA_DIR / "KE_HOACH_CLIP_TAP05_JA.md", "TikTokショート動画制作計画 — 第05話 (JA)", ja_spec)

print("Synced EN & JA specs and plans: 50 lines each.")
