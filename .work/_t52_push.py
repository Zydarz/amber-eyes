"""Tạo new_jobs + 2 notebook Kaggle (nửa/nửa) cho Tập 52. Ảnh 'no people' bỏ câu nói về người trong MOOD (nguyên nhân 'bóng đàn ông giữa khung')."""
import json,sys; from pathlib import Path
from _t52_new_shots import ROWS,FIXES
W=Path(__file__).resolve().parent
J=json.load(open('_cu/t52_20261225/bg_jobs_tap52.json',encoding='utf-8')); code=lambda n:n[4:9]
new=[]
for i,k,slug,desc,pr in ROWS:
    j=J[i]; q=j['sentences'].split(','); assert len(q)==2,(i,q)
    new.append(dict(name=f"t52_{code(j['name'])}b_{slug}",act=j['act'],sentences=q[k-1].strip(),desc=desc,prompt=pr,_i=i,_k=k))
assert len({n['_i'] for n in new})==len(new)==63,len(new)
by={code(j['name']):j for j in J}; fix=[dict(by[c],prompt=p) for c,p in FIXES.items()]
json.dump(new,open('_t52/new_jobs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
allj=[{a:b for a,b in n.items() if a[0]!='_'} for n in new]+fix; print('mới',len(new),'sửa',len(fix))
f=W/'make_kaggle_flux_t50_55.py'; src=f.read_text(encoding='utf-8')
old='"prompt": STYLE + x["prompt"].strip() + MOOD + NEG'; assert old in src
src=src.replace(old,'"prompt": STYLE + x["prompt"].strip() + (" No violence, no blood. " + MOOD[MOOD.index("gloomy"):] if "no people" in x["prompt"] else MOOD) + NEG')
for n,part in (('a',allj[0::2]),('b',allj[1::2])):
    m=src.replace('jobs, ch = load_jobs(t)','jobs, ch = FIXJOBS, 0').replace('slug = f"amber-eyes-flux2-t{t}-r1"',f'slug = f"amber-eyes-flux2-t{{t}}-{n}"').replace('f"t{t}"; outdir.mkdir',f'f"t{{t}}_{n}"; outdir.mkdir').replace('t * 10000 + i',f't * 10000 + {5000 if n=="a" else 6000} + i')
    sys.argv=['x','52']; exec(compile(m,str(f),'exec'),{'__file__':str(f),'FIXJOBS':part,'__name__':'gen'})
