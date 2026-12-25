import re,json
from pathlib import Path
exec(Path(__file__).with_name('_t49_align.py').read_text(encoding='utf-8').split('for d,ja in')[0])
n=lambda x:re.sub(r'\W','',x).lower()
for d,s,ja in (('Tap49','',0),('Tap49_EN','_EN',0),('Tap49_JA','_JA',1)):
    E=json.loads((W/f'_t49_loc{s}.json').read_text(encoding='utf-8')); E=E if isinstance(E,list) else E['elements']
    loi=[e for e in E if e.get('sentences')]
    turns=[]
    for x in srt_sents(d,ja):
        m=re.match(r'\[([^\]]+)\]\s*(.*)$',x,re.S)
        if m: turns.append([m.group(2)])
        else: turns[-1].append(x)
    C=cn(d); inv={n(v):k for k,v in C.items()}
    res=[]
    for e,t in zip(loi,turns):
        hits={(inv[n(x)].split('#')[0], int(inv[n(x)].split('#')[1])-i-1) for i,x in enumerate(t) if n(x) in inv}
        res.append((e['id'],len(e['sentences']),len(t),sorted(hits)))
    print(d,len(turns),sum(len(t) for t in turns)); print([r for r in res if not (len(r[3])==1 and r[3][0]==(r[0],0))])
