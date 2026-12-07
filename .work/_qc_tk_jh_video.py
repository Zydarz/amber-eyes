import subprocess, json, glob, sys, os, re
sys.stdout.reconfigure(encoding="utf-8")
FF = sorted(glob.glob('.work/ffmpeg/*/bin/ffmpeg.exe'))[0]
FP = FF.replace('ffmpeg.exe', 'ffprobe.exe')
B = os.environ.get("AE_TK_JH_OUT", '02_SAN_XUAT/TIKTOK/TinNong_JensenHuang')
bad = 0
for l in ('vi', 'en', 'ja'):
    for k in range(1, 9):
        v = f'{B}/{l}/TK{k}_video.mp4'
        a = f'{B}/{l}/TK{k}_master_audio.mp3'
        if not os.path.exists(v):
            print(l, k, 'THIEU VIDEO'); bad += 1; continue
        try:
            q = lambda f, s: float(subprocess.check_output(
                [FP, '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'csv=p=0', f],
                stderr=subprocess.DEVNULL).decode().split()[0])
            dv, da = q(v, 'v:0'), q(a, 'a:0')
            wh = subprocess.check_output(
                [FP, '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', v],
                stderr=subprocess.DEVNULL).decode().strip()
            err = subprocess.run([FF, '-v', 'error', '-i', v, '-f', 'null', '-'],
                                 capture_output=True, text=True).stderr.strip()
            r = subprocess.run([FF, '-hide_banner', '-i', v, '-vn', '-af',
                                'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                               capture_output=True, text=True).stderr
            st = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
            I = float(st['input_i']); TP = float(st['input_tp'])
        except Exception as e:
            print(l, k, 'LOI DOC', type(e).__name__, str(e)[:80]); bad += 1; continue
        ok = abs(dv - da) <= 0.05 and not err and wh.startswith('1080,1920,30') and TP <= -1.0
        bad += not ok
        print(l, k, f'v={dv:.2f} a={da:.2f} {wh} err={len(err)} I={I:.1f} TP={TP:.2f}',
              'OK' if ok else 'TRUOT')
print('TRUOT', bad)
