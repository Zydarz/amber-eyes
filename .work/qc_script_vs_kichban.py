#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng: .work/script_tapNN{,_EN,_JA}.json PHẢI khớp kịch bản hiện tại của đúng tập (H27, 14/12/2026).
Tìm kịch bản (mọi tập) trùng nhiều câu nhất với mỗi script json; báo nếu không phải đúng tập
hoặc nếu số câu / nội dung lệch. usage: python3 .work/qc_script_vs_kichban.py [từ_tập=30]  (exit 1 nếu lệch)"""
import sys, glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import parse_kichban as P
K = os.path.join(HERE, '..', '01_KICH_BAN', 'Ho_So_Toi_Pham') + os.sep
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 30
def sents(els): return [s['text'] for e in els for s in e.get('sentences', [])]
idx = {}
for d in sorted(glob.glob(K + 'Tap[0-9][0-9]*')):
    mds = [f for f in glob.glob(d + '/kichban_tap*.md') if not re.search('_cu|backup', f)]
    if mds:
        try: idx[os.path.basename(d)] = sents(P.parse_file(mds[0]))
        except Exception: pass
bad = 0
for j in sorted(glob.glob(os.path.join(HERE, 'script_tap*.json'))):
    m = re.match(r'.*script_tap(\d+)(_[A-Z]{2})?\.json', j)
    if not m or int(m[1]) < lo: continue
    a = sents(json.load(open(j, encoding='utf-8')))
    exp = f'Tap{m[1]}{m[2] or ""}'
    if not a or exp not in idx: continue
    sa = set(a); sc = {k: len(sa & set(v)) / len(sa) for k, v in idx.items()}
    best = max(sc, key=sc.get)
    if best != exp and sc[best] > sc[exp]:
        print(f'TRƯỢT {os.path.basename(j)}: nội dung là {best} ({sc[best]:.0%}), không phải {exp} ({sc[exp]:.0%})'); bad += 1
    elif a != idx[exp]:
        print(f'LỆCH  {os.path.basename(j)}: json {len(a)} câu ≠ kịch bản {len(idx[exp])} câu — parse lại'); bad += 1
print('ĐẠT' if not bad else f'{bad} lỗi'); sys.exit(1 if bad else 0)
