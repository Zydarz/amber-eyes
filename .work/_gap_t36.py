# -*- coding: utf-8 -*-
"""Do gap cau EN/JA so voi VI cho Tap 36 (Florence).

In ra: tung element co lenh lech, kem VI text de dich bo sung.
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
    d = {}
    for el in data:
        eid = el.get('id') or el.get('element')
        d[eid] = el
    return d


vi = index(load('script_tap36.json'))
en = index(load('script_tap36_EN.json'))
ja = index(load('script_tap36_JA.json'))

print('=== ELEMENT ID / COUNT  (VI | EN | JA) ===')
allids = []
for eid in vi:
    if eid not in allids:
        allids.append(eid)
for eid in en:
    if eid not in allids:
        allids.append(eid)
for eid in ja:
    if eid not in allids:
        allids.append(eid)


def k(eid):
    try:
        return (int(eid.split('.')[0]), int(eid.split('.')[1]))
    except Exception:
        return (0, 0)


allids.sort(key=k)
for eid in allids:
    v = len(sents(vi[eid])) if eid in vi else -1
    e = len(sents(en[eid])) if eid in en else -1
    j = len(sents(ja[eid])) if eid in ja else -1
    flag = '' if (v == e == j) else '   <<<< LECH'
    kind = (vi.get(eid) or en.get(eid) or ja.get(eid)).get('kind', '')
    role = (vi.get(eid) or en.get(eid) or ja.get(eid)).get('role', '')
    print(f'{eid:8s} {kind:5s} {role:3s} VI={v:3d} EN={e:3d} JA={j:3d}{flag}')

print()
print('=== THIẾU (VI co, EN/ JA thieu) ===')
for eid in allids:
    if eid not in vi:
        continue
    vs = sents(vi[eid])
    if not vs:
        continue
    for lang, idx in (('EN', en), ('JA', ja)):
        el = idx.get(eid)
        if el is None:
            print(f'[{eid}] {lang}: THIEU HANG element')
            continue
        ls = sents(el)
        if len(ls) < len(vs):
            print(f'[{eid}] {lang}: VI={len(vs)} {lang}={len(ls)}  => THIEU {len(vs)-len(ls)}')
            for i in range(len(ls), len(vs)):
                print(f'    VI#{i+1}: {vs[i]}')
            for i in range(len(ls)):
                print(f'    {lang}#{i+1}: {ls[i]}')
        elif len(ls) > len(vs):
            print(f'[!] [{eid}] {lang}: THUA {len(ls)-len(vs)} cau')
            for i in range(len(vs), len(ls)):
                print(f'    {lang}#{i+1}: {ls[i]}')
