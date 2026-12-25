import re, json, difflib, importlib, sys
from pathlib import Path
W=Path(__file__).resolve().parent; R=W.parent/'02_SAN_XUAT/Ho_So_Toi_Pham'
def srt_sents(d,ja):
    s=(R/d/'xuat_ban'/f'{d}.srt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
    cues=[b.split('\n')[2:] for b in s.strip().split('\n\n')]
    t=('' if ja else ' ').join(('' if ja else ' ').join(c) for c in cues)
    pat=r'[^。？！]+[。？！][」』）]*' if ja else r'.+?[.?!]["”\')]*(?=\s|$)'
    t=re.sub(r'\b(Mrs|Mr|Dr|St)\.',r'\1',t)
    return [x.strip().replace('\x01','.') for x in re.findall(pat,t)]
def cn(d):
    n={'Tap49':'CanNghe_Tap49_higgs.md','Tap49_EN':'CanNghe_Tap49_EN_higgs.md','Tap49_JA':'CanNghe_Tap49_JA_higgs.md'}[d]
    out={}
    for l in (R/d/'xuat_ban'/n).read_text(encoding='utf-8').splitlines():
        p=[x.strip() for x in l.split('|')]
        if len(p)>8 and re.match(r'\d+\.\d+#\d+$',p[2]): out[p[2]]=p[6]
    return out
for d,ja in (('Tap49',0),('Tap49_EN',0),('Tap49_JA',1)):
    S=srt_sents(d,ja); C=cn(d)
    norm=lambda x:re.sub(r'\W','',x).lower()
    ns={norm(x) for x in S}
    miss=[k for k,v in C.items() if norm(v) not in ns]
    print(d,'câu SRT',len(S),'| CanNghe liệt kê',len(C),'| câu CanNghe không khớp SRT',len(miss),miss[:6])
print('----')
for d,ja in (('Tap49',0),('Tap49_EN',0),('Tap49_JA',1)):
    S=srt_sents(d,ja); C=cn(d)
    for k in list(C):
        v=C[k]
        if not any(re.sub(r'\W','',v).lower()==re.sub(r'\W','',x).lower() for x in S):
            b=difflib.get_close_matches(v,S,1,0.3)
            print(d,k,'\n  CN :',v[:250],'\n  SRT:',b and b[0][:250]); 
            if int(k.split('#')[1])>1 or k.startswith('2.'): break
