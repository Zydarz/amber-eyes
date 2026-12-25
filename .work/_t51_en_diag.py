import json,re,subprocess,sys,numpy as np
from pathlib import Path
R=Path('02_SAN_XUAT/Ho_So_Toi_Pham'); sys.path.insert(0,'.work')
src=open('.work/_t51_build_timeline.py',encoding='utf-8').read(); ns={'__file__':str(Path('.work/_t51_build_timeline.py').resolve())}
exec(src[:src.index('for lg, c in LANGS')],ns)
for d in ('Tap51','Tap51_EN','Tap51_JA'):
    b=R/d/'xuat_ban'; print(d,'wav',ns['dur'](b/f'{d}_master.wav'),'mp3',ns['dur'](b/f'{d}_master.mp3'))
b=R/'Tap51_EN/xuat_ban'; mk=ns['moc'](b/'CanNghe_Tap51_EN_higgs.md'); cues=ns['parse_srt'](b/'Tap51_EN.srt')
it=json.load(open('.work/timeline_s_EN_t51.json',encoding='utf-8'))['items']; n=ns['norm']
print('CanNghe - SRT:')
for s in it:
    if s['id'] in mk:
        c=[a for a,_,t in cues if n(s['text']).startswith(n(t)[:14]) and abs(a-mk[s['id']])<6]
        if c: print(s['id'],round(mk[s['id']]-min(c,key=lambda a:abs(a-mk[s['id']])),2),end=' | ')
        else: print(s['id'],'??',end=' | ')
raw=subprocess.run(['ffmpeg','-v','error','-i',str(b/'Tap51_EN_master.wav'),'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,'<f4'); h=800; e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-9)
print('\nlate: id, start, first voiced offset (s) / silence before start')
for k,s in enumerate(it):
    i=int(s['start']/.05)
    if e[i+1:i+9].max()<-28 or np.sqrt((x[int((s['start']+.05)*16000):int((s['start']+.45)*16000)]**2).mean())<10**(-33/20):
        on=next((j for j in range(i,i+80) if e[j]>-28 and e[j+1]>-30),None)
        print(s['id'],s['start'],'onset +%.2f'%((on-i)*.05) if on else None, 'CN' if s['id'] in mk else 'SRT', 'prev_end %.2f'%(s['start']-it[k-1]['end']))
