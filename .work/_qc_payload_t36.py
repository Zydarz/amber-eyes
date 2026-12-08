# -*- coding: utf-8 -*-
"""Cổng P1a: payload Higgs phải sạch — 0 chữ số, 0 ngoặc ngoại ngữ, 0 '...'.

Tiêu chuẩn QUY_TAC_AUDIO_HIGGS.md §7 P1a.
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
W = 'D:/TEST/Gax/amber-eyes/.work/kaggle_higgs'
CJK = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
DIGIT = re.compile(r'\d')
PAREN = re.compile(r'[（(][^（()）]*[)）]')
DOTS = re.compile(r'\.\.\.|…')

for tag, f in (('VI', 'higgs_payload_t36.json'),
               ('EN', 'higgs_payload_EN_t36.json'),
               ('JA', 'higgs_payload_JA_t36.json')):
    d = json.load(open(f'{W}/{f}', encoding='utf-8'))
    items = d['items']
    bad_digit, bad_paren, bad_dots, bad_cjk, bad_empty = [], [], [], [], []
    for it in items:
        t = it['text_plain']
        if DIGIT.search(t):
            bad_digit.append((it['id'], t[:70]))
        if PAREN.search(t):
            bad_paren.append((it['id'], t[:70]))
        if DOTS.search(t):
            bad_dots.append((it['id'], t[:70]))
        if tag != 'JA' and CJK.search(t):
            bad_cjk.append((it['id'], t[:70]))
        if not t.strip():
            bad_empty.append(it['id'])
    print('== %s: %d câu' % (tag, len(items)))
    print('   chữ số      :', len(bad_digit), bad_digit[:3])
    print('   ngoặc ngoại ngữ:', len(bad_paren), bad_paren[:3])
    print("   '...'       :", len(bad_dots), bad_dots[:3])
    print('   CJK (nếu kỳ vọng không):', len(bad_cjk), bad_cjk[:3])
    print('   rỗng        :', len(bad_empty), bad_empty[:3])
    ids = [i['id'] for i in items]
    print('   id trùng lặp :', len(ids) - len(set(ids)))
    roles = sorted({i['role'] for i in items})
    print('   vai trong payload:', roles)
    emos = sorted({i['emotion'] for i in items})
    print('   emotion:', emos)
