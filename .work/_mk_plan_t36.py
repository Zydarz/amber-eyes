# -*- coding: utf-8 -*-
"""Tao file ke hoach EN/JA cho Tap 36 + copy intro JA.

- copy assets/brand/intro_kenh_JA_t35.mov -> intro_kenh_JA_t36.mov (kiem tra MD5
  giong cac intro JA khac truoc khi copy)
- viet KeHoach_Video_Tap36_EN.md / _JA.md (canon, dung ten ma edition.py tro toi)
- ghi deo stub Production_Plan_Tap36_{EN,JA}.md thanh dong troi huong
"""
import hashlib
import json
import os
import shutil
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
ROOT = 'D:/TEST/Gax/amber-eyes'
WORK = f'{ROOT}/.work'
BRAND = f'{ROOT}/assets/brand'
SA = f'{ROOT}/02_SAN_XUAT/Ho_So_Toi_Pham'


def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


# ---------------------------------------------------------------- 1. intro JA
src = f'{BRAND}/intro_kenh_JA_t35.mov'
dst = f'{BRAND}/intro_kenh_JA_t36.mov'
others = [f'{BRAND}/intro_kenh_JA_t{n}.mov' for n in (16, 17, 18, 24, 26, 28, 29, 33)]
h0 = md5(src)
same = all(md5(o) == h0 for o in others)
print(f'intro JA: t35 MD5={h0} · tat ca intro JA khac cung MD5: {same}')
assert same, 'intro JA khac nhau -> can xem lai'
if not os.path.exists(dst):
    shutil.copy2(src, dst)
    print('  -> da copy', dst, os.path.getsize(dst), 'bytes')
else:
    print('  -> da ton tai', dst, os.path.getsize(dst), 'bytes')

# ---------------------------------------------------------------- 2. so lieu
def stats(lang):
    suf = '' if lang == 'VI' else ('_' + lang)
    d = json.load(open(f'{WORK}/script_tap36{suf}.json', encoding='utf-8'))
    loi = [e for e in d if e.get('kind') == 'LOI']
    ns = sum(len(e['sentences']) for e in loi)
    # 1.07 -> N1, 4.04 -> N2 (theo n_element trong edition.py)
    nmap = {'1.07': 'N1', '4.04': 'N2'}
    roles = Counter()
    for e in loi:
        roles[nmap.get(e['id'], e.get('role'))] += len(e['sentences'])
    if lang == 'JA':
        wc = sum(len(s['text']) for e in loi for s in e['sentences'])
        wunit = 'ký tự'
    else:
        wc = sum(s['words'] for e in loi for s in e['sentences'])
        wunit = 'words'
    return dict(elements=len(d), loi=len(loi), sentences=ns, words=wc, wunit=wunit,
                roles=dict(sorted(roles.items())))


st = {l: stats(l) for l in ('VI', 'EN', 'JA')}
for l, s in st.items():
    print(f'{l}: {s["elements"]} element · {s["loi"]} lượt lời · {s["sentences"]} câu · {s["words"]} từ · roles={s["roles"]}')

bg = [f for f in os.listdir(f'{ROOT}/assets/bg') if f.startswith('t36_') and f.endswith('.png')]
print(f'ảnh nền t36: {len(bg)}')

# ---------------------------------------------------------------- 3. ke hoach
ACT_VI = {
    1: "Bóng ma trên đồi Tuscany & tiếng chuông báo động đầu tiên",
    2: "Chữ ký tâm lý đêm không trăng & thế giới ngầm rình mò",
    3: "Cuộc đấu trí tâm lý & sự sụp đổ của kẻ ái kỷ",
    4: "Những người bạn ăn nhẹ & cơ chế hối hận của kẻ đồng lõa",
    5: "Nỗi đau thế hệ & những bài học cảnh báo đỏ sinh tồn",
}
ACT_EN = {
    1: "The Phantom on the Tuscan Hills & the First Alarm",
    2: "The Moonless-Night Psychological Signature & the Voyeuristic Underworld",
    3: "The Psychological Duel & the Collapse of the Narcissist",
    4: "The Snack Buddies & the Remorse Mechanism of the Accomplice",
    5: "Generational Trauma & the Red Alert Survival Lessons",
}
ACT_JA = {
    1: "トスカーナの丘の亡霊と最初の警鐘",
    2: "新月の夜の心理的シグネチャーと覗き魔の暗部",
    3: "心理戦の法廷と自己愛の崩壊",
    4: "おやつ仲間たちと共犯者の後悔メカニズム",
    5: "世代を超えた傷痕とレッドアラートの生存則",
}

CHECK = """## B3. Technical checklist

- [x] Source script (markdown, canonical) — `{script}`
- [x] Sentence split (`parse_kichban.py`) — {sent} sentences / {elements} elements
- [x] Parity 1:1 with the Vietnamese master (same sentence codes) — verified
- [ ] TTS synthesis (`generate_higgs_prod_t36.py` / Higgs Audio v3) — **blocked: no Florence audio exists yet**
- [ ] Audio QC (`qc_pause_gate.py`, `qc_wave_gate.py`, LUFS) 
- [ ] Shot table (`map_shot_anh.py --shots 36 --lang {lang}`)
- [ ] Render (`build_video3.py --stills all`)
- [ ] Packaging (`package.py --mux`) + QC
"""

