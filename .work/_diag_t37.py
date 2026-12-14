import os, sys, json, glob
sys.stdout.reconfigure(encoding='utf-8')
def exists_list(patterns):
    for pat in patterns:
        r=sorted(glob.glob(pat))
        print(f"{pat}: {len(r)}")
        for x in r[:20]:
            print("  ", x, os.path.getsize(x) if os.path.isfile(x) else "<dir>")
exists_list([
 ".work/acting*t37*",
 ".work/timeline*t37*",
 ".work/shots*t37*",
 ".work/video3*t37*",
 ".work/stems*t37*",
 ".work/audio_master*t37*",
 ".work/script*t37*",
 ".work/script*tap37*",
 ".work/*tap37*.json",
 ".work/_t37/**",
])
print("\n--- audio_s_voxcpm dirs recursive counts ---")
for d in ['.work/audio_s_voxcpm_t37','.work/audio_s_voxcpm_EN_t37','.work/audio_s_voxcpm_JA_t37']:
    cnt={}
    total=0
    for root,dirs,files in os.walk(d):
        for f in files:
            ext=os.path.splitext(f)[1].lower()
            cnt[ext]=cnt.get(ext,0)+1
            total+=1
    print(d, total, cnt)
    # list subdirs
    for root,dirs,files in os.walk(d):
        if dirs:
            print("  subdirs in", root, dirs[:10])
        if root.count(os.sep)>3:
            dirs[:]=[]

print("\n--- timelines ---")
for f in ['.work/timeline_s_t37.json','.work/timeline_s_EN_t37.json','.work/timeline_s_JA_t37.json']:
    print(f, os.path.exists(f))
    if os.path.exists(f):
        try:
            d=json.load(open(f,encoding='utf-8'))
            print(" keys", list(d.keys())[:20] if isinstance(d,dict) else type(d))
            if isinstance(d,dict):
                print(" total", d.get('total'))
                for k in ('sentences','items','cues','parts'):
                    if k in d:
                        print(" ",k,len(d[k]))
                # dump small
                for k,v in list(d.items())[:5]:
                    print(" ",k, str(v)[:300])
        except Exception as e:
            print(" err", e)

print("\n--- scripts json counts ---")
for f in sorted(glob.glob('.work/script*t37*.json')+glob.glob('.work/script*tap37*.json')):
    try:
        d=json.load(open(f,encoding='utf-8'))
        if isinstance(d,list):
            print(f, "list", len(d), str(d[0])[:200] if d else "")
        elif isinstance(d,dict):
            print(f, "dict keys", list(d.keys())[:15])
            # try sentences
            for k,v in d.items():
                if isinstance(v,list):
                    print("  ",k,len(v))
    except Exception as e:
        print(f, e)

print("\n--- masters ffprobe durations via ffprobe if available ---")
import subprocess, shutil
ff=shutil.which('ffprobe')
print("ffprobe", ff)
for f in [
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37_master.mp3",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.mp3",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.mp3",
]:
    print(f, os.path.exists(f), os.path.getsize(f) if os.path.exists(f) else "")
    if ff and os.path.exists(f):
        out=subprocess.run([ff,'-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',f],capture_output=True,text=True)
        print("  duration", out.stdout.strip(), out.stderr.strip()[:200])

print("\n--- bg count t37 ---")
bgs=sorted(glob.glob('assets/bg/t37_*.png'))
print(len(bgs))
print(bgs[:5])

print("\n--- shot_map ---")
f='.work/shot_map_tap37.json'
print(os.path.exists(f))
if os.path.exists(f):
    d=json.load(open(f,encoding='utf-8'))
    print(type(d), list(d.keys())[:10] if isinstance(d,dict) else len(d))
    if isinstance(d,dict):
        for k,v in list(d.items())[:3]:
            print(k, str(v)[:500])

print("\n--- acting files search all ---")
for pat in ['**/acting*t37*','**/*acting*37*']:
    print(pat, sorted(glob.glob(pat, recursive=True))[:20])
print("\n--- stems/video3 search ---")
for pat in ['.work/**t37**']:
    r=sorted(glob.glob(pat, recursive=True))
    print(len(r))
    for x in r[:100]:
        print(" ",x)
