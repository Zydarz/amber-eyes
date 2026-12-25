# Đồng bộ kịch bản .md với bản 245 câu đã đọc trên Mac (lời lấy từ script_tap49*.json khôi phục từ SRT)
import re, json, sys
from pathlib import Path
import parse_kichban as P
W=Path(__file__).resolve().parent; K=W.parent/'01_KICH_BAN/Ho_So_Toi_Pham'
L=lambda d: d if isinstance(d,list) else d['elements']
for d,f,s in (('Tap49','kichban_tap49_19112026.md',''),('Tap49_EN','kichban_tap49_EN.md','_EN'),('Tap49_JA','kichban_tap49_JA.md','_JA')):
    want=[e for e in L(json.loads((W/f'script_tap49{s}.json').read_text(encoding='utf-8'))) if e.get('sentences')]
    raw=(K/d/f).read_bytes().decode('utf-8'); nl='\r\n' if '\r\n' in raw else '\n'; lines=raw.split(nl)
    def blocks():
        out=[]
        for i,l in enumerate(lines):
            if re.match(r'\*\*(?!\[)[^*]+\*\*',l.strip()) and not l.strip().startswith('**['):
                j=i+1
                while j<len(lines) and not lines[j].strip(): j+=1
                k=j
                while k<len(lines) and lines[k].strip() and not re.match(r'(\*\*|#|---|\|)',lines[k].strip()): k+=1
                if k>j and any('HỒI' in x or 'ACT' in x or '第' in x for x in lines[:i] if x.startswith('#')): out.append((i,j,k))
        return out
    B=blocks(); assert len(B)==36,(d,len(B))
    # chuyển khối Host kết (thứ 3 từ cuối) ra sau khối Điều tra viên cuối
    i,j,k=B[-3]; host=lines[i:k]
    k2=k
    while k2<len(lines) and not lines[k2].strip(): k2+=1
    del lines[i:k2]
    last=blocks()[-1][2]
    lines[last:last]=['']+host
    B=blocks(); assert len(B)==36
    for (i,j,k),e in reversed(list(zip(B,want))):
        lines[j:k]=[x['text'] for x in e['sentences']]
    (K/d/f).write_bytes(nl.join(lines).encode('utf-8'))
    got=[e for e in P.parse_file(str(K/d/f)) if e.get('sentences')]
    a=[(e['id'],e['role'],x['text']) for e in got for x in e['sentences']]
    b=[(e['id'],e['role'],x['text']) for e in want for x in e['sentences']]
    diff=[(x,y) for x,y in zip(a,b) if x!=y]
    print(d,len(a),len(b),'khác',len(diff),diff[:2])
    if not diff and len(a)==len(b): P.parse_file(str(K/d/f),str(W/f'script_tap49{s}.json'))
