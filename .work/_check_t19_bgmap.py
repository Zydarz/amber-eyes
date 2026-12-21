import json, sys
sys.stdout.reconfigure(encoding='utf-8')
spec = json.load(open(r'02_SAN_XUAT/TIKTOK/Tap19/SPEC_AUDIO_CLIP_TAP19.json', encoding='utf-8-sig'))
want = []
for cid in sorted(spec['clips']):
    for l in spec['clips'][cid]['lines']:
        tk = 'tk19_' + l['bg'][3:] if l['bg'].startswith('t19_') else l['bg']
        if tk not in want:
            want.append(tk)
print('spec unique tk19 bg:', len(want))
jobs = {}
for fn in [r'.work/bg_jobs_tap19.json', r'.work/bg_jobs_tap19_new61.json']:
    d = json.load(open(fn, encoding='utf-8'))
    for it in d:
        name = it['name']
        tk = 'tk19_' + name[3:] if name.startswith('t19_') else name
        jobs[tk] = (fn, it.get('prompt', ''), it.get('desc', ''))
missing = [w for w in want if w not in jobs or not jobs[w][1]]
print('missing prompt:', missing)
for w in want:
    src, pr, de = jobs.get(w, ('', '', ''))
    print(w, '|', src.split('/')[-1], '| prompt_len', len(pr), '|', (pr[:110] if pr else de[:110]))
