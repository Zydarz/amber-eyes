import json, sys, re
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(r'D:/TEST/Gax/amber-eyes/.work/script_tap35_JA.json', encoding='utf-8'))
for el in d:
    if el.get('kind') in ('BGM', 'SFX'):
        continue
    txt = el.get('text') or ' '.join(el.get('sentences') or [])
    # lay cac cum katakana la ten rieng
    names = re.findall(r'[ァ-ヴー]{2,}(?:[・\s][ァ-ヴー]{2,})*', txt)
    names = [n for n in names if len(n) >= 2]
    print(el['id'], '|', el.get('role'), '|', ' / '.join(sorted(set(names))[:8]))
print('=' * 60)
print('--- element 1.02 full ---')
print(d[1].get('text', '')[:1200])
print('--- element 5.xx sample ---')
for el in d:
    if el['id'].startswith('5.'):
        print(el['id'], el.get('kind'), (el.get('text') or '')[:300])
        break
