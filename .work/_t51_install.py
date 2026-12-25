# -*- coding: utf-8 -*-
"""Tập 51: view <fix1|new1|new2> -> tờ montage _t51/kg_<bộ>_N.png · install [mã bỏ qua ...] -> thay ảnh lỗi + thêm ảnh mới, cập nhật bg_jobs + provenance.
Ảnh cũ bị thay được chuyển vào _cu/bg_old_20261224/t51_replaced (L5)."""
import sys, json, re, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W=Path(__file__).resolve().parent; BG=W.parent/'assets/bg'; sys.path.insert(0,str(W))
src=(W/'_regen_bg_t51.py').read_text(encoding='utf-8'); ns={}; exec(src[src.index('BLANK ='):src.index('keys = ')],ns)
JP=W/'bg_jobs_tap51.json'; NEW=json.load(open(W/'_t51/new_jobs.json',encoding='utf-8'))
base=json.load(open(W/'_cu/t51_20261224/bg_jobs_tap51.json',encoding='utf-8')); J=base if isinstance(base,list) else base['jobs']
def find(s,name):  # bản sinh lại mới nhất (fix3 > fix2) được ưu tiên
    for d in ('fix3','fix2',s):
        g=next(iter((W/f'_kaggle_out/t51_{d}').rglob(name+'*.png')),None)
        if g: return g
sets={'fix2':[],'fix1':[J[i]['name'] for i in ns['P']],'new1':[j['name'] for j in NEW[:38]],'new2':[j['name'] for j in NEW[38:]]}
if sys.argv[1]=='view':
    s=sys.argv[2]; sets['fix2']=[j['name'] for j in NEW if any((W/'_kaggle_out/t51_fix2').rglob(j['name']+'*.png'))]; sets['fix3']=[j['name'] for j in NEW if any((W/'_kaggle_out/t51_fix3').rglob(j['name']+'*.png'))]; f=ImageFont.truetype('arialbd.ttf',20); N=sets[s]; miss=[n for n in N if not find(s,n)]
    print(s,len(N),'thiếu',miss)
    N=[n for n in N if n not in miss]
    for k in range(0,len(N),12):
        c=Image.new('RGB',(1560,1180)); d=ImageDraw.Draw(c)
        for q,n in enumerate(N[k:k+12]):
            x,y=q%3*520,q//3*295; im=Image.open(find(s,n)).convert('RGB'); assert im.size==(2112,1188),(n,im.size)
            c.paste(im.resize((516,290)),(x,y)); d.rectangle([x,y,x+82,y+24],fill='yellow'); d.text((x+3,y+1),n[4:10],fill='black',font=f)
        c.save(W/f'_t51/kg_{s}_{k//12}.png'); print(f'_t51/kg_{s}_{k//12}.png')
else:
    skip=set(sys.argv[2:]); old=W/'_cu/bg_old_20261224/t51_replaced'; old.mkdir(parents=True,exist_ok=True); rec=[]
    for i,p in ns['P'].items():
        n=J[i]['name']; g=find('fix1',n)
        if n[4:9] in skip: continue
        if (BG/f'{n}.png').exists() and not (old/f'{n}.png').exists(): shutil.move(str(BG/f'{n}.png'),str(old/f'{n}.png'))
        Image.open(g).convert('RGB').save(BG/f'{n}.png',compress_level=3); J[i]['prompt']=p+ns['BLANK']; rec.append((n,J[i]['prompt'],'fix1'))
    add={}
    for j in NEW:
        s='new1' if j['name'] in sets['new1'] else 'new2'
        Image.open(find(s,j['name'])).convert('RGB').save(BG/f"{j['name']}.png",compress_level=3); rec.append((j['name'],j['prompt'],find(s,j['name']).relative_to(W/'_kaggle_out').parts[0][4:])); add[j['_i']]=j
    out=[]
    for i,j in enumerate(J):
        if i in add:
            a=add[i]; q=j['sentences'].split(','); j['sentences']=q[2-a['_k']].strip(); a2={k:v for k,v in a.items() if k[0]!='_'}
            out+= [a2,j] if a['_k']==1 else [j,a2]
        else: out.append(j)
    if isinstance(base,list): base=out
    else: base['jobs']=out
    json.dump(base,open(JP,'w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=2)
    import gen_images_cf_resume as G
    G.update_shard(51,[{'file':f'assets/bg/{n}.png','prompt':p} for n,p,_ in rec])
    sp=W/'_prov_shard_t51.json'; E=json.loads(sp.read_text(encoding='utf-8')); M={f'assets/bg/{n}.png':s for n,_,s in rec}
    for e in E:
        if e['file'] in M: e.update(cong_cu='Kaggle GPU — FLUX.2-klein-4B',seed=f"510001+ (kernel amber-eyes-flux2-t51-{M[e['file']]})",dieu_khoan='FLUX.2-klein-4B (Apache-2.0) · Kaggle Terms of Use',kiem_tra_thuong_mai='đạt',ghi_chu='24/12/2026: '+('thay nền lỗi H1/H2/H26' if M[e['file']]=='fix1' else 'nền mới tách shot dài (H10/H25)'))
    sp.write_text(json.dumps(E,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n'); print('jobs',len(out),'ảnh ghi',len(rec))
