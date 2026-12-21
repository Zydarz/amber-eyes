import os, json, subprocess, pathlib, glob
ep='18'
for p in [rf'.work/kaggle_voxcpm/tk/ep{ep}/master_timeline.json', rf'.work/kaggle_voxcpm/tk{ep}/master_timeline.json']:
    print(p, os.path.exists(p))
    if os.path.exists(p):
        d=json.load(open(p,encoding='utf-8'))
        for lang in d:
            print(lang, [(r['clip'], round(r['duration_s'],2), len(r['lines'])) for r in d[lang]])
for lang,folder in [('VI','Tap18'),('EN','Tap18_EN'),('JA','Tap18_JA')]:
    spec=json.load(open(fr'02_SAN_XUAT/TIKTOK/{folder}/SPEC_AUDIO_CLIP_TAP{ep}.json',encoding='utf-8-sig'))
    bgs=set()
    for c in spec['clips'].values():
        for l in c['lines']: bgs.add(l['bg'])
    missing=[]
    for b in sorted(bgs):
        tk=b.replace(f't{ep}_',f'tk{ep}_',1) if b.startswith(f't{ep}_') else b
        if not os.path.exists(rf'assets/bg/{tk}.png'):
            missing.append((b,tk))
    print(lang, 'unique bg', len(bgs), 'missing tk', missing, sorted(bgs)[:5])
print('tk18 files', [os.path.basename(p) for p in sorted(glob.glob(r'assets/bg/tk18_*.png'))])
print('mp4 existing', glob.glob(r'02_SAN_XUAT/TIKTOK/Tap18*/TK*_video.mp4'))
# ffprobe durations
FP = subprocess.run(['powershell','-Command','(Get-ChildItem .work\\ffmpeg\\*\\bin\\ffprobe.exe)[0].FullName'],capture_output=True,text=True)
ffprobe=FP.stdout.strip().splitlines()[-1] if FP.stdout.strip() else ''
if ffprobe and os.path.exists(ffprobe):
    for folder in ['Tap18','Tap18_EN','Tap18_JA']:
        row=[]
        for tk in ['TK1','TK2','TK3','TK4','TK5','TK6']:
            p=rf'02_SAN_XUAT/TIKTOK/{folder}/master_audio_{tk}.mp3'
            out=subprocess.check_output([ffprobe,'-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip()
            row.append((tk,round(float(out),2)))
        print(folder,row)
