# Đo viền sáng quanh ảnh (H2): python _t51_edges.py <thư mục>
import sys, numpy as np
from pathlib import Path
from PIL import Image
F=sorted(Path(sys.argv[1]).rglob('t51_*.png'))
for p in F:
    g=np.asarray(Image.open(p).convert('L')).astype(float); e=[g[:12],g[-12:],g[:,:12],g[:,-12:]]
    if sum(x.mean()>70 and x.std()<45 for x in e)>=3: print('VIỀN',p.name,[round(x.mean()) for x in e])
print('đã đo',len(F))
