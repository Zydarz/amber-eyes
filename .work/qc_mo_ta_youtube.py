# -*- coding: utf-8 -*-
"""Do tieu de / mo ta / tag YouTube theo mau Tap 50.
python .work/qc_mo_ta_youtube.py 52 53 ...   (exit 1 = TRUOT)"""
import pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
R = pathlib.Path(__file__).resolve().parent.parent / '02_SAN_XUAT' / 'Ho_So_Toi_Pham'
SEC = {'VI': ['🔎 TRONG TẬP NÀY', '🧠 10 CHỈ DẤU TÂM LÝ & HÀNH VI', '⏱ MỐC CHƯƠNG', '💬', '⚖️', '⚠️ LƯU Ý', '📚 NGUỒN THAM KHẢO'],
       'EN': ['🔎 IN THIS EPISODE', '🧠 10 PSYCHOLOGICAL & BEHAVIORAL MARKERS', '⏱ CHAPTERS', '💬', '⚖️', '⚠️ PLEASE NOTE', '📚 SOURCES'],
       'JA': ['🔎 今回の見どころ', '🧠 10の心理・行動指標', '⏱ チャプター', '💬', '⚖️', '⚠️ ご注意', '📚 参考資料']}
PRE = {'VI': 'Tập %s: ', 'EN': 'Ep %s: ', 'JA': '第%s回：'}
FILES = {'VI': 'Tap%s/mo_ta.txt', 'EN': 'Tap%s_EN/description_EN.txt', 'JA': 'Tap%s_JA/description_JA.txt'}
VI_ONLY = {'54', '60', '64', '68'}          # chua co ban dich EN/JA
bad = 0
for ep in sys.argv[1:]:
    langs = ['VI'] if ep in VI_ONLY else ['VI', 'EN', 'JA']
    tagf = R / f'Tap{ep}' / 'tag_youtube_3ngonngu.txt'
    tags = dict(re.findall(r'\[(VI|EN|JA)\]\s*\n([^\n]+)', tagf.read_text(encoding='utf-8'))) if tagf.exists() else {}
    for L in langs:
        e = []; p = R / (FILES[L] % ep)
        if not p.exists(): print(ep, L, 'TRUOT: thieu file'); bad += 1; continue
        t = p.read_text(encoding='utf-8').rstrip('\n'); ti = t.split('\n')[0]
        nb = len(t.encode('utf-8'))
        if len(ti) > 100: e.append('tieu de dai')
        if not ti.startswith(PRE[L] % ep) or not ti.endswith(' | Amber eyes'): e.append('tieu de sai mau')
        if nb > 5000: e.append('mo ta > 5000 byte')
        if '<' in t or '>' in t: e.append('co < >')
        pos = [t.find(s) for s in SEC[L]]
        if -1 in pos or pos != sorted(pos): e.append('thieu/sai thu tu muc: ' + str([s for s, q in zip(SEC[L], pos) if q < 0]))
        blk = t[pos[1]:pos[2]]
        if [int(x) for x in re.findall(r'^(\d+)\. ', blk, re.M)] != list(range(1, 11)): e.append('khong du 10 chi dau')
        if len(re.findall(r'^(?:[\d:]{5,8}|--:--) (?!00)', t[pos[2]:pos[3]], re.M)) != 6: e.append('khong du Intro + 5 hoi')
        if not re.search(r'https?://', t[pos[-1]:]): e.append('khong co link nguon')
        if not t.split('\n')[-1].startswith('#AmberEyes'): e.append('thieu dong hashtag')
        tg = [x.strip() for x in tags.get(L, '').split(',') if x.strip()]
        n = sum(len(x) + (2 if ' ' in x else 0) for x in tg) + max(0, len(tg) - 1)
        if not tg or n > 500: e.append('tag thieu hoac > 500')
        if len(tg) != len({x.lower() for x in tg}): e.append('tag trung')
        w = ' (chua co moc chuong)' if '--:--' in t else ''
        print(ep, L, f'tieu de {len(ti)} | mo ta {len(t)} ky tu / {nb} byte | tag {len(tg)} = {n}', 'TRUOT: ' + '; '.join(e) if e else 'DAT' + w)
        bad += bool(e)
sys.exit(1 if bad else 0)
