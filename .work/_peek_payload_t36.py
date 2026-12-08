# -*- coding: utf-8 -*-
"""Xem mau payload Higgs Tap 36 (VI/EN/JA)."""
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
W = 'D:/TEST/Gax/amber-eyes/.work/kaggle_higgs'
for tag, f in (('VI', 'higgs_payload_t36.json'),
               ('EN', 'higgs_payload_EN_t36.json'),
               ('JA', 'higgs_payload_JA_t36.json')):
    d = json.load(open(f'{W}/{f}', encoding='utf-8'))
    print('==', tag, 'ep', d['episode'], d['lang'], len(d['items']), 'items')
    for i in (0, 1, 60, 120, 200):
        it = d['items'][i]
        print('   %-10s role=%-3s emo=%-9s spd=%-5s | %s' % (
            it['id'], it['role'], it['emotion'], it['speed'], it['text_plain'][:120]))
    print()
