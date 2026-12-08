import json, io, sys, re
sys.stdout.reconfigure(encoding='utf-8')

for lang in ('EN', 'JA'):
    p = f'D:/TEST/Gax/amber-eyes/.work/script_tap35_{lang}.json'
    d = json.load(open(p, encoding='utf-8'))
    print('=' * 70)
    print(lang, 'type=', type(d).__name__)
    if isinstance(d, dict):
        print('top keys:', list(d.keys())[:30])
        for k, v in list(d.items())[:6]:
            if isinstance(v, list):
                print(f'  {k}: list[{len(v)}] sample={json.dumps(v[0], ensure_ascii=False)[:400]}')
            elif isinstance(v, dict):
                print(f'  {k}: dict keys={list(v.keys())[:20]}')
            else:
                print(f'  {k}: {str(v)[:200]}')
    elif isinstance(d, list):
        print('len=', len(d))
        print('sample0:', json.dumps(d[0], ensure_ascii=False)[:600])
        print('sample1:', json.dumps(d[1], ensure_ascii=False)[:600])
        # unique keys
        keys = set()
        for x in d:
            if isinstance(x, dict):
                keys |= set(x.keys())
        print('union keys:', sorted(keys))

# VI md structure
md = open('D:/TEST/Gax/amber-eyes/01_KICH_BAN/Ho_So_Toi_Pham/Tap35/kichban_tap35_22112026.md', encoding='utf-8').read()
print('=' * 70)
print('VI md len', len(md))
heads = [l for l in md.splitlines() if l.startswith('#')]
for h in heads[:40]:
    print(' ', h[:120])
print('... total headings', len(heads))
