"""QC mp4 thanh pham Tap 55. Dung: python _t55_qc_final.py vi|en|ja nhe|am|decN"""
import sys, json, subprocess as sp, re, os
from PIL import Image
L = sys.argv[1]; MODE = sys.argv[2]
S = {'vi': '', 'en': '_EN', 'ja': '_JA'}[L]
D = f'../02_SAN_XUAT/Ho_So_Toi_Pham/Tap55{S}/xuat_ban'; M = f'{D}/Tap55{S}_master.mp4'
T = json.load(open(f'timeline_s{S}_t55.json', encoding='utf-8')); tot = T['total']

def run(*a):
    r = sp.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout + r.stderr

def dur(f, s):
    return float(run('ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'csv=p=0', f).strip().strip(',') or 'nan')

N = 8
def dec(i):
    return run('ffmpeg', '-v', 'error', '-threads', '2', '-ss', str(tot / N * i), '-t', str(tot / N + .5), '-i', M, '-map', '0:v', '-f', 'null', '-').strip()

ss = [s for s in T['items'] if s['end'] - s['start'] > 4]; mid = ss[len(ss) // 2]; w = mid['start'] + 1.5
ts = [5, 12, w, w + .2, w + .4, tot - 6]
def fr(i):
    o = f'_t55/f2_{L}_{i}.png'
    run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ts[i]:.3f}', '-i', M, '-frames:v', '1', o)
    return o

v, x = dur(M, 'v:0'), dur(M, 'a:0')
if MODE == 'nhe':
    fs = [fr(i) for i in range(6)]
    print(L, f'timeline {tot:.2f} video {v:.2f} audio {x:.2f}', 'DAT' if abs(v - tot) <= .05 and abs(x - v) <= .05 else 'TRUOT', f'{os.path.getsize(M)/1e6:.0f} MB')
    W = Image.new('RGB', (3 * 680, 2 * 383 + 600))
    for i, f in enumerate(fs):
        W.paste(Image.open(f).convert('RGB').resize((680, 383)), (i % 3 * 680, i // 3 * 383))
    for i in range(3):
        W.paste(Image.open(fs[2 + i]).convert('RGB').crop((40, 40, 660, 240)), (0, 766 + i * 200))
    W.save(f'_t55/final_{L}.png')
elif MODE == 'am':
    au = run('ffmpeg', '-nostats', '-i', M, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-')
    s = au[au.rfind('Summary'):]
    I = re.search(r'I:\s+(-?[\d.]+)', s)[1]; P = re.search(r'Peak:\s+(-?[\d.]+)', s)[1]
    print(L, 'LUFS', I, 'TP', P, 'DAT' if abs(float(I) + 16) <= 1 and float(P) <= -1.5 else 'TRUOT')
else:
    e = dec(int(MODE[3:])); print(L, MODE, 'LOI ' + e[:300] if e else 'giai ma 0 loi')
