# Đồng bộ kịch bản Tập 50 (.md) theo lời đã đọc trên Mac (SRT) — căn theo chuỗi ký tự, giữ nguyên cách tách câu của kịch bản
import re, json, difflib
from pathlib import Path
import parse_kichban as P
exec(Path(__file__).with_name('_t50_align.py').read_text(encoding='utf-8'))
K=W.parent/'01_KICH_BAN/Ho_So_Toi_Pham'; n=lambda x:re.sub(r'\W','',x).lower()
for d,f,suf,ja in (('Tap50','kichban_tap50_19112026.md','',0),('Tap50_EN','kichban_tap50_EN.md','_EN',0),('Tap50_JA','kichban_tap50_JA.md','_JA',1)):
    els=json.loads((W/f'script_tap50{suf}.json').read_text(encoding='utf-8'))
    old=[(s['id'],s['text']) for e in els for s in e.get('sentences',[])]
    raw0=(R/d/'xuat_ban'/f'{d}.srt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
    sp='' if ja else ' '
    T=sp.join(sp.join(b.split('\n')[2:]) for b in raw0.strip().split('\n\n')); T=re.sub(r'\[[^\]]+\]\s*','',T)
    O=sp.join(o for _,o in old)
    sm=difflib.SequenceMatcher(None,O.split(' ') if not ja else O,T.split(' ') if not ja else T,autojunk=False)
    m={}
    for t,a,b,c,e in sm.get_opcodes():
        if t=='equal':
            for q in range(b-a): m[a+q]=c+q
    X=T if ja else T.split(' '); p=0; new=[]
    for i,o in old:
        L=len(o) if ja else len(o.split(' ')); a,b=p,p+L-1
        while a not in m: a+=1
        s0=m[a]-(a-p) if a!=p else m[a]
        new.append([i,o,s0]); p+=L
    ends=[x[2] for x in new[1:]]+[len(X)]
    raw=(K/d/f).read_bytes().decode('utf-8'); ch=0
    for (i,o,s0),e0 in zip(new,ends):
        s=sp.join(X[s0:e0]) if not ja else X[s0:e0]
        if n(o)!=n(s):
            hits=[l for l in raw.splitlines() if n(o) in n(l)]; o2=o if raw.count(o)==1 else hits[0].strip()
            assert raw.count(o)==1 or (len(hits)==1 and n(hits[0])==n(o)),(i,o,hits)
            raw=raw.replace(o2,s); ch+=1; print('  ',i,'|',s)
    (K/d/f).write_bytes(raw.encode('utf-8')); P.parse_file(str(K/d/f),str(W/f'script_tap50{suf}.json'))
    g={s['id']:s['text'] for e in json.loads((W/f'script_tap50{suf}.json').read_text(encoding='utf-8')) for s in e.get('sentences',[])}
    print(d,'sửa',ch,'| câu',len(g),'| lệch CanNghe',[k for k,v in cn(d).items() if n(g.get(k,''))!=n(v)][:5])
