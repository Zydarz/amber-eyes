import json,re,difflib
L=lambda f:(lambda d:d if isinstance(d,list) else d['elements'])(json.load(open(f,encoding='utf-8')))
B=lambda f:{e['id']:[s['text'] for s in e['sentences']] for e in L(f) if e.get('sentences')}
old,new=B('_t49_loc.json'),B('script_tap49.json')
EL={'5.07':'5.10','5.09':'5.08','5.10':'5.09'}
m={}
for oe,t in old.items():
    ne=EL.get(oe,oe); assert len(new[ne])>=len(t),oe
    for i,x in enumerate(t):
        m[f'{oe}#{i+1}']=f'{ne}#{i+1}'
        r=difflib.SequenceMatcher(None,x,new[ne][i]).ratio()
        if r<0.75: print(f'ĐỔI {oe}#{i+1}->{ne}#{i+1} r={r:.2f}\n  cũ : {x[:160]}\n  mới: {new[ne][i][:160]}')
d=json.load(open('bg_jobs_tap49.json',encoding='utf-8')); J=d if isinstance(d,list) else d['jobs']
for j in J: j['sentences']=','.join(m[x.strip()] for x in j['sentences'].split(','))
used={x for j in J for x in j['sentences'].split(',')}
order=[f'{e}#{i+1}' for e,t in new.items() for i in range(len(t))]
for k in order:
    if k not in used:
        el,i=k.split('#'); j=next(j for j in J if f'{el}#{int(i)-1}' in j['sentences'].split(',')); j['sentences']+=','+k; print('nối',k,'->',j['name'])
pos={k:i for i,k in enumerate(order)}
J.sort(key=lambda j:pos[j['sentences'].split(',')[0]])
json.dump(d,open('bg_jobs_tap49.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
