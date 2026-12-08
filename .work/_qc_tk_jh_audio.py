import subprocess, json, glob, sys, os, re
sys.stdout.reconfigure(encoding="utf-8")
FF = sorted(glob.glob('.work/ffmpeg/*/bin/ffmpeg.exe'))[0]
B = os.environ.get("AE_TK_JH_OUT", '02_SAN_XUAT/TIKTOK/TinNong_JensenHuang')
bad = 0
for l in ('vi', 'en', 'ja'):
    for k in range(1, 9):
        f = f'{B}/{l}/TK{k}_master_audio.mp3'
        if not os.path.exists(f):
            print(l, k, 'THIEU FILE'); bad += 1; continue
        r = subprocess.run([FF, '-hide_banner', '-i', f, '-af',
                            'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json,silencedetect=noise=-60dB:d=0.3',
                            '-f', 'null', '-'], capture_output=True, text=True).stderr
        st = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
        sil = len(re.findall('silence_start', r))
        I = float(st['input_i']); TP = float(st['input_tp'])
        ok = abs(I + 16) <= 1 and TP <= -1.5 + 0.05 and sil == 0
        bad += not ok
        print(l, k, f'I={I:.1f} TP={TP:.2f} cam>0.3s={sil}', 'OK' if ok else 'TRUOT')
print('TRUOT:', bad)
