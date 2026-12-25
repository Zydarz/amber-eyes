"""Tap 52: G9 theo F0 dai rong (70-500 Hz) + gom cau can nghe kem moc phut trong master."""
import json,sys,shutil,statistics as st,collections
from pathlib import Path
from multiprocessing import Pool
import numpy as np, librosa
W=Path(__file__).resolve().parent;ROOT=W.parent
def f0(p):
    x,sr=librosa.load(p,sr=16000)
    f=librosa.yin(x,fmin=60,fmax=500,sr=sr,frame_length=1024,hop_length=256)
    r=librosa.feature.rms(y=x,frame_length=1024,hop_length=256)[0]
    n=min(len(f),len(r));k=(r[:n]>.03)&(f[:n]<480)&(f[:n]>62)
    return float(np.median(f[:n][k])) if k.sum()>10 else None
def fn(i): a,b=i.split('#');x,y=a.split('.');return f"s{x}_{y}_{int(b):02d}.wav"
NGHE={'vi':'3.04#5 1.05#2 5.06#2 1.04#6 1.05#10 1.07#2 2.04#7 3.03#1 3.06#4 5.04#7',
 'en':'2.04#6 3.08#4 4.04#5','ja':'2.02#4 1.09#7 2.04#4 3.02#2 3.04#1 4.04#10'}
if __name__=='__main__':
    out=ROOT/'02_SAN_XUAT/Ho_So_Toi_Pham/Tap52/nghe_duyet';out.mkdir(exist_ok=True);L=['# Tập 52 — câu cần nghe','']
    for lang,suf in(('vi',''),('en','_EN'),('ja','_JA')):
        d=W/f'audio_s_higgs{suf}_t52';rows=json.load(open(W/f'higgs_cer_rows{suf}_t52.json'));c={r['id']:r for r in rows}
        tl=json.load(open(W/f'timeline_s{suf}_t52.json'))
        s=[x for x in tl.get('sentences',tl.get('items',[])) if x.get('id') in c]
        ids=[x['id'] for x in s]
        with Pool(6) as p: F=dict(zip(ids,p.map(f0,[str(d/fn(i)) for i in ids])))
        by=collections.defaultdict(list)
        for i in ids:
            if F[i]: by[c[i]['role']].append(F[i])
        med={k:st.median(v) for k,v in by.items()};print(lang,len(ids),{k:round(v,1) for k,v in med.items()})
        pr=collections.Counter()
        for a,b in zip(ids,ids[1:]):
            ra,rb=c[a]['role'],c[b]['role']
            if ra!=rb: pr[tuple(sorted((ra,rb)))]+=1
        for (a,b),n in sorted(pr.items()): v=abs(12*np.log2(med[a]/med[b]));print('   ',a,b,'x',n,round(v,2),'nc','' if v>=4 else '<<< TRUOT')
        st_={x['id']:x for x in s};L+=[f'## {lang.upper()}','','| File | Mốc trong master | Vai | Câu |','|---|---|---|---|']
        for n,i in enumerate(NGHE[lang].split(),1):
            t=st_[i].get('start',st_[i].get('t0'));nm=f"{lang}_{n:02d}_{fn(i)}";shutil.copy2(d/fn(i),out/nm)
            L.append(f"| {nm} | {int(t//60)}:{int(t%60):02d} | {c[i]['role']} | {c[i]['text']} |")
        L.append('')
    (out/'DANH_SACH_NGHE.md').write_text('\n'.join(L),encoding='utf-8');print('\n'.join(L))
