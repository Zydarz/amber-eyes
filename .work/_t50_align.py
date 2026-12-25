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
    n={'Tap50':'CanNghe_Tap50_higgs.md','Tap50_EN':'CanNghe_Tap50_EN_higgs.md','Tap50_JA':'CanNghe_Tap50_JA_higgs.md'}[d]
    out={}
    for l in (R/d/'xuat_ban'/n).read_text(encoding='utf-8').splitlines():
        p=[x.strip() for x in l.split('|')]
        if len(p)>8 and re.match(r'\d+\.\d+#\d+$',p[2]): out[p[2]]=p[6]
    return out
