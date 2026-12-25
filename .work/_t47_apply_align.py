# -*- coding: utf-8 -*-
"""Áp mốc ASR (_t47_align_<lang>.json) vào timeline_s_[EN|JA]_t47.json: chỉ sửa câu lệch > THR s (L5: sao lưu trước)."""
import json, shutil, sys
from pathlib import Path
W = Path(__file__).resolve().parent
lg = sys.argv[1]; THR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.45
tf = {'en': 'timeline_s_EN_t47.json', 'ja': 'timeline_s_JA_t47.json'}[lg]
bk = W/'_cu'/'t47_timeline_20261221'; bk.mkdir(parents=True, exist_ok=True)
if not (bk/tf).exists(): shutil.copy2(W/tf, bk/tf)
d = json.load(open(W/tf, encoding='utf-8')); al = json.load(open(W/f'_t47_align_{lg}.json', encoding='utf-8'))
it = d['items']; ch = 0
new = [(x['start'], x['end']) for x in it]
for i, x in enumerate(it):
    a = al.get(x['id'])
    if a and abs(a['start']-x['start']) > THR:
        new[i] = (a['start'], max(a['end']+0.25, a['start']+0.5)); ch += 1
for i, x in enumerate(it):
    s, e = new[i]
    nxt = new[i+1][0] if i+1 < len(it) else 1e9
    e = min(e, nxt-0.05)
    if i and s < new[i-1][1] - 0.05: s = new[i-1][1] + 0.0
    x['start'], x['end'] = round(s, 3), round(max(e, s+0.3), 3)
assert all(b['start'] >= a['end']-0.011 for a, b in zip(it, it[1:])), 'chồng mốc'
# acts/markers: dựng lại theo item mới
first = {}; last = {}
for x in it: first.setdefault(x['act'], x); last[x['act']] = x
for m in d['markers']:
    if m['type'] == 'ACT':
        a = m['act']; m['end'] = first[a]['start']; m['start'] = round(max(last[a-1]['end'], first[a]['start']-2.0), 3)
    elif m['type'] in ('BGM', 'SFX'):
        e0 = next((x for x in it if x['element'] > m['id'] and tuple(map(int, x['element'].split('.'))) > tuple(map(int, m['id'].split('.')))), None)
        if e0: m['at'] = e0['start']
d['acts'] = {str(a): [first[a]['start'], (next(m['start'] for m in d['markers'] if m['type'] == 'ACT' and m['act'] == a+1) if a < 5 else round(last[5]['end']+0.6, 3))] for a in sorted(first)}
json.dump(d, open(W/tf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(lg, 'đã sửa', ch, 'câu · total', d['total'], '· đuôi', round(d['total']-it[-1]['end'], 2), '· acts', d['acts'])
