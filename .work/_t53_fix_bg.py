"""Sửa tại chỗ nền lỗi Tập 53 (H2/H26): xoá chữ AI, cờ Mỹ, vạch chia đôi, viền giấy. Luôn đọc từ bản gốc trong _cu nên chạy lại được."""
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
W=Path(__file__).resolve().parent; BG=W.parent/'assets/bg'; old=W/'_cu/bg_old_20261225/t53_goc'; old.mkdir(parents=True,exist_ok=True)
K=2112/700
def src(c):
    p=next(BG.glob(f't53_{c}_*.png')); o=old/p.name
    if not o.exists(): shutil.copy2(p,o)
    return Image.open(o).convert('RGB'),p
def mask(sz,box,shape='rectangle',f=5):
    m=Image.new('L',sz,0); getattr(ImageDraw.Draw(m),shape)([v*K for v in box],fill=255); return m.filter(ImageFilter.GaussianBlur(f))
def blur(im,box,r,shape='rectangle',f=5): return Image.composite(im.filter(ImageFilter.GaussianBlur(r)),im,mask(im.size,box,shape,f))
def fill(im,box,dy):  # chép dải sạch lệch dy (đơn vị tờ 700) đè lên chữ
    q=Image.new('RGB',im.size); q.paste(im,(0,round(dy*K))); return Image.composite(q,im,mask(im.size,box,f=4))
def do(c,f): im,p=src(c); f(im).save(p,compress_level=3); print('sửa',p.name)
do('a1_08',lambda i:blur(i,(236,184,424,262),11,'ellipse',6))
do('a1_10',lambda i:blur(blur(i,(598,252,642,274),12),(470,244,498,264),10))
do('a1_13',lambda i:blur(i,(268,172,556,290),4.5,f=10))
do('a1_18',lambda i:blur(i,(0,0,80,112),16))
do('a2_02',lambda i:blur(blur(blur(i,(294,216,404,239),16),(338,122,382,141),10),(322,281,372,304),12))
do('a5_01',lambda i:blur(i,(285,229,425,249),9))
def flag(i):
    g=ImageOps.colorize(ImageOps.grayscale(i.filter(ImageFilter.GaussianBlur(20))),(8,8,10),(150,150,152)); return Image.composite(g,i,mask(i.size,(184,78,256,268),f=8))
do('a5_10',flag)
do('a3_25',lambda i:Image.composite(Image.new('RGB',i.size,(6,6,7)),i,mask(i.size,(334,-5,354,400),f=9)))
for c,m in dict(a2_25=.028,a3_20=.024,a3_23=.026,a2_05=.02,a2_27=.042,a1_11=.02,a4_28=.02,a5_08=.02,a2_23=.02,a2_28=.02,a2_31=.02,a4_08=.022).items():
    def cr(i,m=m): w,h=i.size; return i.crop((int(w*m),int(h*m),int(w*(1-m)),int(h*(1-m)))).resize((w,h),Image.LANCZOS)
    do(c,cr)
N=['a1_08','a1_10','a1_13','a1_18','a2_02','a5_01','a5_10','a3_25','a2_25','a3_20','a3_23','a2_05','a2_27','a1_11','a4_28','a5_08']
S=Image.new('RGB',(4*520,4*293))
for k,c in enumerate(N): S.paste(Image.open(next(BG.glob(f't53_{c}_*.png'))).resize((516,290)),(k%4*520,k//4*293))
S.save(W/'_t53/fix.png')
