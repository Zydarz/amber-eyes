import sys,re; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
W=Path(__file__).resolve().parent; F={}
for d in ('a','b','fix2','fix3'):
    for g in (W/f'_kaggle_out/t52_{d}').rglob('t52_*.png'): F[g.stem]=g
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
N=[n for n in sorted(F) if not only or any(n[4:].startswith(o+'_') for o in only)]; f=ImageFont.truetype('arialbd.ttf',18); print(len(N))
for k in range(0,len(N),12):
    c=Image.new('RGB',(1560,1180)); d=ImageDraw.Draw(c)
    for q,n in enumerate(N[k:k+12]):
        im=Image.open(F[n]).convert('RGB'); assert im.size==(2112,1188),n
        x,y=q%3*520,q//3*295; c.paste(im.resize((516,290)),(x,y)); d.rectangle([x,y,x+300,y+20],fill='yellow'); d.text((x+3,y),n[4:36],fill='black',font=f)
    c.save(W/f'_t52/new_{k//12}.png')
