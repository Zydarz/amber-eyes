import subprocess, sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
FF='.work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe'
MASTERS={
 'VI':'02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37_master.wav',
 'EN':'02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.wav',
 'JA':'02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.wav',
}
for lang,path in MASTERS.items():
    print(f"\n=== {lang} {path} ===")
    # loudnorm analysis (single pass measuring)
    r=subprocess.run([FF,'-v','info','-i',path,'-vn','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True)
    err=r.stderr
    m=re.search(r'\{\s*"input_i".*?\}', err, re.S)
    if m:
        try:
            d=json.loads(m.group(0))
            print(f" LOUDNORM input_i={d.get('input_i')} input_tp={d.get('input_tp')} input_lra={d.get('input_lra')} thresh={d.get('input_thresh')}")
        except Exception as e:
            print(" parse err",e, m.group(0)[:300])
    else:
        print(" loudnorm json not found; tail:", err[-500:])
    # volumedetect sample peak
    r=subprocess.run([FF,'-v','info','-i',path,'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True)
    for line in r.stderr.splitlines():
        if 'max_volume' in line or 'mean_volume' in line:
            print(" ",line.strip())
    # silencedetect >0.3s at -50dB
    r=subprocess.run([FF,'-v','info','-i',path,'-vn','-af','silencedetect=noise=-50dB:d=0.3','-f','null','-'],capture_output=True,text=True)
    ev=[]
    cur=None
    for line in r.stderr.splitlines():
        if 'silence_start' in line:
            mm=re.search(r'silence_start:\s*([\d.]+)',line)
            cur=float(mm.group(1)) if mm else None
        if 'silence_end' in line and cur is not None:
            mm=re.search(r'silence_end:\s*([\d.]+)\s*\| silence_duration:\s*([\d.]+)',line)
            if mm:
                ev.append((cur,float(mm.group(1)),float(mm.group(2))))
            cur=None
    long=[e for e in ev if e[2]>0.3]
    print(f" silence@-50dB d>0.3: count={len(long)} longest={max([e[2] for e in long],default=0):.2f}s")
    for e in long[:12]:
        print(f"   {e[0]:.2f} -> {e[1]:.2f} ({e[2]:.2f}s)")
