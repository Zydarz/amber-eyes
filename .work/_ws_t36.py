# -*- coding: utf-8 -*-
"""Worksheet doi chieu VI / EN / JA theo tung element cho Tap 36 (chi element lech).

Ghi ra .work/_ws_t36_{EN,JA}.txt de doc canh nhau va dich.
"""
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

WORK = 'D:/TEST/Gax/amber-eyes/.work'


def load(p):
    return json.load(open(f'{WORK}/{p}', encoding='utf-8'))


def sents(el):
    s = el.get('sentences') or []
    out = []
    for x in s:
        out.append(x['text'].strip() if isinstance(x, dict) else str(x).strip())
    return [t for t in out if t]


def index(data):
    return {el.get('id'): el for el in data}


vi = index(load('script_tap36.json'))
en = index(load('script_tap36_EN.json'))
ja = index(load('script_tap36_JA.json'))

AFFECTED = ['1.06', '1.08', '2.02', '2.04', '2.07', '3.02', '3.04', '3.05',
            '4.02', '4.04', '4.05', '4.06', '5.02', '5.03', '5.04']


def k(eid):
    return (int(eid.split('.')[0]), int(eid.split('.')[1]))


for lang, idx in (('EN', en), ('JA', ja)):
    lines = []
    for eid in sorted(AFFECTED, key=k):
        if eid not in vi:
            continue
        vs = sents(vi[eid])
        el = idx.get(eid)
        ls = sents(el) if el else []
        if len(vs) == len(ls):
            continue
        lines.append('=' * 100)
        lines.append(f'### {eid}   VI={len(vs)} {lang}={len(ls)}   vai={vi[eid].get("role")}  '
                     f'huong={vi[eid].get("direction", "")}')
        lines.append(f'--- VI ---')
        for i, t in enumerate(vs):
            lines.append(f'VI#{i+1}: {t}')
        lines.append(f'--- {lang} ---')
        for i, t in enumerate(ls):
            lines.append(f'{lang}#{i+1}: {t}')
        lines.append('')
    path = f'{WORK}/_ws_t36_{lang}.txt'
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))
    print(f'{lang}: wrote {path} ({len(lines)} lines)')
