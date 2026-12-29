"""Ghép ảnh mới + ảnh sửa vào assets/bg, tách bg_jobs, cập nhật provenance. Ảnh cũ -> _cu/bg_old_20261225/t52_replaced (L5). Chạy lại được."""
import json,shutil; from pathlib import Path; from PIL import Image
import gen_images_cf_resume as G
from _t52_new_shots import FIXES
W=Path(__file__).resolve().parent; BG=W.parent/'assets/bg'; old=W/'_cu/bg_old_20261225/t52_replaced'; old.mkdir(parents=True,exist_ok=True)
F={}
for d in ('a','b','fix2','fix3'):
    for g in (W/f'_kaggle_out/t52_{d}').rglob('t52_*.png'): F[g.stem]=(g,d)
J=json.load(open(W/'_cu/t52_20261225/bg_jobs_tap52.json',encoding='utf-8')); NEW=json.load(open(W/'_t52/new_jobs.json',encoding='utf-8')); add={n['_i']:n for n in NEW}
rec=[]; out=[]
def put(n,p):
    g,d=F[n]; dst=BG/f'{n}.png'
    if dst.exists() and not (old/dst.name).exists() and n not in {x['name'] for x in NEW}: shutil.copy2(dst,old/dst.name)
    Image.open(g).convert('RGB').save(dst,compress_level=3); rec.append((n,p,d))
for i,j in enumerate(J):
    c=j['name'][4:9]
    if c in FIXES: j['prompt']=FIXES[c]; put(j['name'],j['prompt'])
    if i in add:
        a=add[i]; q=j['sentences'].split(','); j['sentences']=q[2-a['_k']].strip(); a2={k:v for k,v in a.items() if k[0]!='_'}; put(a['name'],a['prompt'])
        out+=[a2,j] if a['_k']==1 else [j,a2]
    else: out.append(j)
json.dump(out,open(W/'bg_jobs_tap52.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=2)
# viền giấy mảnh ở nền cũ: cắt mép rồi phóng lại
for c in ('a1_21','a1_27','a2_04','a2_24','a3_06','a3_22','a4_29','a5_11'):
    p=next(BG.glob(f't52_{c}_*.png'))
    if (old/p.name).exists(): continue
    shutil.copy2(p,old/p.name); im=Image.open(p).convert('RGB'); w,h=im.size; m=.022
    im.crop((int(w*m),int(h*m),int(w*(1-m)),int(h*(1-m)))).resize((w,h),Image.LANCZOS).save(p,compress_level=3)
G.update_shard(52,[{'file':f'assets/bg/{n}.png','prompt':p} for n,p,_ in rec])
sp=W/'_prov_shard_t52.json'; E=json.loads(sp.read_text(encoding='utf-8')); M={f'assets/bg/{n}.png':d for n,_,d in rec}
for e in E:
    if e['file'] in M: e.update(cong_cu='Kaggle GPU — FLUX.2-klein-4B',seed=f"52xxxx (kernel amber-eyes-flux2-t52-{M[e['file']]})",dieu_khoan='FLUX.2-klein-4B (Apache-2.0) · Kaggle Terms of Use',kiem_tra_thuong_mai='đạt',ghi_chu='25/12/2026: '+('nền mới tách shot dài (H10/H25)' if e['file'][18:19]=='b' else 'thay nền lỗi H1/H2/H26'))
sp.write_text(json.dumps(E,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n'); print('jobs',len(out),'ảnh ghi',len(rec),'shard',len(E))
