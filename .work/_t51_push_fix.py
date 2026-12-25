# Sinh lại ảnh mới bị lệch lời: python _t51_push_fix.py <tên bộ> ; prompt ở _t51/refix.json {"a1_06b": "..."}; cập nhật luôn _t51/new_jobs.json
import json,sys; from pathlib import Path
sys.path.insert(0,'.'); from _t51_new_shots import BLANK
S=sys.argv[1]; R=json.load(open('_t51/refix.json',encoding='utf-8')); N=json.load(open('_t51/new_jobs.json',encoding='utf-8')); fix=[]
for j in N:
    k=j['name'][4:10]
    if k in R: j['prompt']=R[k]+BLANK; fix.append({a:b for a,b in j.items() if a[0]!='_'})
assert len(fix)==len(R); json.dump(N,open('_t51/new_jobs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
m=Path('make_kaggle_flux_t50_55.py').read_text(encoding='utf-8')
m=m.replace('jobs, ch = load_jobs(t)','jobs, ch = FIXJOBS, 0').replace('slug = f"amber-eyes-flux2-t{t}-r1"',f'slug = f"amber-eyes-flux2-t{{t}}-{S}"').replace('f"t{t}"; outdir.mkdir',f'f"t{{t}}_{S}"; outdir.mkdir')
f=str(Path('make_kaggle_flux_t50_55.py').resolve()); sys.argv=['x','51']; exec(compile(m,f,'exec'),{'__file__':f,'FIXJOBS':fix,'__name__':'gen'})
