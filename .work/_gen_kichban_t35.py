# -*- coding: utf-8 -*-
"""Sinh lai kich ban EN / JA cho Tap 35 tu JSON nguon (khong sua noi dung tho).

Nguon suy ra: .work/script_tap35_EN.json / .work/script_tap35_JA.json
(34 element, 238 cau, dung cau ma theo thu tu voi TIENG DUNG DA XUAT BAN video).
Metadata lay tu KeHoach_Video_Tap35_EN.md / _JA.md (muc B1).
Format output dung khu mau kichban_tap35_22112026.md (VI).

--check : chi do, khong ghi file.
"""
import json, os, re, sys, datetime, shutil

sys.stdout.reconfigure(encoding='utf-8')

ROOT = 'D:/TEST/Gax/amber-eyes'
KB = ROOT + '/01_KICH_BAN/Ho_So_Toi_Pham'
WORK = ROOT + '/.work'

ROLE_EN = {'H': 'HOST', 'D': 'INVESTIGATOR', 'C': 'PSYCHOLOGIST',
           'N': 'WITNESS', 'N1': 'WITNESS'}
ROLE_JA = {'H': 'ホスト', 'D': '捜査官', 'C': '心理学者',
           'N': '目撃者', 'N1': '目撃者'}

ACT_TITLES = {
    'EN': {1: "Act 1 · The Neon Shadows of Tsim Sha Tsui & a 14-Year-Old Witness's Confession",
           2: "Act 2 · A Small Debt Becomes a Coercive Trap & the Kowloon Gang",
           3: "Act 3 · The Escalation of Dehumanization & the Collapse of the Self",
           4: "Act 4 · The 2000 Trial, the 2004 Appeal & the Judgment of the Court",
           5: "Act 5 · The Aftermath, the Bystander Effect & 3 Survival Lessons"},
    'JA': {1: "第1幕 · 尖沙咀のネオンと影、14歳の証人の告白",
           2: "第2幕 · 小さな借金と強制統制の罠、九龍西のグループ",
           3: "第3幕 · 非人間化のエスカレーションと自己の崩壊",
           4: "第4幕 · 2000年の裁判、2004年の控訴審と判決",
           5: "第5幕 · 残る爪跡、傍観者効果、そして3つの生き残り教訓"},
}

HEADER = {
'EN': """# FORENSIC & CRIMINAL PSYCHOLOGY AUDIO SCRIPT — EPISODE 35: THE HELLO KITTY CASE

* **Subject:** The abduction, captivity and killing of Fan Man-yee (23), held in a third-floor flat at 31 Granville Road, Tsim Sha Tsui, March–April 1999, by a debt-collection trio linked to the Wo Shing Wo triad; arrests in May 1999.
* **Psychological focus (K10 / §A2c):** Groupthink & peer de-individuation · Escalation of dehumanization · Compartmentalization · Trauma in a teenage witness.
* **Length:** 1 781,63 s (≈ 29 min 42 s) — measured from the EN master.
* **Casts:** HOST (Cú) 42,4 % · INVESTIGATOR (Sói) 29,4 % · PSYCHOLOGIST (Cáo) 23,1 % · WITNESS (Cừu, 14-y/o) 5,1 %.
* **Format:** Standard A2 — five standard acts following the 10-marker psychological & behavioural ecosystem (A2c) and Rule K10.
* **YouTube safety standard (Rule V9):** 100 % YouTube Safe per Standard V9 — no graphic depiction of the violence; the episode stays on the psychological mechanisms and the legal outcome.
* **Source of this file:** rendered from `.work/script_tap35_EN.json` (34 elements / 238 sentences) — the exact text used for the EN master audio and for the published EN video.
""",
'JA': """# フォレンジック・犯罪心理学 音声スクリプト — 第35話：ハローキティ事件

* **題材:** 1999年3〜4月、尖沙咀グランビルロード31号3階に監禁され、拷問を受けて死亡した Fan Man-yee（23歳）。和勝和の闇金融と結びついた三人組が誘拐・監禁・遺体分割を実行。5月に逮捕。
* **心理の焦点（K10 / §A2c）:** 集団思考とpeer de-individuation · 非人間化のエスカレーション · 心の区画化 · 未成年証人のトラウマ。
* **尺:** 2 242,47秒（約37分22秒）— JAマスター実測。
* **配役:** ホスト（Cú）42,4 % · 捜査官（Sói）29,4 % · 心理学者（Cáo）23,1 % · 証人（Cừu／14歳）5,1 %。
* **フォーマット:** 標準A2 — 10項目の心理・行動エコシステム（A2c）とK10ルールに基づく5幕構成。
* **検閲ルール:** 基準V9による100% YouTube Safe — 残虐な描写を避け、心理メカニズムと法的結果に焦点。
* **本ファイルの出典:** `.work/script_tap35_JA.json`（34要素 / 238文）から生成。JAマスター音声および公開JA動画で使用された原文と一致。
""",
}

