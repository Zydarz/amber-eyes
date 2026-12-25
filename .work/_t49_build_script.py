# Khôi phục script_tap49*.json (bản 245 câu đã đọc) từ SRT + cấu trúc kịch bản cục bộ; đối chiếu ID theo CanNghe
import re, json
from pathlib import Path
exec(Path(__file__).with_name('_t49_align.py').read_text(encoding='utf-8').split('for d,ja in')[0])
for d,suf,ja in (('Tap49','',0),('Tap49_EN','_EN',0),('Tap49_JA','_JA',1)):
    els=json.loads((W/f'_t49_loc{suf}.json').read_text(encoding='utf-8'))
    E=els if isinstance(els,list) else els['elements']
    turns=[]
    for x in srt_sents(d,ja):
        m=re.match(r'\[([^\]]+)\]\s*(.*)$',x,re.S)
        if m: turns.append((m.group(1),[m.group(2)]))
        else: turns[-1][1].append(x)
    loi=[e for e in E if e.get('sentences')]
    print(d,'lượt SRT',len(turns),'| khối lời cục bộ',len(loi))
    if len(turns)!=len(loi):
        print([ (e['id'],e['role'],len(e['sentences'])) for e in loi]); print([(t[0],len(t[1])) for t in turns]); continue
    C=cn(d); diff=[]
    for e in loi:
        if e['id']=='5.07': e['id']='5.08'
    for e,(lab,ss) in zip(loi,turns):
        if len(ss)!=len(e['sentences']): diff.append((e['id'],len(e['sentences']),len(ss)))
        tmpl=e['sentences'][0]
        e['sentences']=[dict(tmpl,id=f"{e['id']}#{i+1}",text=t) for i,t in enumerate(ss)]
        e['text']=('' if ja else ' ').join(ss)
    allS={s['id']:s['text'] for e in loi for s in e['sentences']}
    n=lambda x:re.sub(r'\W','',x).lower()
    bad=[k for k,v in C.items() if n(allS.get(k,''))!=n(v)]
    print('  câu',len(allS),'| số câu đổi theo khối',diff,'| lệch so CanNghe',len(bad),bad[:8])
    for k in bad[:4]: print('   ',k,'\n     CN ',C[k][:150],'\n     SRT',allS.get(k,'-')[:150])
    (W/f'script_tap49{suf}.json').write_text(json.dumps(els,ensure_ascii=False,indent=1),encoding='utf-8')
# vai theo nhãn lượt nói trong SRT VI; khối SFX trùng số 5.08 đổi về 5.07
ROLE={'HOST':'H','ĐIỀU TRA VIÊN':'D','CHUYÊN GIA TÂM LÝ':'C','NGƯỜI BÌNH THƯỜNG':'N'}
labs=[re.match(r'\[([^\]]+)\]',x).group(1) for x in srt_sents('Tap49',0) if x.startswith('[')]
for suf in ('','_EN','_JA'):
    p=W/f'script_tap49{suf}.json'; d=json.loads(p.read_text(encoding='utf-8')); E=d if isinstance(d,list) else d['elements']
    it=iter(labs)
    for e in E:
        if e.get('sentences'):
            r=ROLE[next(it)]
            if e['role']!=r: print(suf or 'VI',e['id'],'vai',e['role'],'->',r); e['role']=r; e.pop('direction',None); e['direction']=''
        elif e['id']=='5.08': e['id']='5.07'
    p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
