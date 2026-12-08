from pathlib import Path
import re, json, importlib.util, statistics
base=Path('01_KICH_BAN/BayTamLyVaHanhVi')
spec=importlib.util.spec_from_file_location('pk','.work/parse_kichban.py')
pk=importlib.util.module_from_spec(spec); spec.loader.exec_module(pk)

def epnum_from_name(s):
 m=re.search(r'(\d+)',s)
 return int(m.group(1)) if m else None

def clean_md(s):
 s=re.sub(r'\*\*|`','',s)
 s=re.sub(r'^#+\s*','',s).strip()
 return re.sub(r'\s+',' ',s)

def meta(p,ep):
 lines=p.read_text(encoding='utf-8',errors='ignore').splitlines()[:24]
 title=''; topic=''; chapter=''
 for l in lines:
  s=clean_md(l)
  if not chapter and re.match(r'CHUYÊN ĐỀ',s,re.I): chapter=s
  if not title:
   m=re.match(r'###?\s*TẬP\s*\d+\s*:\s*(.+)',l.strip(),re.I)
   if m: title=clean_md(m.group(1))
   else:
    m=re.match(r'#\s*TÊN TẬP\s*:\s*(.+)',l.strip(),re.I)
    if m: title=clean_md(m.group(1))
    else:
     m=re.match(r'#\s*KỊCH BẢN(?:\s+CHI TIẾT)?\s+TẬP\s*\d+\s*:\s*(.+)',l.strip(),re.I)
     if m: title=clean_md(m.group(1))
     else:
      m=re.match(r'\*\*Tiêu đề:\*\*\s*(.+)',l.strip(),re.I)
      if m: title=clean_md(m.group(1))
      else:
       m=re.match(r'\*\*Tập\s*\d+[:.]?\*\*\s*(.+)',l.strip(),re.I)
       if m: title=clean_md(m.group(1))
  if not topic:
   pats=[r'#\s*VỤ ÁN\s*&\s*NGHIÊN CỨU\s*:\s*(.+)',r'\*\*Vụ án phân tích:\*\*\s*(.+)',r'\*\*Hồ sơ án trọng điểm:\*\*\s*(.+)']
   for pat in pats:
    m=re.match(pat,l.strip(),re.I)
    if m: topic=clean_md(m.group(1)); break
 # nếu chưa có title, thử mọi dòng có chữ TẬP xx
 if not title:
  for l in lines:
   s=clean_md(l)
   m=re.search(r'TẬP\s*'+str(ep).zfill(2)+r'\s*:\s*(.+)',s,re.I)
   if m: title=clean_md(m.group(1)); break
 if not title:
  for l in lines:
   s=clean_md(l)
   m=re.search(r'Tập\s*'+str(ep)+r'\s*[:.]?\s*(.+)',s,re.I)
   if m and len(m.group(1))>8: title=clean_md(m.group(1)); break
 return title or '(chưa trích được tiêu đề)', topic or '(chưa trích được hồ sơ trọng điểm)'

rows=[]
for c in sorted([p for p in base.iterdir() if p.is_dir() and p.name.startswith('ChuyenDe')]):
 for epdir in sorted([p for p in c.iterdir() if p.is_dir()], key=lambda x:epnum_from_name(x.name) or 9999):
  ep=epnum_from_name(epdir.name)
  p=epdir/f'kichban_tap{ep:02d}.md'
  if not p.exists(): p=epdir/f'kichban_tap{ep}.md'
  if not p.exists():
   rows.append({'ep':ep,'chapter_dir':c.name,'episode_dir':epdir.name,'missing_script':True})
   continue
  title,topic=meta(p,ep)
  try:
   els=pk.parse_file(p)
   acts=[sum(len(e.get('sentences',[])) for e in els if e.get('kind')=='LOI' and e.get('act')==a) for a in range(1,6)]
   roles={r:sum(len(e.get('sentences',[])) for e in els if e.get('kind')=='LOI' and e.get('role')==r) for r in 'HDCN'}
   words=sum(s.get('words',len(s.get('text','').split())) for e in els if e.get('kind')=='LOI' for s in e.get('sentences',[]))
   speech_elements=sum(1 for e in els if e.get('kind')=='LOI')
   total=sum(acts)
   err=''
  except Exception as ex:
   acts=[0]*5; roles={r:0 for r in 'HDCN'}; words=0; speech_elements=0; total=0; err=str(ex)
  rows.append({'ep':ep,'chapter_dir':c.name,'episode_dir':epdir.name,'script':str(p),'review_exists':(epdir/f'REVIEW_kichban_tap{ep:02d}.md').exists() or (epdir/f'REVIEW_kichban_tap{ep}.md').exists(),'title':title,'topic':topic,'elements':speech_elements,'sentences':total,'words':words,'acts':acts,'roles':roles,'parse_error':err})
rows=sorted(rows,key=lambda x:x.get('ep') or 9999)
Path('.work/baytamly_scan.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
valid=[r for r in rows if not r.get('missing_script') and not r.get('parse_error')]
print('rows',len(rows),'valid',len(valid),'missing',sum(1 for r in rows if r.get('missing_script')),'errors',sum(1 for r in rows if r.get('parse_error')))
print('sentences',sum(r['sentences'] for r in valid),'words',sum(r['words'] for r in valid),'elements',sum(r['elements'] for r in valid))
print('minmax sentences',min((r['sentences'],r['ep']) for r in valid),max((r['sentences'],r['ep']) for r in valid))
print('episodes firstlast',valid[0]['ep'],valid[-1]['ep'])
print('under200',[(r['ep'],r['sentences']) for r in valid if r['sentences']<200][:30],'count',sum(1 for r in valid if r['sentences']<200))
print('under220',[(r['ep'],r['sentences']) for r in valid if r['sentences']<220][:40],'count',sum(1 for r in valid if r['sentences']<220))
print('act anomalies',[(r['ep'],r['acts']) for r in valid if len(r['acts'])!=5 or min(r['acts'])<10][:20],'count',sum(1 for r in valid if len(r['acts'])!=5 or min(r['acts'])<10))
print('missing reviews',sum(1 for r in rows if not r.get('review_exists')))
