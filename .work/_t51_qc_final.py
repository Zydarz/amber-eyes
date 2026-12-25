"""QC mp4 thanh pham Tap 51. Dung: python _t51_qc_final.py vi|en|ja"""
import sys,json,subprocess as sp,re,os
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image
L=sys.argv[1]; S={'vi':'','en':'_EN','ja':'_JA'}[L]
D=f'../02_SAN_XUAT/Ho_So_Toi_Pham/Tap51{S}/xuat_ban'; M=f'{D}/Tap51{S}_master.mp4'
T=json.load(open(f'timeline_s{S}_t51.json',encoding='utf-8')); tot=T['total']
def run(*a): r=sp.run(a,capture_output=True,text=True,encoding='utf-8',errors='replace'); return r.stdout+r.stderr
def dur(f,s): return float(run('ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f).strip().strip(',') or 'nan')
N=8
def dec(i):  # giai ma video chia 8 doan, 2 doan cung luc
    return run('ffmpeg','-v','error','-threads','2','-ss',str(tot/N*i),'-t',str(tot/N+.5),'-i',M,'-map','0:v','-f','null','-').strip()
ss=[s for s in T['items'] if s['end']-s['start']>4]; mid=ss[len(ss)//2]; w=mid['start']+1.5
ts=[5,12,w,w+.2,w+.4,tot-6]
def fr(i): 
    o=f'_t51/final_{L}_{i}.png'; run('ffmpeg','-v','error','-y','-ss',f'{ts[i]:.3f}','-i',M,'-frames:v','1',o); return o
with TP(2) as p, TP(1) as q:
    a=q.submit(run,'ffmpeg','-nostats','-i',M,'-vn','-af','ebur128=peak=true','-f','null','-')
    fs=list(p.map(fr,range(6))); errs=[e for e in p.map(dec,range(N)) if e]; au=a.result()
v,x=dur(M,'v:0'),dur(M,'a:0'); s=au[au.rfind('Summary'):]
I=re.search(r'I:\s+(-?[\d.]+)',s)[1]; P=re.search(r'Peak:\s+(-?[\d.]+)',s)[1]
print(L,f'timeline {tot:.2f} video {v:.2f} audio {x:.2f} | LUFS {I} TP {P} | {os.path.getsize(M)/1e6:.0f} MB')
print('do dai', 'DAT' if abs(v-tot)<=.05 and abs(x-v)<=.05 else 'TRUOT','| LUFS','DAT' if abs(float(I)+16)<=1 else 'TRUOT','| TP','DAT' if float(P)<=-1.5 else 'TRUOT','| loi giai ma',len(errs),errs[:2])
W=Image.new('RGB',(3*680,2*383))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB').resize((680,383)),(i%3*680,i//3*383))
W.save(f'_t51/final_{L}.png')
B=Image.new('RGB',(620,3*200))
for i in range(3): B.paste(Image.open(fs[2+i]).convert('RGB').crop((40,40,660,240)),(0,i*200))
B.save(f'_t51/final_{L}_song.png')
