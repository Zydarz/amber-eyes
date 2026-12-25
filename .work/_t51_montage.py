import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
R=Path(__file__).resolve().parents[1]; F=sorted((R/'assets/bg').glob('t51_*.png'))
print(len(F), {Image.open(f).size for f in F})
def sheet(k):
    im=Image.new('RGB',(1560,4*294)); d=ImageDraw.Draw(im)
    for i,f in enumerate(F[k*12:k*12+12]):
        x,y=i%3*520,i//3*294
        a=Image.open(f).convert('RGB'); a=a.resize((516,290)) ; im.paste(a,(x,y)); d.text((x+4,y+4),f.stem[4:],fill='yellow')
    im.save(R/f'.work/_t51/bg_{k:02d}.png')
with ThreadPoolExecutor(4) as p: list(p.map(sheet,range((len(F)+11)//12)))
