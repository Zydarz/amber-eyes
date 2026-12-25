# usage: view  -> tờ xem thử _t50_kg_{0,1}.png | install i j ... -> thay nền, lưu ảnh cũ, cập nhật prompt + provenance
import sys, json, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W=Path(__file__).resolve().parent; BG=W.parent/'assets/bg'; sys.path.insert(0,str(W))
src=(W/'_regen_bg_t50.py').read_text(encoding='utf-8'); ns={}; exec(src[src.index('BLANK ='):src.index('keys = ')],ns)
data=json.load(open(W/'bg_jobs_tap50.json',encoding='utf-8')); jobs=data if isinstance(data,list) else data['jobs']
def fp(i): return next((W/'_kaggle_out/t50_fix1/png').rglob(jobs[i]['name']+'*.png'))
if sys.argv[1]=='view':
    f=ImageFont.truetype('arialbd.ttf',22); K=list(ns['P'])
    for s in range(0,len(K),12):
        c=Image.new('RGB',(1560,1180),'white'); d=ImageDraw.Draw(c)
        for k,i in enumerate(K[s:s+12]):
            x,y=(k%3)*520,(k//3)*295; c.paste(Image.open(fp(i)).convert('RGB').resize((516,290)),(x,y)); d.rectangle([x,y,x+48,y+26],fill='yellow'); d.text((x+4,y+1),str(i),fill='black',font=f)
        c.save(W/f'_t50_kg_{s//12}.png')
else:
    import gen_images_cf_resume as G
    old=W/'_cu/bg_old_20261224/t50_replaced'; old.mkdir(parents=True,exist_ok=True); up=[]
    for i in map(int,sys.argv[2:]):
        dst=BG/(jobs[i]['name']+'.png'); im=Image.open(fp(i)).convert('RGB'); assert im.size==(2112,1188),im.size
        if not (old/dst.name).exists(): shutil.move(str(dst),str(old/dst.name))
        im.save(dst,'PNG',compress_level=3); jobs[i]['prompt']=ns['P'][i]+ns['BLANK']; up.append({'file':f'assets/bg/{dst.name}','prompt':jobs[i]['prompt'],'tool':'Kaggle FLUX.2-klein-4B'})
    json.dump(data,open(W/'bg_jobs_tap50.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=2); G.update_shard(50,up)
    sp=W/'_prov_shard_t50.json'; E=json.loads(sp.read_text(encoding='utf-8')); fs={u['file'] for u in up}
    for e in E:
        if e['file'] in fs: e.update(cong_cu='Kaggle GPU — FLUX.2-klein-4B',seed='500001-500024 (kernel amber-eyes-flux2-t50-fix1)',dieu_khoan='FLUX.2-klein-4B (Apache-2.0) · Kaggle Terms of Use',kiem_tra_thuong_mai='đạt',ghi_chu='Sinh lại 24/12/2026 thay nền lỗi H1/H2/H26/V9')
    sp.write_text(json.dumps(E,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
    print('đã thay',len(up))
