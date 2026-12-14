import subprocess, sys, glob
sys.stdout.reconfigure(encoding='utf-8')

def chunks(lang, dirn, sizes):
    files = sorted(glob.glob(dirn))
    ids = [f.split('shot_')[-1][:-4] for f in files]
    print(lang, 'stills:', len(ids))
    pos = 0
    for ci, sz in enumerate(sizes, 1):
        chunk = ids[pos:pos + sz]
        pos += sz
        out = f'ep37_stills_{lang}_c{ci}'
        r = subprocess.run([sys.executable, '.work/qc_montage.py', '--ep', '37', '--kind', 'stills',
                            '--lang', lang, '--cols', '4', '--cell', '512',
                            '--only', ','.join(chunk), '--out', out],
                           capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip()[-300:])

chunks('vi', '.work/video3_t37/stills/shot_*.png', [48, 48, 48, 22])
chunks('en', '.work/video3_EN_t37/stills/shot_*.png', [48])
chunks('ja', '.work/video3_JA_t37/stills/shot_*.png', [48])
