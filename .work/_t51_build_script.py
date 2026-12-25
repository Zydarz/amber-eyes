# -*- coding: utf-8 -*-
"""Tập 51 (24/12/2026): dựng script_tap51[_EN|_JA].json từ SRT bàn giao (lời THẬT đã đọc) + khung phần tử của kịch bản VN.
Kịch bản EN/JA và bản VN sửa 23/12 không có trên máy này. Đối chiếu từng câu với cột «Câu gốc» của CanNghe."""
import re, json, copy, subprocess, sys
from pathlib import Path
W=Path(__file__).resolve().parent; R=W.parent/'02_SAN_XUAT/Ho_So_Toi_Pham'
def sents(d,ja):
    s=(W/'_cu/t51_20261224/srt_goc'/f'{d}.srt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
    j='' if ja else ' '
    t=j.join(j.join(b.split('\n')[2:]) for b in s.strip().split('\n\n'))
    pat=r'[^。？！]+[。？！][」』）]*' if ja else r'.+?[.?!]["”\')]*(?=\s|$)'
    t=re.sub(r'\b(Mrs|Mr|Dr|St)\.','\\1\x01',t)
    return [x.strip().replace('\x01','.') for x in re.findall(pat,t)]
def cn(p):
    o={}
    for l in p.read_text(encoding='utf-8').splitlines():
        q=[x.strip() for x in l.split('|')]
        if len(q)>8 and re.match(r'\d+\.\d+#\d+$',q[2]): o[q[2]]=(q[3],q[6])
    return o
n=lambda x:re.sub(r'\W','',x).lower()
base=json.loads((W/'_t51/vi_local.json').read_text(encoding='utf-8'))
for d,suf,ja in (('Tap51','',0),('Tap51_EN','_EN',0),('Tap51_JA','_JA',1)):
    els=copy.deepcopy(base); E=els if isinstance(els,list) else els['elements']
    loi=[e for e in E if e.get('sentences')]
    turns=[]
    for x in sents(d,ja):
        m=re.match(r'\[([^\]]+)\]\s*(.*)$',x,re.S)
        if m: turns.append((m.group(1),[m.group(2)]))
        else: turns[-1][1].append(x)
    if not ja:  # 5.05#1 kết thúc bằng dấu hai chấm (câu riêng trong kịch bản gốc và CanNghe)
        for lab,ss in turns:
            for k,x in enumerate(ss):
                m=re.match(r'(.*(?:cốt lõi|principles?|warnings?|signs?)[^:]*:)\s+((?:Thứ nhất|First).*)$',x,re.S)
                if m: ss[k:k+1]=[m.group(1),m.group(2)]; break
    print('==',d,'lượt SRT',len(turns),'khối',len(loi),'câu',sum(len(t[1]) for t in turns))
    if len(turns)!=len(loi):
        print([(e['id'],e['role'],len(e['sentences'])) for e in loi]); print([(t[0],len(t[1])) for t in turns]); continue
    diff=[(e['id'],len(e['sentences']),len(t[1])) for e,t in zip(loi,turns) if len(e['sentences'])!=len(t[1])]
    C=cn(R/d/'xuat_ban'/f'CanNghe_{d}_higgs.md'); chg=[]
    for e,(lab,ss) in zip(loi,turns):
        old={s['id']:s['text'] for s in e['sentences']}; t0=e['sentences'][0]
        e['sentences']=[dict(t0,id=f"{e['id']}#{i+1}",text=t) for i,t in enumerate(ss)]
        e['text']=('' if ja else ' ').join(ss); e['_lab']=lab
        if not suf: chg+=[(s['id'],old.get(s['id']),s['text']) for s in e['sentences'] if n(old.get(s['id'],''))!=n(s['text'])]
    allS={s['id']:s['text'] for e in loi for s in e['sentences']}
    bad=[k for k,v in C.items() if n(allS.get(k,''))!=n(v[1])]
    print(' lệch số câu theo khối',diff,'| CanNghe',len(C),'câu, lệch chữ',len(bad)); 
    for k in bad[:8]: print('  ',k,'\n    CN ',C[k][1],'\n    SRT',allS.get(k))
    print(' nhãn->vai',sorted({(e.pop('_lab'),e['role']) for e in loi}))
    if chg:
        print(' câu VN đã sửa so với kịch bản trên máy:',len(chg))
        for k,a,b in chg: print('  ',k,'\n    CŨ ',a,'\n    MỚI',b)
    (W/f'script_tap51{suf}.json').write_text(json.dumps(els,ensure_ascii=False,indent=1),encoding='utf-8')
