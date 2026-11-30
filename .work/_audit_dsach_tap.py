import re,json,glob,importlib.util,sys
from pathlib import Path
ROOT=Path('.').resolve(); WORK=ROOT/'.work'
spec=importlib.util.spec_from_file_location("pk",WORK/"parse_kichban.py"); pk=importlib.util.module_from_spec(spec); spec.loader.exec_module(pk)
rep=open(ROOT/'BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md',encoding='utf-8').read().split('\n')
def num(x):
    m=re.search(r'[\d\.]+',x.replace('*','')); return int(m.group(0).replace('.','')) if m else None
def nsent(f):
    try:
        els=pk.parse_file(f); return sum(len(e.get('sentences') or []) for e in els)
    except Exception as e: return None
def title_of(f):
    t=open(f,encoding='utf-8').read(6000)
    m=re.search(r'Tên tập[^|]*\|\s*([^|\n]+)',t)
    if m: return m.group(1).strip()
    m=re.search(r'^#\s*(.+)$',t,re.M); return m.group(1).strip() if m else ''
out=[]
# ---- Series 1
print('=== SERIES 1 (Ho_So_Toi_Pham) ===')
bad1=[]
for l in rep:
    m=re.match(r'\| \*\*Tap (\d+)\*\* \| (.*?) \| (.*?) \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \|',l)
    if not m: continue
    n=int(m.group(1)); rt,ctry,cau,anh,shot=m.group(2),m.group(3),int(m.group(4)),int(m.group(5)),int(m.group(6))
    fs=[f for f in glob.glob(f'01_KICH_BAN/Ho_So_Toi_Pham/Tap{n:02d}/kichban_tap{n:02d}_*.md') if not re.search(r'_cu|_EN|_JA|_KO|backup',f)]
    f=sorted(fs)[-1] if fs else None
    real_cau=nsent(f) if f else None
    at=title_of(f) if f else '(không có kịch bản)'
    files=len([p for p in glob.glob(f'assets/bg/t{n}_*.png')+glob.glob(f'assets/bg/t{n:02d}_*.png')])
    files=len(set(glob.glob(f'assets/bg/t{n}_*.png')+glob.glob(f'assets/bg/t{n:02d}_*.png')))
    bj=WORK/f'bg_jobs_tap{n:02d}.json'; jobs=len(json.load(open(bj,encoding='utf-8'))) if bj.exists() else None
    sm=WORK/f'shot_map_tap{n:02d}.json'; sh=len(json.load(open(sm,encoding='utf-8'))) if sm.exists() else None
    # title keyword overlap: compare name tokens
    key=lambda s:set(w.lower() for w in re.findall(r'[A-ZÀ-Ỵ][\wÀ-ỹ]+',s) if len(w)>3)
    tk=len(key(rt)&key(at))
    issues=[]
    if real_cau is not None and real_cau!=cau: issues.append(f'câu: báo cáo {cau} ≠ kịch bản {real_cau}')
    if f is None: issues.append('không có file kịch bản')
    elif tk==0: issues.append(f'TÊN LỆCH: BC "{rt[:50]}" ≠ KB "{at[:60]}"')
    if files!=anh: issues.append(f'ảnh: báo cáo {anh} ≠ đĩa {files}')
    if sh is not None and sh!=shot and n>=26: issues.append(f'shot: báo cáo {shot} ≠ shot_map {sh}')
    if issues: bad1.append((n,issues,jobs))
for n,i,j in bad1: print(f'Tập {n:02d} (jobs={j}):',' | '.join(i))
print('Series1 lệch:',len(bad1),'tập')
# ---- Series 2
print('\n=== SERIES 2 (TamLyHocToiPham, index_45_tap.json) ===')
idx=json.load(open(WORK/'tlhtp/index_45_tap.json',encoding='utf-8'))
by={int(x['ep']):x for x in idx}
bad2=[]
for l in rep:
    m=re.match(r'\| \*\*Tập (\d+)\*\* \| (.*?) \| (.*?) \| (.*?) \| \*\*([\d\.]+)\*\* \| ([^|]*)\|',l)
    if not m: continue
    n=int(m.group(1)); x=by.get(n)
    if not x: bad2.append((n,['không có trong index'])); continue
    cau=num(m.group(5)); words=num(m.group(6))
    iss=[]
    if cau!=x['sentences']: iss.append(f'câu: BC {cau} ≠ index {x["sentences"]}')
    if words and words!=x['words']: iss.append(f'từ: BC {words} ≠ index {x["words"]}')
    key=lambda s:set(w.lower() for w in re.findall(r'\w{5,}',s))
    if not (key(m.group(2))&key(x['title_vi'])): iss.append(f'TÊN LỆCH: BC "{m.group(2)[:50]}" ≠ index "{x["title_vi"][:50]}"')
    if iss: bad2.append((n,iss))
for n,i in bad2: print(f'Tập {n:02d}:',' | '.join(i))
print('Series2 lệch:',len(bad2),'tập')
