# -*- coding: utf-8 -*-
"""Sinh lai kich ban EN / JA Tap 36 tu JSON (giu nguyen phan brief dau file).

Nguon: .work/script_tap36_EN.json / .work/script_tap36_JA.json (237 cau, khop 1:1 voi VI).
Phan dau (PRODUCTION BRIEF) lay nguyen tu file .md hien co; chi sua cac so dem
(sentence count, so cau cua N2) va so hieu tap (41 -> 36).
Phan than sinh lai tu JSON: ## ACT N / ## 第N幕 + [BGM]/[SFX] + **ROLE** *(direction)*:

--check : chi do + doi chieu round-trip (parse lai .md moi va so voi JSON), khong ghi file.
"""
import datetime
import json
import os
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')

ROOT = 'D:/TEST/Gax/amber-eyes'
WORK = f'{ROOT}/.work'
KB = f'{ROOT}/01_KICH_BAN/Ho_So_Toi_Pham'

ROLE = {
 'EN': {'H': 'HOST', 'D': 'INVESTIGATOR', 'C': 'PSYCHOLOGIST', 'N': 'ORDINARY PERSON'},
 'JA': {'H': 'ホスト', 'D': '捜査官', 'C': '心理学者', 'N': '一般人'},
}

# (mo hinh, tap thay the) trong phan brief
REPL = {
 'EN': [
   (r'Episode 41: The Monster of Florence', 'Episode 36: The Monster of Florence'),
   (r'~201 sentences across 5 acts', '~237 sentences across 5 acts'),
   (r'N2 \(Act 4, 9 sentences', 'N2 (Act 4, 11 sentences'),
 ],
 'JA': [
   (r'第41話：トスカーナの丘の悪夢', '第36話：トスカーナの丘の悪夢'),
   (r'全5幕構成・201文', '全5幕構成・237文'),
   (r'N2（第4幕、9文', 'N2（第4幕、11文'),
 ],
}

PATHS = {
 'EN': (f'{KB}/Tap36_EN/kichban_tap36_EN.md', f'{WORK}/script_tap36_EN.json'),
 'JA': (f'{KB}/Tap36_JA/kichban_tap36_JA.md', f'{WORK}/script_tap36_JA.json'),
}

ACT_RE = re.compile(r'^## (?:ACT|HỒI|ACT|第)\s*(\d)')


def split_head(lines):
    """Tach phan dau (truoc heading hoi dau tien) va map act -> heading day du."""
    for i, l in enumerate(lines):
        if ACT_RE.match(l.strip()):
            return lines[:i], i
    raise SystemExit('khong tim thay heading hoi')


def build(lang):
    md_path, json_path = PATHS[lang]
    lines = open(md_path, encoding='utf-8').read().splitlines()
    header, _ = split_head(lines)
    # map act -> heading
    act_head = {}
    for l in lines:
        m = ACT_RE.match(l.strip())
        if m:
            act_head[int(m.group(1))] = l.strip()

    data = json.load(open(json_path, encoding='utf-8'))
    out = list(header)
    # sua cac so dem trong brief
    for pat, rep in REPL[lang]:
        for i, l in enumerate(out):
            if re.search(pat, l):
                out[i] = re.sub(pat, rep, l)

    cur = None
    for el in data:
        act = el.get('act')
        if act != cur:
            cur = act
            out.append(act_head[act])
            out.append('')
        kind = el.get('kind')
        if kind in ('BGM', 'SFX'):
            out.append(f'**[{kind}]:** {el.get("desc", "").strip()}')
            out.append('')
        elif kind == 'LOI':
            role = ROLE[lang].get(el.get('role', 'H'), el.get('role', 'H'))
            d = (el.get('direction') or '').strip()
            out.append(f'**{role}** *({d})*:')
            for s in el.get('sentences') or []:
                out.append(s['text'].strip())
            out.append('')
    # bo dong trong thua o cuoi
    while out and out[-1] == '':
        out.pop()
    return '\n'.join(out) + '\n', data


def check_roundtrip(md_text, data, lang):
    """Parse lai md moi bang parse_kichban.py va doi chieu voi JSON nguon."""
    sys.path.insert(0, WORK)
    import parse_kichban as PK
    els = PK.parse_lines(md_text.splitlines())
    errs = []
    if len(els) != len(data):
        errs.append(f'so element: md={len(els)} json={len(data)}')
    for a, b in zip(els, data):
        if a['id'] != b['id']:
            errs.append(f"id: md={a['id']} json={b['id']}")
            continue
        if a.get('kind') != b.get('kind'):
            errs.append(f"{a['id']} kind {a.get('kind')} != {b.get('kind')}")
        if a.get('kind') == 'LOI':
            sa = a.get('sentences') or []
            sb = b.get('sentences') or []
            if len(sa) != len(sb):
                errs.append(f"{a['id']} so cau: md={len(sa)} json={len(sb)}")
                continue
            for x, y in zip(sa, sb):
                if x['text'].strip() != y['text'].strip():
                    errs.append(f"{a['id']} text: md={x['text'][:60]!r} json={y['text'][:60]!r}")
                if x['words'] != y['words']:
                    errs.append(f"{a['id']} words: md={x['words']} json={y['words']}")
        else:
            if (a.get('desc') or '').strip() != (b.get('desc') or '').strip():
                errs.append(f"{a['id']} desc lech")
    return errs


def main():
    check_only = '--check' in sys.argv
    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    bdir = f'{WORK}/_cu/t36_kichban_{ts}'
    os.makedirs(bdir, exist_ok=True)
    for lang, (md_path, _) in PATHS.items():
        shutil.copy2(md_path, os.path.join(bdir, os.path.basename(md_path)))
    print('backup ->', bdir)
    for lang in ('EN', 'JA'):
        md, data = build(lang)
        n_sent = sum(len(e.get('sentences') or []) for e in data)
        errs = check_roundtrip(md, data, lang)
        print(f'--- {lang}: {len(data)} element · {n_sent} cau · md {len(md)} chars · roundtrip {"OK" if not errs else "LOI"}')
        for e in errs[:20]:
            print('    !', e)
        if errs:
            continue
        if check_only:
            continue
        path = PATHS[lang][0]
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(md)
        print('   wrote', path, os.path.getsize(path), 'bytes')


if __name__ == '__main__':
    main()
