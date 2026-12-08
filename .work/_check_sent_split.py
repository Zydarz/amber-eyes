# -*- coding: utf-8 -*-
"""Kiem tra moi cau EN/JA co bi parse_kichban.py tach thanh >1 cau khong.

EN/VN: regex  (?:(?<=[.?!…])|(?<=[.?!…]”))\\s+(?=[A-ZÀ-ỸĐ가-힣“(])
JA:   moi  。！？… + nhay ")" la het cau
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
WORK = 'D:/TEST/Gax/amber-eyes/.work'

LATIN_SPLIT = r'(?:(?<=[.?!…])|(?<=[.?!…]”))\s+(?=[A-ZÀ-ỸĐ가-힣“(])'
JA_END = re.compile(r'[。！？…][」』”"）)\]]*')


def split_en(t):
    return re.split(LATIN_SPLIT, t)


def split_ja(t):
    parts, last = [], 0
    for m in JA_END.finditer(t):
        parts.append(t[last:m.end()])
        last = m.end()
    tail = t[last:].strip()
    if tail:
        parts.append(tail)
    return parts


for lang in ('EN', 'JA'):
    d = json.load(open(f'{WORK}/script_tap36_{lang}.json', encoding='utf-8'))
    fn = split_ja if lang == 'JA' else split_en
    bad = 0
    for el in d:
        for s in el.get('sentences') or []:
            parts = [p for p in fn(s['text']) if p.strip()]
            if len(parts) != 1:
                bad += 1
                print(f"[{lang}] {s['id']} -> {len(parts)} cau")
                for p in parts:
                    print('    ', p[:110])
    print(f'{lang}: {bad} cau bi tach sai')
