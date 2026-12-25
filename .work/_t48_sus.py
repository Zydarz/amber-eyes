import sys, glob
from PIL import Image, ImageDraw
ids = sys.argv[2:]
W = Image.new('RGB', (1536, (len(ids)+1)//2*440), 'black')
for i, k in enumerate(ids):
    im = Image.open(glob.glob('assets/bg/t48_'+k+'_*.png')[0]).convert('RGB').resize((768, 432))
    ImageDraw.Draw(im).text((8, 8), k, fill='red'); W.paste(im, ((i % 2)*768, (i//2)*440))
W.save(sys.argv[1], quality=92)
