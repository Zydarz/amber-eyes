import re,json,subprocess,sys,difflib,os
from pathlib import Path
R=Path('../02_SAN_XUAT/Ho_So_Toi_Pham');K=Path('../01_KICH_BAN/Ho_So_Toi_Pham')
n=lambda t:re.sub(r'[\s“”"\u3000]+','',t)
for suf in ['','_EN','_JA']:
    srt=(R/f'Tap50{suf}/xuat_ban/Tap50{suf}.srt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
    t=' '.join(' '.join(b.split('\n')[2:]) for b in re.split(r'\n\s*\n',srt.strip()))
    turns=[(a,b) for a,b in re.findall(r'\[([^\]]+)\]\s*([^\[]*)',t)]
    spoken=n(''.join(b for a,b in turns))
    d=json.load(open(f'script_tap50{suf}.json',encoding='utf-8')); els=d if isinstance(d,list) else d['elements']
    ss=[(s['id'],e['role'],s['text']) for e in els for s in e.get('sentences',[])]
    tx=n(''.join(s[2] for s in ss))
    print('=====',suf or 'VI','câu',len(ss),'lượt',sum(1 for e in els if e.get('sentences')),'lượt SRT',len(turns),'ký tự',len(tx),len(spoken),'giống' if tx==spoken else 'KHÁC')
    pos=0; bad=[]
    sm=difflib.SequenceMatcher(None,tx,spoken,autojunk=False) if tx!=spoken else None
    if sm:
        off=[];p=0
        for s in ss: off.append((p,s[0],s[2]));p+=len(n(s[2]))
        for op in sm.get_opcodes():
            if op[0]!='equal':
                sid=[o for o in off if o[0]<=op[1]][-1]
                print(sid[1],'|',tx[max(0,op[1]-12):op[2]+6],'=>',spoken[max(0,op[3]-12):op[4]+6])
