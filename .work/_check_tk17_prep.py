import os, json, subprocess, pathlib
for p in [r'.work/kaggle_voxcpm/tk/ep17/master_timeline.json', r'.work/kaggle_voxcpm/tk17/master_timeline.json']:
    print(p, os.path.exists(p))
    if os.path.exists(p):
        d=json.load(open(p,encoding='utf-8'))
        print(list(d.keys()))
        for lang in d:
            print(lang, [(r['clip'], round(r['duration_s'],2), len(r['lines'])) for r in d[lang]])
for lang,folder in [('VI','Tap17'),('EN','Tap17_EN'),('JA','Tap17_JA')]:
    spec=json.load(open(fr'02_SAN_XUAT/TIKTOK/{folder}/SPEC_AUDIO_CLIP_TAP17.json',encoding='utf-8-sig'))
    bgs=set()
    for c in spec['clips'].values():
        for l in c['lines']: bgs.add(l['bg'])
    missing=[]
    for b in sorted(bgs):
        tk=b.replace('t17_','tk17_',1)
        if not os.path.exists(rf'assets/bg/{tk}.png'):
            missing.append((b,tk))
    print(lang, 'unique bg', len(bgs), 'missing tk', missing)
    # audio durations vs timeline later
# check ffprobe durations
FP = subprocess.run(['powershell','-Command','(Get-ChildItem .work\\ffmpeg\\*\\bin\\ffprobe.exe)[0].FullName'],capture_output=True,text=True)
print('ffprobe probe', FP.stdout.strip()[:200])
ffprobe=FP.stdout.strip().splitlines()[-1] if FP.stdout.strip() else ''
if ffprobe and os.path.exists(ffprobe):
    for folder in ['Tap17','Tap17_EN','Tap17_JA']:
        for tk in ['TK1','TK2','TK3','TK4','TK5','TK6']:
            p=rf'02_SAN_XUAT/TIKTOK/{folder}/master_audio_{tk}.mp3'
            out=subprocess.check_output([ffprobe,'-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip()
            print(folder,tk,round(float(out),2))
