import json,re,sys,wave,shutil
L=sys.argv[1]; D=f'02_SAN_XUAT/Ho_So_Toi_Pham/Tap31'+('' if L=='VI' else '_'+L)+'/xuat_ban/'; S='' if L=='VI' else '_'+L
tlp=f'.work/timeline_s{S}_t31.json'
shutil.copy(tlp,f'.work/_cu/t31_timeline_20261210/timeline_s{S}_t31.json')
shutil.copy(f'.work/shots{S}_t31.json',f'.work/_cu/t31_timeline_20261210/shots{S}_t31.json')
srt=open(D+f'Tap31{S}.srt',encoding='utf-8').read().replace('\r','')
cues=[]
for blk in re.split(r'\n\n+',srt.strip()):
    X=blk.split('\n'); g=list(map(int,re.match(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)',X[1]).groups()))
    cues.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000,g[4]*3600+g[5]*60+g[6]+g[7]/1000,re.sub(r'^\[[^\]]+\]\s*','',' '.join(X[2:]))))
t=json.load(open(tlp,encoding='utf-8'))
t['items']=[i for i in t['items'] if not i['text'].lstrip().startswith('[')]  # chỉ dẫn [Pause..] không có trong audio/SRT
norm=lambda x:re.sub(r'[\s　]+','',x)
ci=0;new=[];bad=0
for it in t['items']:
    tg=norm(it['text']);acc='';f=ci
    while len(acc)<len(tg) and ci<len(cues): acc+=norm(cues[ci][2]);ci+=1
    if acc!=tg: bad+=1;print('MISMATCH',it['id'],acc[:30],'|',tg[:30])
    n=dict(it);n['start']=round(cues[f][0],2);n['end']=round(cues[ci-1][1],2);new.append(n)
print(L,'cues',ci,len(cues),'bad',bad)
acts={};
for a in '12345':
    nw=[i for i in new if str(i['act'])==a];acts[a]=[nw[0]['start'],round(nw[-1]['end']+0.8,2)]
oa=t['acts']
print('old gap rule',[round(oa[a][1]-[i for i in t['items'] if str(i['act'])==a][-1]['end'],2) for a in '12345'],'old tail',round(t['total']-oa['5'][1],2))
mk=t['markers']
for m in mk:
    if m['type']=='ACT': p=str(m['act']-1);m['start']=acts[p][1];m['end']=round(acts[p][1]+2,2)
    if m['type']=='BGM' and m['id'].endswith('.01'): m['at']=acts[m['id'][0]][0]
tail=round(t['total']-oa['5'][1],2)
out=dict(t);out.update(items=new,acts=acts,markers=mk,total=round(acts['5'][1]+tail,2))
w=wave.open(D+f'Tap31{S}_master.wav');dur=w.getnframes()/w.getframerate()
print('new total',out['total'],'wav',round(dur,2),'acts',acts)
for a in '2345': print('act',a,'start-prevend',round(acts[a][0]-acts[str(int(a)-1)][1],2))
if bad==0 and abs(out['total']-dur)<0.06: json.dump(out,open(tlp,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print('WRITTEN')
else: print('NOT WRITTEN')
