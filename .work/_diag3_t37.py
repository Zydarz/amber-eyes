import os, sys, glob, json
sys.stdout.reconfigure(encoding='utf-8')
FF='.work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe'
print("ffprobe exists", os.path.exists(FF))
import subprocess
def dur(f):
    if not os.path.exists(FF) or not os.path.exists(f):
        return None
    out=subprocess.run([FF,'-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',f],capture_output=True,text=True)
    return out.stdout.strip()
for f in [
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37_master.mp3",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37_master.wav",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.mp3",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.wav",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.mp3",
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.wav",
]:
    print(f, dur(f))

print("\n--- search whole .work for timeline/acting/stems with 37 in name (os.walk) ---")
hits=[]
for root,dirs,files in os.walk('.work'):
    # prune big audio dirs? still scan names
    for fn in files:
        if '37' in fn and any(k in fn for k in ['timeline','acting','stems','shots']):
            hits.append(os.path.join(root,fn))
    for d in dirs:
        if '37' in d and any(k in d for k in ['timeline','acting','stems','shots','video3']):
            hits.append(os.path.join(root,d)+'/')
for h in sorted(hits):
    print(h)
print("total hits", len(hits))

print("\n--- completed eps 26-44 template: which have shots_EN/JA + timeline_JA + mp4 ---")
for ep in range(26,45):
    s=f"{ep:02d}"
    shots=glob.glob(f'.work/shots*t{s}*')
    tls=glob.glob(f'.work/timeline_s*t{s}*')
    stems=glob.glob(f'.work/stems*t{s}*')
    vids=glob.glob(f'02_SAN_XUAT/Ho_So_Toi_Pham/Tap{s}*/xuat_ban/*_master.mp4')
    print(s, "shots", [os.path.basename(x) for x in shots], "timelines", [os.path.basename(x) for x in tls], "stems", len(stems), "mp4", [os.path.basename(x) for x in vids])

print("\n--- CanNghe counts ---")
for p in ['02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/CanNghe_Tap37_higgs.md',
          '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/CanNghe_Tap37_EN_higgs.md',
          '02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/CanNghe_Tap37_JA_higgs.md']:
    lines=open(p,encoding='utf-8',errors='replace').readlines()
    print(p, "lines", len(lines), "table rows", sum(1 for l in lines if l.startswith('| 0') or l.startswith('| 1') or l.startswith('| 2') or l.startswith('| 3')))
    print("  head2", lines[2].strip() if len(lines)>2 else '')
