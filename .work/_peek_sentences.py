import json, sys
sys.stdout.reconfigure(encoding='utf-8')
for lang in ('EN', 'JA'):
    d = json.load(open(f'D:/TEST/Gax/amber-eyes/.work/script_tap35_{lang}.json', encoding='utf-8'))
    print('=' * 60, lang)
    for el in d[:4]:
        s = el.get('sentences')
        print(el['id'], el.get('kind'), 'keys=', list(el.keys()))
        if s is not None:
            print('   sentences type', type(s).__name__, 'len', len(s))
            print('   sample:', json.dumps(s[0], ensure_ascii=False)[:300])
            print('   sample1:', json.dumps(s[1], ensure_ascii=False)[:300] if len(s) > 1 else '')
        break
    # dem phan bo
    from collections import Counter
    c = Counter()
    for el in d:
        s = el.get('sentences')
        c['sent_dict' if isinstance(s, list) and s and isinstance(s[0], dict) else
          ('sent_none' if s is None else type(s).__name__)] += 1
    print('  distribution:', dict(c))
    # vi du element co sentences
    for el in d:
        s = el.get('sentences')
        if isinstance(s, list) and s and isinstance(s[0], dict):
            print('  EXAMPLE element', el['id'])
            print(json.dumps(s[0], ensure_ascii=False, indent=1)[:600])
            break
