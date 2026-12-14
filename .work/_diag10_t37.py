import sys, os, json, shutil, time
sys.stdout.reconfigure(encoding='utf-8')
dst = '.work/_cu/t37_20261212_pre_render'
os.makedirs(dst, exist_ok=True)
files = ['.work/edition.py', '.work/timeline_s_t37.json', '.work/timeline_s_EN_t37.json',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37.srt',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN.srt',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA.srt',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/mo_ta.txt',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/description_EN.txt',
 '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/description_JA.txt']
for f in files:
    if os.path.exists(f):
        base = f.replace('/', '_')
        shutil.copy2(f, os.path.join(dst, base))
        print('backup', f, '->', base)
print('dst:', dst)
d = json.load(open('.work/_text_detect_t37.json', encoding='utf-8'))
print('text_detect entries:', len(d))
for e in sorted(d, key=lambda x: -x['n'])[:25]:
    p = 'assets/bg/' + e['name'] + '.png'
    mt = time.strftime('%m-%d %H:%M', time.localtime(os.path.getmtime(p))) if os.path.exists(p) else 'MISSING'
    print(e['n'], e['name'], mt)
qf = json.load(open('.work/_qc_flags_t37_39.json', encoding='utf-8'))
flags = [f for f in qf['flags'] if f['ep'] == 37]
print('qc_flags ep37:', len(flags))
for f in flags:
    p = 'assets/bg/' + f['name'] + '.png'
    mt = time.strftime('%m-%d %H:%M', time.localtime(os.path.getmtime(p))) if os.path.exists(p) else 'MISSING'
    print(f['name'], '|', f['reason'], '| mtime', mt)
