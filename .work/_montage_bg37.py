import subprocess, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
files = sorted(glob.glob('assets/bg/t37_*.png'))
labels = [f.split('t37_')[-1][:-4] for f in files]
print('total bg:', len(labels))
CH = 32
for ci in range(0, len(labels), CH):
    chunk = labels[ci:ci + CH]
    out = f'ep37_bg_c{ci // CH + 1}'
    r = subprocess.run([sys.executable, '.work/qc_montage.py', '--ep', '37', '--kind', 'bg',
                        '--cols', '4', '--cell', '512', '--only', ','.join(chunk), '--out', out],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip()[-300:])
