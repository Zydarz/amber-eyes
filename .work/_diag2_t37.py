import json, sys, os, glob
sys.stdout.reconfigure(encoding='utf-8')
def script_ids(name):
    d=json.load(open(f'.work/{name}',encoding='utf-8'))
    ids=[]
    for el in d:
        for s in el.get('sentences',[]):
            # s may be dict or str?
            if isinstance(s,dict):
                ids.append(s.get('id') or f"{el['id']}#{s.get('n','?')}")
            else:
                ids.append(str(s)[:40])
    return ids, d

for name in ['script_tap37.json','script_tap37_EN.json','script_tap37_JA.json']:
    ids,d=script_ids(name)
    print(name, len(ids), ids[:3], ids[-3:])
    # show a sentences element structure
    el=[e for e in d if e.get('kind')=='LOI'][0]
    print("  LOI el keys", list(el.keys()))
    print("  sentences sample", str(el.get('sentences')[:2])[:600])

print("\n--- finalize counts ---")
for lang,path in [('VI','.work/audio_s_voxcpm_t37/finalize.json'),('EN','.work/audio_s_voxcpm_EN_t37/finalize.json'),('JA','.work/audio_s_voxcpm_JA_t37/finalize.json')]:
    d=json.load(open(path,encoding='utf-8'))
    items=d.get('items',[])
    print(lang, len(items), items[0]['id'] if items else '', items[-1]['id'] if items else '')
    print("  statuses", {s: sum(1 for i in items if i.get('status')==s) for s in set(i.get('status') for i in items)})
    print("  total dur sum", sum(i.get('dur',0) for i in items))

print("\n--- tts_manifest counts ---")
for f in ['.work/tts_manifest_t37.json','.work/tts_manifest_EN_t37.json','.work/tts_manifest_JA_t37.json']:
    print(f, os.path.exists(f))
    if os.path.exists(f):
        d=json.load(open(f,encoding='utf-8'))
        print(" ", type(d), len(d) if hasattr(d,'__len__') else '')
        if isinstance(d,list) and d:
            print("  first", str(d[0])[:400])
        elif isinstance(d,dict):
            print("  keys", list(d.keys())[:10])
            for k,v in list(d.items())[:2]:
                print("  ",k,str(v)[:400])

print("\n--- timelines vs script ids ---")
for lang,tf,sf in [('VI','.work/timeline_s_t37.json','script_tap37.json'),('EN','.work/timeline_s_EN_t37.json','script_tap37_EN.json')]:
    tl=json.load(open(tf,encoding='utf-8'))
    tids=[i['id'] for i in tl['items']]
    sids,_=script_ids(sf)
    # script ids format? print first
    print(lang, "timeline", len(tids), tids[:3], tids[-3:])
    print(lang, "script ids sample raw", sids[:3])
    # The script sentences may be dicts with text only; ids generated in timeline as el#n enumerating?
    # Compare sets if format matches
    print("  timeline set == script set?", set(tids)==set(sids), "diff tl-scr", sorted(set(tids)-set(sids))[:10], "scr-tl", sorted(set(sids)-set(tids))[:10])

print("\n--- qc_voice_sentence ---")
for lang,path in [('VI','.work/audio_s_voxcpm_t37/qc_voice_sentence.json'),('EN','.work/audio_s_voxcpm_EN_t37/qc_voice_sentence.json'),('JA','.work/audio_s_voxcpm_JA_t37/qc_voice_sentence.json')]:
    d=json.load(open(path,encoding='utf-8'))
    print(lang, type(d), list(d.keys())[:15] if isinstance(d,dict) else len(d))
    print(" ", str(d)[:800])

print("\n--- shot_map ---")
d=json.load(open('.work/shot_map_tap37.json',encoding='utf-8'))
print(len(d), str(d[0])[:800])
print(str(d[-1])[:800])

print("\n--- sfx ---")
print(open('.work/sfx_tap37.json',encoding='utf-8').read()[:2000])
print("sfx EN exists?", os.path.exists('.work/sfx_tap37_EN.json'))
print("sfx JA exists?", os.path.exists('.work/sfx_tap37_JA.json'))

print("\n--- ffmpeg search ---")
import shutil
for exe in ['ffmpeg','ffprobe']:
    print(exe, shutil.which(exe))
for pat in [r'C:\ffmpeg\bin\ffmpeg.exe', r'D:\ffmpeg\bin\ffmpeg.exe']:
    print(pat, os.path.exists(pat))
# look in .work for exe?
print(glob.glob('.work/**/ffmpeg*', recursive=True)[:10])

print("\n--- logs dir listing via os ---")
print(os.listdir('.work/logs')[:20] if os.path.isdir('.work/logs') else 'no')
# maybe logs elsewhere
for p in sorted(glob.glob('.work/*log*t37*'))+sorted(glob.glob('.work/logs_t37*')):
    print(p)
