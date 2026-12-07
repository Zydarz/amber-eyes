import io, re, json

def norm(s):
    s = s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2018', "'").replace('\u2019', "'")
    return re.sub(r'\s+', ' ', s).strip().lower()

# 1) bg coverage per language from SPEC json (authoritative) + plan md
for lang, folder in [('VI', 'Tap10'), ('EN', 'Tap10_EN'), ('JA', 'Tap10_JA')]:
    spec = json.load(io.open(f'02_SAN_XUAT/TIKTOK/{folder}/SPEC_AUDIO_CLIP_TAP10.json', encoding='utf-8'))
    bgs = []
    nlines = 0
    for cid, clip in spec['clips'].items():
        for ln in clip['lines']:
            nlines += 1
            bgs.append(ln['bg'])
    uniq = sorted(set(bgs))
    print(f'{lang}: {len(spec["clips"])} clips, {nlines} lines, {len(uniq)} distinct bg')
    if lang == 'VI':
        vi = set(uniq)
    else:
        print('   diff vs VI:', sorted(set(uniq) ^ vi) or 'NONE')

# 2) which files exist
import glob, os
files = {os.path.basename(f)[:-4] for f in glob.glob('assets/bg/tk10_*.png')}
need = {'t10_' + b for b in vi}
print('\nneeded bg (from spec):', len(need))
missing = sorted(x for x in need if x.replace('t10_', 'tk10_') not in files)
print('missing files:', missing or 'NONE')
extra = sorted(files - {x.replace('t10_', 'tk10_') for x in need})
print('extra files:', extra or 'NONE')
