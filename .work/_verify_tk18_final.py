import subprocess, glob, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
ff = glob.glob(r'.work/ffmpeg/*/bin/ffmpeg.exe')[0]
subprocess.run([ff, '-y', '-v', 'error', '-ss', '12', '-i', r'02_SAN_XUAT/TIKTOK/Tap18/TK2_video.mp4',
                '-frames:v', '1', r'.work/_qc_tk18_frame.png'], check=True)
for suf in ['', '_EN', '_JA']:
    d = pathlib.Path('02_SAN_XUAT/TIKTOK/Tap18' + suf)
    vids = sorted(d.glob('TK*_video.mp4'))
    aigc = 0
    for n in range(1, 7):
        t = (d / f'Caption_TK{n}.txt').read_text(encoding='utf-8')
        if ('AI tạo' in t) or ('AI-generated' in t) or ('AI生成' in t):
            aigc += 1
    t2 = (d / 'checklist_dang.md').read_text(encoding='utf-8')
    print(d.name, 'videos', len(vids), 'mo_ta', (d / 'mo_ta.txt').exists(),
          'checklist', (d / 'checklist_dang.md').exists(), 'AIGC caps', aigc,
          'SAN SANG', t2.count('SẴN SÀNG ĐĂNG'), 'CHAN', t2.count('CHẶN'))
print('frame ok')
