import json, sys, os, re, statistics
sys.stdout.reconfigure(encoding='utf-8')

def cannghe_mok(path):
    out={}
    for line in open(path,encoding='utf-8',errors='replace'):
        if not line.startswith('|'): continue
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells)<3: continue
        m=re.match(r'^(\d+):([0-5]\d(?:\.\d+)?)$', cells[0])
        if m and re.match(r'^\d+\.\d\d#\d+$', cells[1]):
            out[cells[1]]=int(m.group(1))*60+float(m.group(2))
    return out

def parse_srt(path):
    txt=open(path,encoding='utf-8',errors='replace').read()
    cues=[]
    for block in re.split(r'\n\s*\n', txt.strip()):
        lines=block.strip().splitlines()
        if len(lines)<2: continue
        # find timing line
        ti=None
        for i,l in enumerate(lines):
            if '-->' in l:
                ti=i; break
        if ti is None: continue
        def ts(x):
            m=re.match(r'(\d+):(\d+):(\d+)[.,](\d+)', x.strip())
            if not m: return None
            return int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3))+int(m.group(4).ljust(3,'0')[:3])/1000
        parts=lines[ti].split('-->')
        start=ts(parts[0]); end=ts(parts[1]) if len(parts)>1 else None
        text=' '.join(lines[ti+1:])
        cues.append((start,end,text))
    return cues

for lang,srtp,cnp in [
    ('VI','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37.srt','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/CanNghe_Tap37_higgs.md'),
    ('EN','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.mp3','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/CanNghe_Tap37_EN_higgs.md'),
    ('JA','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.mp3','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/CanNghe_Tap37_JA_higgs.md'),
]:
    if lang!='VI':
        srtp=srtp.replace('_master.mp3','.srt')
    print(f"\n=== {lang} SRT {srtp} exists={os.path.exists(srtp)} ===")
    if not os.path.exists(srtp): continue
    cues=parse_srt(srtp)
    print(f" cues={len(cues)} first={cues[0]} last_end={cues[-1][1]} last_text={cues[-1][2][:80]}")
    mok=cannghe_mok(cnp)
    # SRT cues presumably 1 per sentence in order; compare cue starts to mốc by matching sentence order? moc keys are ids; need id order from script native
    # Instead: compare sets of cue starts vs mok values sorted: for each mok id in script order, its rank among all sentences vs cue index?
    # Simpler: print first few cue starts and first few mốc in file order
    print(" first cue starts", [round(c[0],2) for c in cues[:8]])
    print(" first mốc (file order)", list(mok.items())[:3])
    # match by nearest start value: for each mok value, find cue with same start (within 0.05)
    starts=[c[0] for c in cues]
    hit=0; tot=0; examples=[]
    for sid,mv in mok.items():
        tot+=1
        best=min(starts, key=lambda s: abs(s-mv)) if starts else None
        if best is not None and abs(best-mv)<0.06:
            hit+=1
        elif len(examples)<5:
            examples.append((sid,mv,best))
    print(f" mok matched to a cue start (<0.06s): {hit}/{tot} examples_miss={examples}")

print("\n--- Production plans heads ---")
for p in ['02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/Production_Plan_Tap37_EN.md','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/Production_Plan_Tap37_JA.md']:
    print("==",p)
    try:
        lines=open(p,encoding='utf-8',errors='replace').readlines()
        print(''.join(lines[:40]))
    except Exception as e:
        print(e)