CAST_TABLE = {
'EN': """## CAST & VOICE STRUCTURE

| Code | Role | Voice | Voice characteristics |
| :--- | :--- | :--- | :--- |
| **H** | **Host (Narrator)** | Cú (Host Amber Eyes) | Warm, serious, incisive, thoroughly guiding the audience |
| **D** | **Investigator** | Sói (Investigator) | Middle-aged male, upright, forceful, resolute |
| **C** | **Psychology Expert** | Cáo (Forensic psychologist) | Sharp female, composed, objective, rich in behavioural science |
| **N** | **Ordinary person** | Cừu (teenage witness, 14) / Kowloon resident | Sincere, anxious, reflects a real-life perspective |
""",
'JA': """## 配役とボイス構成

| 記号 | 役割 | 声の出演者 | 声の特徴 |
| :--- | :--- | :--- | :--- |
| **H** | **ホスト（ナレーター）** | Cú（ホスト Amber Eyes） | 温かく深刻で鋭く、視聴者を親切に導く |
| **D** | **捜査官** | Sói（捜査官） | 中年男性、節度があり、鋭く、信念が強い |
| **C** | **心理学者** | Cáo（法・臨床心理学者） | 冷静で鋭い女性、客観的、行動科学に富む |
| **N** | **一般市民** | Cừu（14歳の少年証人／九龍の住民） | 素直で動揺し、現実の視点を映す |
""",
}


def split_sentences(text, lang):
    """Tach thanh cau, giu nguyen dau cham doi."""
    t = text.strip()
    if lang == 'JA':
        out, cur = [], ''
        for ch in t:
            cur += ch
            if ch in '。':
                out.append(cur.strip()); cur = ''
        if cur.strip():
            out.append(cur.strip())
        return out
    parts = re.split(r'(?<=[.!?])\s+', t)
    return [p.strip() for p in parts if p.strip()]


def build(lang):
    src = f'{WORK}/script_tap35_{lang}.json'
    data = json.load(open(src, encoding='utf-8'))
    roles = ROLE_EN if lang == 'EN' else ROLE_JA
    out = [HEADER[lang].rstrip('\n'), '', CAST_TABLE[lang].rstrip('\n'), '']
    n_sent = 0
    cur_act = None
    for el in data:
        act = el.get('act')
        if act != cur_act:
            cur_act = act
            out.append('## ' + ACT_TITLES[lang][act])
            out.append('')
        kind = el.get('kind', '')
        if kind == 'BGM':
            out.append('**[BGM]:** ' + el.get('desc', '').strip())
            out.append('')
        elif kind == 'SFX':
            out.append('**[SFX]:** ' + el.get('desc', '').strip())
            out.append('')
        else:
            role = el.get('role', 'H')
            role = 'N1' if role == 'N' else role
            label = roles.get(role, role)
            direction = el.get('direction', '').strip()
            sents = el.get('sentences')
            if not sents:
                sents = split_sentences(el.get('text', ''), lang)
            else:
                # 'sentences' = list of {id, text, words}
                sents = [s['text'].strip() if isinstance(s, dict) else str(s).strip()
                         for s in sents if str(s).strip()]
            n_sent += len(sents)
            out.append(f'**{label}** *({direction})*:')
            for i, s in enumerate(sents):
                pre = '"' if i == 0 else ''
                suf = '"' if i == len(sents) - 1 else ''
                out.append(pre + s + suf)
            out.append('')
    return '\n'.join(out).rstrip('\n') + '\n', len(data), n_sent


def main():
    check = '--check' in sys.argv
    for lang, outpath in (('EN', f'{KB}/Tap35_EN/kichban_tap35_EN.md'),
                          ('JA', f'{KB}/Tap35_JA/kichban_tap35_JA.md')):
        md, n_el, n_sent = build(lang)
        print(f'--- {lang}: elements={n_el} sentences={n_sent} chars={len(md)} -> {outpath}')
        if check:
            continue
        if os.path.exists(outpath):
            ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
            bdir = f'{WORK}/_cu/t35_kichban_{ts}'
            os.makedirs(bdir, exist_ok=True)
            shutil.copy2(outpath, os.path.join(bdir, os.path.basename(outpath)))
            print('   backup ->', bdir)
        else:
            print('   (file chua ton tai -> tao moi, khong can backup)')
        os.makedirs(os.path.dirname(outpath), exist_ok=True)
        with open(outpath, 'w', encoding='utf-8', newline='\n') as f:
            f.write(md)
        print('   wrote', os.path.getsize(outpath), 'bytes')


if __name__ == '__main__':
    main()