EN_MD = f"""# PRODUCTION PLAN EPISODE 36 · ENGLISH EDITION · "THE MONSTER OF FLORENCE" (PART B)

**Standard Applied:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Part A)
**Source script:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_EN/kichban_tap36_EN.md`
**Deliverables:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36_EN/xuat_ban/`

## B1. Episode Metadata

| Item | Value |
|---|---|
| **Episode title** | Episode 36: The Monster of Florence — The Tuscan Hills Nightmare & Behavioral Geographic Profiling |
| **Subject** | Eight double murders of courting couples in the hills around Florence, Italy, 1968–1985 |
| **Psychological focus (K10)** | Behavioral geographic profiling · the moonless-night signature · sexual inadequacy and hatred · the Guardoni voyeuristic underworld · the accomplice's remorse (Pentito) |
| **Script size (measured)** | {st['EN']['elements']} elements · {st['EN']['loi']} spoken turns · **{st['EN']['sentences']} sentences** · {st['EN']['words']} words |
| **Cast split (sentences)** | H {st['EN']['roles'].get('H',0)} · D {st['EN']['roles'].get('D',0)} · C {st['EN']['roles'].get('C',0)} · N1 {st['EN']['roles'].get('N1',0)} · N2 {st['EN']['roles'].get('N2',0)} |
| **Backgrounds** | {len(bg)} rendered stills `assets/bg/t36_*.png` (shot table `Bang_Shot_Anh_Tap36.md`, 157 shots) |
| **Estimated duration** | 24–30 min (measured from the master audio once generated) |
| **Censorship** | 100% YouTube Safe per Standard V9 — no graphic depiction of violence; focus on criminal psychology, behaviour and the legal outcome |

## B2. Five-act production plan

""" + "\n".join(f"* **Act {a} · {ACT_EN[a]}**" for a in (1, 2, 3, 4, 5)) + "\n\n" + CHECK.format(
    script='01_KICH_BAN/Ho_So_Toi_Pham/Tap36_EN/kichban_tap36_EN.md',
    sent=st['EN']['sentences'], elements=st['EN']['elements'], lang='en')

JA_MD = f"""# PRODUCTION PLAN EPISODE 36 · JAPANESE EDITION · 「フィレンツェの怪物事件」（パートB）

**適用基準:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md`（Part A）
**原台本:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_JA/kichban_tap36_JA.md`
**成果物:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36_JA/xuat_ban/`

## B1. 作品情報

| 項目 | 内容 |
|---|---|
| **エピソード名** | 第36話：フィレンツェの怪物事件 — トスカーナの丘の悪夢と行動地理的プロファイリング |
| **題材** | 1968〜1985年、フィレンツェ近郊の丘で起きた8件のカップル殺人事件 |
| **心理の焦点（K10）** | 行動地理的プロファイリング · 新月の夜の署名 · 性的コンプレックスと憎悪 · グアルドーニの覗き魔暗部 · 共犯者の後悔（ペンティート） |
| **台本規模（実測）** | {st['JA']['elements']}要素 · {st['JA']['loi']}発話ターン · **{st['JA']['sentences']}文** · {st['JA']['words']}字（文字数） |
| **配役（文数）** | ホスト {st['JA']['roles'].get('H',0)} · 捜査官 {st['JA']['roles'].get('D',0)} · 心理学者 {st['JA']['roles'].get('C',0)} · N1 {st['JA']['roles'].get('N1',0)} · N2 {st['JA']['roles'].get('N2',0)} |
| **背景画像** | {len(bg)}枚 `assets/bg/t36_*.png`（ショット表 `Bang_Shot_Anh_Tap36.md`、157ショット） |
| **尺** | 24〜30分（マスター生成後に実測） |
| **検閲** | 基準V9による100% YouTube Safe — 残虐描写を避け、犯罪心理・行動と法的結果に焦点 |

## B2. 5幕構成

""" + "\n".join(f"* **第{a}幕 · {ACT_JA[a]}**" for a in (1, 2, 3, 4, 5)) + "\n\n" + CHECK.format(
    script='01_KICH_BAN/Ho_So_Toi_Pham/Tap36_JA/kichban_tap36_JA.md',
    sent=st['JA']['sentences'], elements=st['JA']['elements'], lang='ja')

OUTS = [
    (f'{SA}/Tap36_EN/KeHoach_Video_Tap36_EN.md', EN_MD),
    (f'{SA}/Tap36_JA/KeHoach_Video_Tap36_JA.md', JA_MD),
]
for path, content in OUTS:
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print('wrote', path, os.path.getsize(path), 'bytes')

# ghi deo stub Production_Plan_* thanh dong troi (khong xoa file)
for lang, canon in (('EN', 'KeHoach_Video_Tap36_EN.md'), ('JA', 'KeHoach_Video_Tap36_JA.md')):
    stub = f'{SA}/Tap36_{lang}/Production_Plan_Tap36_{lang}.md'
    if not os.path.exists(stub):
        continue
    bak = f'{WORK}/_cu/t36_plan_stub_{lang}.md'
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    if not os.path.exists(bak):
        shutil.copy2(stub, bak)
    with open(stub, 'w', encoding='utf-8', newline='\n') as f:
        f.write(f"> File này đã lỗi thời (ghi \"EPISODE 41\" còn khi tập này là 36).\n"
                f"> Kế hoạch chính thức: [`{canon}`](./{canon}).\n")
    print('stub ->', stub, '| backup', bak)
