import json, sys, os, re, statistics
sys.stdout.reconfigure(encoding='utf-8')

def cannghe_mok(path):
    """parse mốc per sentence id from CanNghe md table"""
    out={}
    for line in open(path,encoding='utf-8',errors='replace'):
        if not line.startswith('|'):
            continue
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells)<3:
            continue
        mok=cells[0]
        m=re.match(r'^(\d+):([0-5]\d(?:\.\d+)?)$', mok)
        if not m:
            continue
        sid=cells[1]
        if re.match(r'^\d+\.\d\d#\d+$', sid):
            out[sid]=int(m.group(1))*60+float(m.group(2))
    return out

def predicted(script_name, fin_path, qc_path, pause_mode, dur_key_fin='dur'):
    script=json.load(open(f'.work/{script_name}',encoding='utf-8'))
    fin=json.load(open(fin_path,encoding='utf-8'))
    fin_dur={i['id']:i[dur_key_fin] for i in fin['items']}
    qc_dur={}
    if qc_path and os.path.exists(qc_path):
        qc=json.load(open(qc_path,encoding='utf-8'))
        qc_dur={i['id']:i['dur'] for i in qc['items'] if 'dur' in i}
    # pause_for replicated from make_acting_tap37.py
    N_ELEMENT_SHIPMAN={"1.05":"N1","3.03":"N2"}
    def pause_for(el_idx,s_idx,total_s,role,text,script):
        if s_idx==total_s-1:
            if el_idx+1<len(script):
                nxt=script[el_idx+1]
                if nxt.get("kind") in ("BGM","SFX"):
                    return 1.0
                if nxt.get("role")!=role:
                    return 0.85
            return 0.8
        else:
            if text.endswith("?") or text.endswith(":"):
                return 0.7
            if len(text.split())>25:
                return 0.65
            return 0.6
    GAP_SENT,GAP_Q,GAP_SPEAKER,GAP_ACT=0.35,0.60,0.70,2.0
    t=23.0
    starts={}
    gaps=[]
    cur_act=None; pending=None
    for el_idx,e in enumerate(script):
        act=e['act']
        if cur_act is not None and act!=cur_act:
            t+=GAP_ACT; pending=None
        if e['kind']=='NGHI':
            t+=min(e.get('sec',0),2.5); pending=None
            continue
        if e['kind'] not in ('LOI','DIAL') and 'sentences' not in e:
            continue
        if e['kind'] in ('BGM','SFX'):
            continue
        sents=e.get('sentences',[])
        if not sents:
            continue
        role=e.get('role','?')
        if pause_mode=='shipman':
            if e['id'] in N_ELEMENT_SHIPMAN:
                role=N_ELEMENT_SHIPMAN[e['id']]
        if pending:
            g=GAP_SPEAKER if pending[0]!=role else GAP_SENT
            if pending[1].rstrip('”" ').endswith('?'):
                g=max(g,GAP_Q)
            t+=g; gaps.append(g)
            pending=None
        for k,s in enumerate(sents):
            sid=s['id']
            starts[sid]=t
            d=fin_dur.get(sid)
            if d is None:
                d=qc_dur.get(sid,0)
            t+=d
            if pause_mode in ('shipman','correct'):
                p=pause_for(el_idx,k,len(sents),role,s['text'],script)
                t+=p; gaps.append(p)
            if k<len(sents)-1:
                g=GAP_Q if s['text'].rstrip('”" ').endswith('?') else GAP_SENT
                t+=g; gaps.append(g)
        pending=(role,sents[-1]['text'])
    return starts,gaps,t

for lang,script,finp,qcp,cnp in [
    ('VI','script_tap37.json','.work/audio_s_voxcpm_t37/finalize.json','.work/audio_s_voxcpm_t37/qc_voice_sentence.json','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/CanNghe_Tap37_higgs.md'),
    ('JA','script_tap37_JA.json','.work/audio_s_voxcpm_JA_t37/finalize.json','.work/audio_s_voxcpm_JA_t37/qc_voice_sentence.json','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/CanNghe_Tap37_JA_higgs.md'),
    ('EN','script_tap37_EN.json','.work/audio_s_voxcpm_EN_t37/finalize.json','.work/audio_s_voxcpm_EN_t37/qc_voice_sentence.json','02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/CanNghe_Tap37_EN_higgs.md'),
]:
    mok=cannghe_mok(cnp)
    print(f"\n=== {lang} mốc parsed: {len(mok)} ===")
    for mode in ['none','shipman']:
        starts,gaps,tend=predicted(script,finp,qcp,mode)
        diffs=[]
        for sid,mv in mok.items():
            if sid in starts:
                diffs.append(starts[sid]-mv)
        if diffs:
            ad=[abs(x) for x in diffs]
            print(f" mode={mode} dur=finalize n={len(diffs)} median_diff={statistics.median(diffs):.2f} med_abs={statistics.median(ad):.2f} max_abs={max(ad):.2f} first_diff={diffs[0]:.2f} last_diff={diffs[-1]:.2f} pred_end={tend:.1f}")
            print(f"   gaps: median={statistics.median(gaps):.2f} <0.4={sum(1 for g in gaps if g<0.4)}/{len(gaps)}")
    # qc dur variant, no pauses
    starts,gaps,tend=predicted(script,finp,qcp,'none')
    # redo with qc durations by monkey: use dur_key fallback by temporarily swapping? simpler: compute qc starts via second pass in predicted? skip here, report qc sum vs finalize sum
    fin=json.load(open(finp,encoding='utf-8'))
    qc=json.load(open(qcp,encoding='utf-8'))
    print(f" finalize dur sum={sum(i['dur'] for i in fin['items']):.1f} dur_src sum={sum(i.get('dur_src',0) for i in fin['items']):.1f} qc dur sum={sum(i['dur'] for i in qc['items']):.1f} qc items={len(qc['items'])}")

print("\n--- sums check vs master voice end (total-9) ---")
print("VI master 1813.05 voice_end=1804.05 ; EN 1847.91 ->1838.91 ; JA 2007.13 ->1998.13")
