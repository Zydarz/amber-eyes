import os, sys, glob, json, zipfile, subprocess
sys.stdout.reconfigure(encoding='utf-8')
FF='.work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe'
def dur(f):
    if not os.path.exists(f): return None
    out=subprocess.run([FF,'-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',f],capture_output=True,text=True)
    return out.stdout.strip()

print("--- zip Tap37 ---")
zpath='02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_VI_EN_JA.zip'
print(zpath, os.path.exists(zpath), os.path.getsize(zpath) if os.path.exists(zpath) else '')
if os.path.exists(zpath):
    z=zipfile.ZipFile(zpath)
    for n in z.namelist()[:200]:
        print(" ", n)
    print(" total names", len(z.namelist()))

print("\n--- eps 36,38,26 timeline vs master ---")
for ep in [26,36,38,44]:
    s=f"{ep:02d}"
    for lang,suf,dirn in [('VI','','Tap'+s),('EN','_EN','Tap'+s+'_EN'),('JA','_JA','Tap'+s+'_JA')]:
        tf=f'.work/timeline_s{suf}_t{s}.json'
        mf=f'02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/{dirn}_master.mp3'
        tl=None
        if os.path.exists(tf):
            d=json.load(open(tf,encoding='utf-8'))
            tl=(d.get('total'), len(d.get('items',[])))
        print(s,lang,"timeline",tl,"master_mp3_dur",dur(mf), "mp3_exists", os.path.exists(mf))

print("\n--- EN/JA script vs timeline counts for ep26 (completed template) ---")
for ep in [26,36]:
    s=f"{ep:02d}"
    for lang,sf,tf in [('VI',f'script_tap{s}.json',f'timeline_s_t{s}.json'),
                       ('EN',f'script_tap{s}_EN.json',f'timeline_s_EN_t{s}.json'),
                       ('JA',f'script_tap{s}_JA.json',f'timeline_s_JA_t{s}.json')]:
        sp=f'.work/{sf}'; tp=f'.work/{tf}'
        sc=None; tc=None
        if os.path.exists(sp):
            d=json.load(open(sp,encoding='utf-8'))
            sc=sum(len(e.get('sentences',[])) for e in d)
        if os.path.exists(tp):
            d=json.load(open(tp,encoding='utf-8'))
            tc=(len(d.get('items',[])), d.get('total'))
        print(ep,lang,"script_sents",sc,"timeline_items/total",tc)

print("\n--- t37 finalize dur_src sum vs dur sum, timeline per-item dur compare VI ---")
fin=json.load(open('.work/audio_s_voxcpm_t37/finalize.json',encoding='utf-8'))
print("dur_src sum", sum(i.get('dur_src',0) for i in fin['items']), "dur sum", sum(i.get('dur',0) for i in fin['items']))
tl=json.load(open('.work/timeline_s_t37.json',encoding='utf-8'))
print("timeline last end", tl['items'][-1]['end'], "total", tl['total'], "total-lastend", tl['total']-tl['items'][-1]['end'])
print("timeline voice span sum (end-start)", sum(i['end']-i['start'] for i in tl['items']))
# gaps
gaps=[tl['items'][i+1]['start']-tl['items'][i]['end'] for i in range(len(tl['items'])-1)]
print("gaps min/med/max", min(gaps), sorted(gaps)[len(gaps)//2], max(gaps), "sum gaps", sum(gaps))
