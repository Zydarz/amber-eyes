# -*- coding: utf-8 -*-
"""So sanh payload Higgs tap 08 (mau gan nhat) voi tap 36 de biet convention chap nhan."""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
W = 'D:/TEST/Gax/amber-eyes/.work/kaggle_higgs'
DIGIT = re.compile(r'\d')
PAREN = re.compile(r'[（(][^（()）]*[)）]')
DOTS = re.compile(r'\.\.\.|…')

for f in ('higgs_payload_EN_t08.json', 'higgs_payload_JA_t08.json',
          'higgs_payload_t08.json', 'higgs_payload_EN_t36.json'):
    p = f'{W}/{f}'
    try:
        d = json.load(open(p, encoding='utf-8'))
    except Exception as e:
        print(f, 'ERR', e)
        continue
    its = d['items']
    n_d = sum(1 for i in its if DIGIT.search(i['text_plain']))
    n_p = sum(1 for i in its if PAREN.search(i['text_plain']))
    n_e = sum(1 for i in its if DOTS.search(i['text_plain']))
    print('%-28s %3d cau · so %2d · ngoac %2d · dots %2d' % (f, len(its), n_d, n_p, n_e))
    ex = [i['text_plain'][:70] for i in its if DOTS.search(i['text_plain'])][:2]
    for e in ex:
        print('      dots ex:', e)
